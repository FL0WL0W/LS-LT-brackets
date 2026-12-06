"""Provisional universal plate inferred from UMI 90081 photographs.

Units entered in inches, exported in mm. See UNIVERSAL_PLATE.md before use.
This does not establish engine registration or manufactured adapter thickness.
"""
from pathlib import Path
import csv
import math
import cadquery as cq

ROOT = Path(__file__).parent
MM = 25.4
THICKNESS = .375
ADAPTER_THICKNESS_ESTIMATE = .250  # Working visual estimate; not a measured dimension.
LS_OFFSET = (.750, 1.000)  # Photo-based nominal, not a dimensioned drawing.
WIDTH, HEIGHT, RADIUS = 6.250, 5.125, .250
LEFT, TOP = -.500, -.500
HOLE = .4375
SPACER_OD = 1.000
LT = [(x, y) for y in (0.0, 3.625) for x in (0.0, 4.750)]
LS = [(x + LS_OFFSET[0], y + LS_OFFSET[1])
      for y in (0.0, 3.0625) for x in (0.0, 4.4375)]


def check_plate(path):
    solid = cq.importers.importStep(str(path))
    assert len(solid.solids().vals()) == 1 and solid.val().isValid()
    bb = solid.val().BoundingBox()
    for actual, target in zip((bb.xlen, bb.ylen, bb.zlen), (WIDTH, HEIGHT, THICKNESS)):
        assert math.isclose(actual, target * MM, abs_tol=1e-6)
    holes, corners = [], 0
    for face in solid.faces().vals():
        if face.geomType() != 'CYLINDER':
            continue
        c = face._geomAdaptor().Cylinder()
        if math.isclose(c.Radius(), HOLE * MM / 2, abs_tol=1e-6):
            p = c.Location()
            holes.append((round(p.X() / MM, 6), round(p.Y() / MM, 6)))
        elif math.isclose(c.Radius(), RADIUS * MM, abs_tol=1e-6):
            corners += 1
    assert sorted(holes) == sorted(LT + LS) and corners == 4
    expected_volume = ((WIDTH * HEIGHT - (4 - math.pi) * RADIUS**2
                       - 8 * math.pi * (HOLE / 2)**2) * THICKNESS * MM**3)
    assert math.isclose(solid.val().Volume(), expected_volume, rel_tol=1e-8)
    for i, a in enumerate(LT + LS):
        for b in (LT + LS)[i + 1:]:
            assert math.dist(a, b) > HOLE
    print('Universal plate: valid solid, dimensions, eight holes, radii and volume verified.')


def generate():
    plate = (cq.Workplane('XY').center((LEFT + WIDTH / 2) * MM,
                                     (TOP + HEIGHT / 2) * MM)
             .rect(WIDTH * MM, HEIGHT * MM).extrude(THICKNESS * MM)
             .edges('|Z').fillet(RADIUS * MM))
    # Global XY positions, independent of face-local workplane center.
    for x, y in LT + LS:
        cutter = (cq.Workplane('XY').center(x * MM, y * MM)
                  .circle(HOLE * MM / 2).extrude(THICKNESS * MM))
        plate = plate.cut(cutter)
    target = ROOT / 'LS_LT_universal_plate_PHOTO_ESTIMATE.step'
    cq.exporters.export(plate, str(target))
    check_plate(target)

    spacer = (cq.Workplane('XY').circle(SPACER_OD * MM / 2)
              .circle(HOLE * MM / 2).extrude(ADAPTER_THICKNESS_ESTIMATE * MM))
    spacer_path = ROOT / 'LT_spacer_ring_0p250_ASSUMED.step'
    cq.exporters.export(spacer, str(spacer_path))
    imported_spacer = cq.importers.importStep(str(spacer_path))
    assert imported_spacer.val().isValid()
    assert math.isclose(imported_spacer.val().BoundingBox().zlen,
                        ADAPTER_THICKNESS_ESTIMATE * MM, abs_tol=1e-6)

    assembly = cq.Assembly(name='LT_CONFIGURATION_UNVERIFIED_REFERENCE_ASSUMPTION')
    assembly.add(plate, name='Universal_plate', color=cq.Color(.65, .68, .72))
    for i, (x, y) in enumerate(LT, 1):
        assembly.add(spacer, name=f'LT_spacer_{i}', color=cq.Color(.9, .55, .15),
                     loc=cq.Location(cq.Vector(x * MM, y * MM,
                                              -ADAPTER_THICKNESS_ESTIMATE * MM)))
    assembly_path = ROOT / 'LT_configuration_PHOTO_ESTIMATE.step'
    cq.exporters.export(assembly.toCompound(), str(assembly_path))
    imported = cq.importers.importStep(str(assembly_path))
    assert len(imported.solids().vals()) == 5
    assert all(s.isValid() for s in imported.solids().vals())
    assert math.isclose(imported.val().BoundingBox().zlen,
                        (THICKNESS + ADAPTER_THICKNESS_ESTIMATE) * MM, abs_tol=1e-6)
    print('LT configuration: main plate plus four valid spacer solids; stack .625 inch.')

    with (ROOT / 'universal_hole_coordinates_PROVISIONAL.csv').open('w', newline='') as f:
        out = csv.writer(f)
        out.writerow(['pattern', 'hole', 'x_in', 'y_in', 'diameter_in', 'status'])
        for name, points in (('LT', LT), ('LS', LS)):
            for i, (x, y) in enumerate(points, 1):
                out.writerow([name, i, f'{x:.4f}', f'{y:.4f}', f'{HOLE:.4f}',
                              'PHOTO-BASED PROVISIONAL REGISTRATION'])


if __name__ == '__main__':
    generate()
