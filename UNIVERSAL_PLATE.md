# Universal LS / modern LT1 plate — photo-based concept

**Provisional CAD for layout and fit trials. Engine position is not verified.**
The eight-hole plate can be modeled from the photographs, but the images do
not provide a dimensionally verified engine registration or adapter thickness.

## Reference and intent

The intended result is the same crankshaft and bellhousing position with either
engine, with a common custom mount welded to the main plate. The reference is
[UMI 90081](https://www.umiperformance.com/90081-engine-mount-brackets-ls-to-lt-swap/),
which explicitly claims that result when paired with UMI 2328, 2329 or
GM 22179268 mounts. That claim is used as a **reference assumption**, not as
proof that these inferred dimensions reproduce UMI's product.

[ICT Billet 551367](https://www.ictbillet.com/products/ls-to-lt1-2014-up-engine-swap-bracket-conversion-motor-mount-adapter-plates)
currently states a 5/8 inch forward shift. Older retailer descriptions say stock
location. Those inconsistent descriptions and differing photos are a reason
not to mix dimensions from different products or product revisions.

## Photo inference

The [UMI product photo](https://cdn11.bigcommerce.com/s-jm1erforss/images/stencil/2000x2000/products/194723/352448/umi-performance-ls-to-lt-engine-swap-mount-brackets-umi-90081__49205.1742073873.jpg?c=1)
contains both patterns. The actual image is only 1280 x 853 pixels; the LS
horizontal pitch spans about 214 pixels on the left plate.

[analyze_adapter_photo.py](analyze_adapter_photo.py) calibrates a projective
transform using **only the known LS 4.4375 x 3.0625 inch rectangle**, then
measures the LT hole centers. It does not impose the assumed LT dimensions
while checking them. Results are in [photo_measurements_PROVISIONAL.json](photo_measurements_PROVISIONAL.json).

The photo suggests approximately **4.81 x 3.65 inches** for the LT rectangle,
and an LS upper-hole origin approximately **0.77 inch right and 1.05 inches
down** from the LT upper-hole origin. Two-pixel center variations produce
substantial variation. These results are broadly consistent with the selected
4.750 x 3.625 LT pattern and 0.750 / 1.000 registration, but **do not verify
any of them to machining accuracy**. They cannot resolve the 0.016 inch
difference between reported 3.609 and 3.625 vertical pitches.

**Thickness: 0.250 inch is a working visual estimate, not a measured result.**
Neither the product information found nor the uncalibrated oblique photographs
establish the actual thickness. The front-photo calculation cannot measure
thickness. A separate rough orthographic calculation using three LT bolt centers
and an approximately 18-pixel exposed edge in the installed photo suggests
about 0.21 inch. Picking an edge width between 14 and 24 pixels gives roughly
0.16 to 0.28 inch, before additional perspective/pose error. This supports
trying 1/4 inch as a prototype parameter, but does not verify that nominal.
The method and assumptions are recorded in the analysis script and JSON.
This dimension remains an editable parameter and must be checked.

## Selected nominal hole layout

All dimensions in this section are inches. Origin is the upper-left LT hole
center in the face-view schematic. X increases to the right and Y downwards
as drawn. Do not treat this as an established vehicle/global coordinate frame.
Verify which edge faces the engine front on each side before making mounts.

| Pattern | Upper left | Upper right | Lower left | Lower right |
| --- | --- | --- | --- | --- |
| LT | (0, 0) | (4.7500, 0) | (0, 3.6250) | (4.7500, 3.6250) |
| LS | (0.7500, 1.0000) | (5.1875, 1.0000) | (0.7500, 4.0625) | (5.1875, 4.0625) |

Every hole is 0.4375 diameter through. The main plate is 6.250 x 5.125 x
0.375 thick, with 0.250 outside corner radii. The outline runs from
X=-0.500 to 5.750 and Y=-0.500 to 4.625. The two patterns are separate;
only the four matching holes are used on a given engine.

## How adapter thickness is accounted for

The concept includes a common **3/8 inch main plate** and four removable
**1/4 inch LT spacer rings**, 1 inch OD with 7/16 inch clearance holes.
Spacer OD is a design choice, not a measurement of UMI's part.

- **LS configuration:** main plate bolts directly to the LS block using the LS holes.
- **LT configuration:** the four rings go between the LT bosses and the main
  plate, aligned with the LT holes. Total nominal LT stack is 0.625 inch.

The derivation is conditional on the claimed UMI reference geometry:

Let `a=(0.750,1.000)` be the inferred in-plane offset from LT block holes to
the adapter's LS holes, `tA=0.250` the assumed adapter thickness, and `n`
the adapter's outward normal. If the reference adapter really puts an LS
mount in exactly its original position, then, in a common engine frame,

```text
native_LS_hole_origin = native_LT_hole_origin + a + tA*n
```

The combined plate's LS holes are at `a`, while its LT holes are at zero.
Its back-face origin is therefore:

```text
on LS: native_LS_hole_origin - a
     = native_LT_hole_origin + tA*n

on LT with spacers: native_LT_hole_origin + tA*n
```

The plate and its welded mount then occupy the same nominal position in
both configurations **if the registration, common plane orientation and
reference adapter's positioning claim are correct**. The main plate thickness
adds equally in both configurations and cancels in the comparison. Omitting
the LT spacers would move that configuration inward by `tA` relative to this
reference; adding thickness to the X/Y hole coordinates cannot correct that.

This is not an independent measurement of the actual LS/LT block-face offset.
Reports of LT bosses extending farther outward do not establish the signed
normal displacement of the complete mounting planes. Registered engine CAD or
physical measurements are needed to resolve those reports against the adapter
claim. If measured registration differs, change the pattern and spacer side/
thickness accordingly; do not assume these spacers establish physical fit.

## CAD files and checks

- [Main eight-hole plate](LS_LT_universal_plate_PHOTO_ESTIMATE.step): one solid.
- [Assumed 1/4 inch spacer ring](LT_spacer_ring_0p250_ASSUMED.step): one solid; four required for the LT configuration.
- [LT configuration](LT_configuration_PHOTO_ESTIMATE.step): main plate plus four spacer solids, shown touching the back face.
- [Hole coordinate CSV](universal_hole_coordinates_PROVISIONAL.csv).
- [Concept drawing](universal_plate_concept.pdf).

All STEP units are millimeters, converted at 25.4 mm/inch. Unlike the original
individual plate files, these models use the **LT upper hole** as XY origin.
Main plate occupies Z=0 to 9.525 mm. LT spacers occupy Z=-6.350 to 0 mm.
The main plate can be flipped for the mirrored face layout; any welded arms
and installed orientation must be designed for the correct engine side.

Run `python generate_universal.py` in the CadQuery environment to regenerate.
It verifies dimensions, hole coordinates/diameters, corner radii, solid count,
volume and non-overlapping holes. Those are CAD checks, not engine-fit checks.
The separate photo analysis requires NumPy (included with CadQuery). To
regenerate the concept drawing, install `matplotlib` and run
`python draw_universal.py`.

Before manufacture, verify adapter thickness, relative pattern origin, block
boss seating, casting/sensor clearance, mounting-plane angle, spacer support,
fastener/head access, bolt engagement and the chassis-side mount location.
No center clearance opening, countersinks, welded arms, or CNC code are supplied.
The bolt heads occupy different locations on LS and LT; welded components must
allow access to both patterns. The earlier individual plate models are unchanged.
