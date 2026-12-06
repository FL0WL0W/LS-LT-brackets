"""Generate and verify the mount plates with CadQuery 2.8.0; STEP units are mm."""
from pathlib import Path
import math
import cadquery as cq

ROOT = Path(__file__).parent
INCH = 25.4

# Dimensions below are inches: width, height, thickness, X pitch, Y pitch.
PLATES = {
    "LS_mount_plate.step": (5.375, 4.0, .375, 4.4375, 3.0625),
    "LT1_mount_plate_provisional.step": (5.75, 4.75, .375, 4.75, 3.625),
}


def verify(path, spec):
    width, height, thickness, px, py = [v * INCH for v in spec]
    radius, hole_radius = .25 * INCH, .4375 * INCH / 2
    part = cq.importers.importStep(str(path))
    assert len(part.solids().vals()) == 1 and part.val().isValid()
    bbox = part.val().BoundingBox()
    for measured, expected in zip((bbox.xlen, bbox.ylen, bbox.zlen),
                                  (width, height, thickness)):
        assert math.isclose(measured, expected, abs_tol=1e-6)
    volume = (width * height - (4 - math.pi) * radius**2
              - 4 * math.pi * hole_radius**2) * thickness
    assert math.isclose(part.val().Volume(), volume, rel_tol=1e-8)
    hole_centers = []
    corners = 0
    for face in part.faces().vals():
        if face.geomType() != "CYLINDER":
            continue
        cylinder = face._geomAdaptor().Cylinder()
        if math.isclose(cylinder.Radius(), hole_radius, abs_tol=1e-6):
            p = cylinder.Location()
            hole_centers.append((round(p.X(), 6), round(p.Y(), 6)))
        elif math.isclose(cylinder.Radius(), radius, abs_tol=1e-6):
            corners += 1
    expected_centers = sorted((round(x, 6), round(y, 6))
                              for x in (-px / 2, px / 2)
                              for y in (-py / 2, py / 2))
    assert sorted(hole_centers) == expected_centers
    assert corners == 4
    print(f"Verified {path.name}: one solid; size, volume, four holes and corner radii.")


def generate():
    for filename, spec in PLATES.items():
        width, height, thickness, px, py = [v * INCH for v in spec]
        centers = [(x, y) for x in (-px / 2, px / 2) for y in (-py / 2, py / 2)]
        part = (cq.Workplane("XY").rect(width, height).extrude(thickness)
                .edges("|Z").fillet(.25 * INCH)
                .faces(">Z").workplane().pushPoints(centers).hole(.4375 * INCH))
        path = ROOT / filename
        cq.exporters.export(part, str(path))
        verify(path, spec)


if __name__ == "__main__":
    generate()
