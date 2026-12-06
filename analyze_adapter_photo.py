"""Rectify manually selected UMI photo hole centers using the known LS pattern.

Does not use the assumed LT pitch as the scale calibration. No image files
are needed to rerun: the source URL and sampled pixel coordinates are below.
The image is copyright its owner and is not redistributed in this repository.
"""
from pathlib import Path
import json
import numpy as np

SOURCE = ('https://cdn11.bigcommerce.com/s-jm1erforss/images/stencil/2000x2000/'
          'products/194723/352448/umi-performance-ls-to-lt-engine-swap-mount-brackets-'
          'umi-90081__49205.1742073873.jpg?c=1')
# Actual downloaded image size: 1280 x 853. Left-hand plate in that photo.
LS_PIXELS = np.array([(338.17, 321.67), (551.75, 319.78),
                      (342.17, 469.58), (554.76, 468.81)])
LT_PIXELS = np.array([(300.00, 271.00), (531.00, 269.00),
                      (303.03, 447.56), (533.92, 447.25)])
LS_INCHES = np.array([(0, 0), (4.4375, 0), (0, 3.0625), (4.4375, 3.0625)])


def measure(ls_pixels, lt_pixels):
    a, b = [], []
    for (x, y), (u, v) in zip(ls_pixels, LS_INCHES):
        a.extend([[x, y, 1, 0, 0, 0, -u*x, -u*y],
                  [0, 0, 0, x, y, 1, -v*x, -v*y]])
        b.extend([u, v])
    h = np.r_[np.linalg.solve(a, b), 1].reshape(3, 3)
    p = np.c_[lt_pixels, np.ones(4)] @ h.T
    p = p[:, :2] / p[:, 2, None]
    width = np.mean([p[1, 0] - p[0, 0], p[3, 0] - p[2, 0]])
    height = np.mean([p[2, 1] - p[0, 1], p[3, 1] - p[1, 1]])
    return np.array([width, height, -p[0, 0], -p[0, 1]])


if __name__ == '__main__':
    labels = ['LT_horizontal_pitch_in', 'LT_vertical_pitch_in',
              'LS_upper_origin_right_of_LT_in', 'LS_upper_origin_below_LT_in']
    nominal = measure(LS_PIXELS, LT_PIXELS)
    rng = np.random.default_rng(90081)
    samples = np.array([measure(LS_PIXELS + rng.normal(0, 2, (4, 2)),
                                LT_PIXELS + rng.normal(0, 2, (4, 2)))
                        for _ in range(5000)])
    report = {'source': SOURCE, 'image_pixels': [1280, 853],
              'calibration': 'LS 4.4375 x 3.0625 inch rectangular hole pattern',
              'results': {},
              'limits': ['2 pixel perturbations illustrate sensitivity, not a physical tolerance.',
                         'Lens distortion, exact center picking and nonplanarity are unmodeled.',
                         'Photo cannot resolve 3.609 versus 3.625 inches.',
                         'Adapter thickness is NOT calculated by this planar analysis.']}
    for i, label in enumerate(labels):
        report['results'][label] = {
            'estimate': round(float(nominal[i]), 4),
            'two_pixel_perturbation_95_percent_range':
                [round(float(v), 4) for v in np.percentile(samples[:, i], [2.5, 97.5])]}
    # A separate, deliberately rough orthographic estimate from the oblique
    # installed photo. These are manually picked LT bolt-head centers, not a
    # calibrated camera pose. The exposed left edge appears about 18 pixels wide.
    sx = (np.array([784., 179.]) - [211., 144.]) / 4.750
    sy = (np.array([224., 677.]) - [211., 144.]) / 3.625
    projection = np.column_stack([sx, sy])
    u, singular_values, _ = np.linalg.svd(projection)
    # Under a scaled orthographic camera, the largest singular value is the
    # image scale; the missing surface-normal column follows from orthogonality.
    projected_normal = u[:, 1] * np.sqrt(singular_values[0]**2 - singular_values[1]**2)
    edge_perpendicular = np.array([sy[1], -sy[0]]) / np.linalg.norm(sy)
    normal_scale = abs(projected_normal @ edge_perpendicular)
    report['rough_thickness_exercise'] = {
        'source': 'https://cdn11.bigcommerce.com/s-yiwxi/images/stencil/1280x1280/products/15345/86580/90081-4__76853.1709583337.jpg?c=2',
        'method': 'Approximate orthographic reconstruction from three LT bolt centers and exposed side edge',
        'edge_width_pixels_assumed': 18,
        'normal_scale_pixels_per_inch': round(float(normal_scale), 2),
        'thickness_estimate_in': round(float(18 / normal_scale), 3),
        'range_if_edge_width_is_14_to_24_pixels_in':
            [round(float(v / normal_scale), 3) for v in (14, 24)],
        'selected_working_nominal_in': .250,
        'limitations': 'Perspective, bolt-center picks, edge pairing and pose are uncertain. This does NOT establish actual thickness.'}
    text = json.dumps(report, indent=2) + '\n'
    Path(__file__).with_name('photo_measurements_PROVISIONAL.json').write_text(text)
    print(text)
