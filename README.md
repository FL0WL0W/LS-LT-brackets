# LS / LT mount plates

STEP solid models for rectangular engine-side motor mount fabrication plates.
The two individual models are **3/8 inch thick**, have **1/4 inch outside corner radii**, and
use four **7/16 inch plain through holes** in a centered rectangular pattern.

A separate **[photo-based universal LS/LT concept](UNIVERSAL_PLATE.md)** adds an
eight-hole plate and removable LT spacer rings. Its relative hole locations,
spacer thickness and same-engine-position reference are **unverified**. See
that document for the source photos, calculations, limitations and CAD files.

## Files and dimensions

All dimensions in this table are inches. Bolt spacing is center to center.

| Model | Overall width along block | Overall height | Thickness | Horizontal bolt spacing | Vertical bolt spacing | Hole diameter | Corner radius |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [LS mount plate](LS_mount_plate.step) | 5.375 | 4.000 | 0.375 | 4.4375 | 3.0625 | 0.4375 | 0.250 |
| [Modern Gen V LT1 mount plate — provisional](LT1_mount_plate_provisional.step) | 5.750 | 4.750 | 0.375 | 4.750 | 3.625 | 0.4375 | 0.250 |

The outline dimensions are fabrication choices, not GM factory specifications.
Plate thickness alone does not specify the strength of a complete mount assembly.

## LS model

The owner checked the LS mounting dimensions against their engine before the
model was made. The plate uses the 4-7/16 by 3-1/16 inch hole spacing published
for [Kartek's rectangular LS fabrication plate](https://www.kartek.com/parts/gm-ls-engine-rectangular-weld-on-steel-mounting-plate-316-thick-3-116-x-4-716-bolt-pattern.html).
The model has been changed from that product's 3/16 inch thickness to the
owner's **3/8 inch stock**, and the outside corners have been rounded.

## LT1 model — provisional hole pattern

This model is for the **modern Gen V LT1 four-bolt side-mount arrangement**.
It is not a model for the 1990s Gen II LT1 or the modern LT2.

The selected **4.750 by 3.625 inch** pattern follows the approximate LT pattern
published by [Offroad Anonymous](https://offroadanonymous.com/product/chevy-lt-motor-mount/).
A separate [builder's measurements](https://ls1tech.com/forums/conversions-swaps/1852885-gen-v-lt1-3d-model.html)
report **4.750 by 3.609 inches**, so the vertical dimension differs by **0.016 inch**.
No factory dimensioned drawing or measurement of the intended LT1 block has
verified the selected pattern. Confirm it on the engine or with a test template
before manufacturing final parts. The model is for planning at this stage.

The 5.750 by 4.750 inch outline gives 0.500 inch horizontal and 0.5625 inch
vertical distances from the hole centers to the straight outside edges.
The earlier 4 inch-wide LS stock cannot accommodate this LT pattern with
7/16 inch holes: the hole pattern plus hole diameter spans 4.0625 inches vertically.
The modeled holes provide clearance for nominal M10 bolts; bolt length and
thread engagement depend on the actual block and mount assembly.

## CAD coordinates and units

STEP files explicitly use **millimeters**, converted from the inch dimensions
above using exactly 25.4 mm per inch. Thickness is **9.525 mm** in both files.
X runs along the horizontal hole spacing, Y along the vertical spacing, and
Z is the thickness direction. X/Y origin is the plate center; the bottom face
is at Z=0 and the top face is at Z=9.525 mm.

Each STEP contains one solid, with no tabs, counterbores, edge chamfers,
welded components, or material assignment. These are finished plate models.

## Regeneration and verification

The optional [CadQuery generator](generate_models.py) recreates both files:

```sh
python3 -m venv .venv
.venv/bin/pip install cadquery==2.8.0
.venv/bin/python generate_models.py
```

The generator reimports each exported STEP and checks solid validity, overall
dimensions, analytic volume, all four hole centers and diameters, and the four
outside corner radii. These checks verify CAD geometry; they do not validate
fit against a physical engine.

CNC programs and machine-specific setups are not included.
