# FT17H mounting-flange reconstruction — first component

_Status: source drawing inspected; constrained native FreeCAD macro authored; FreeCAD execution and dimensional comparison pending._

## Source artifact

Primary source is the user's Library image:

- Library path: `/fostex_FT17H/fostex_FT17H.png`
- File: `fostex_FT17H.png`
- Raster dimensions: 1385 × 583 px
- The image remains in the user's Library; it is not copied into this repository. Clean-clone access to the original drawing is therefore not provided by this record.

The drawing presents a front view and a side elevation. The flange plan geometry is sufficiently dimensioned to construct its outer boundary and four outer mounting holes.

## Drawing-stated geometry

| Parameter | Value | Status |
|---|---:|---|
| Flange outside diameter | 87 mm | Drawing-stated |
| Outer mounting-hole count | 4 | Drawing-stated by `4-Ø4.5` callout |
| Outer mounting-hole diameter | 4.5 mm | Drawing-stated |
| Outer pitch-circle diameter | 76 mm | Drawing-stated |
| Hole angular arrangement | Diagonal, four equally spaced locations | Visible in drawing; interpreted as 45°, 135°, 225°, 315° |

The four-hole coordinates follow from the drawing-stated PCD and visible angular arrangement:

\[
R_{PCD}=76/2=38\text{ mm}
\]

\[
x,y=\pm\frac{38}{\sqrt{2}}=\pm26.8700577\text{ mm}
\]

These coordinates are calculated geometry, not independent measurements.

## Datum and orientation

Use a right-handed flange-local coordinate frame:

- Origin `(0,0,0)`: intersection of the drawing's central horizontal and vertical axes.
- Origin in plan: central axis of the flange.
- Sketch XY plane: flange front face.
- `Z=0`: flange front face.
- Positive Z: towards the rear of the driver.
- Positive X: right in the front view.
- Positive Y: up in the front view.
- Angles are measured counter-clockwise from +X.

This is a CAD coordinate convention chosen to make the plan and later axial records consistent. It is not an additional physical datum specified by Fostex.

## Image-derived and unresolved geometry

The drawing does **not** separately dimension flange thickness. The earlier drawing interpretation records approximately **3.0 mm** from raster inspection. This is only a provisional value needed to create a 3D Pad; it must remain explicitly image-derived and should be checked against a physical unit before the flange is treated as dimensionally reconstructed.

No flange fillet, chamfer, recess, counterbore, surface texture, material or manufacturing tolerance is inferred here.

The three inner fixing features are deliberately excluded from the flange sketch. Their count and 120° relationship are visible, but the inner feature's exact diameter, slot shape, depth and fastening geometry are not established by the dimension callouts. They must not be treated as another set of Ø4.5 mm holes.

## Native FreeCAD construction

Macro: [`build_ft17h_mounting_flange.FCMacro`](freecad/build_ft17h_mounting_flange.FCMacro)

The macro creates:

1. A PartDesign Body for the flange only.
2. A native Sketcher plan sketch with the Ø87 outer circle.
3. A Ø76 construction pitch circle.
4. Four Ø4.5 hole circles at the calculated diagonal coordinates.
5. Dimensional constraints on each circle's centre X, centre Y and radius.
6. A PartDesign Pad using a 3.0 mm raster-derived provisional thickness.
7. A spreadsheet evidence ledger and object properties recording source/status distinctions.

The pitch circle is construction geometry and is not included in the resulting solid. The four inner circles are profile voids; no separate inner fixing geometry is created.

The macro is a first implementation, not a completed reconstruction. Its Sketcher constraints, Pad behaviour and shape checks have not yet been executed in FreeCAD 1.1.3 during this work.

## Validation plan

### CAD validity

After executing the macro, record:

- FreeCAD version and macro revision.
- Whether the sketch reports fully constrained.
- Recompute result.
- Pad shape non-null and `Shape.isValid()`.
- Exactly one solid.
- Bounding box: 87 × 87 × 3.0 mm (the Z value is provisional).
- Comparison of generated volume with the analytical annular-plate volume for four Ø4.5 through-holes.
- Save path and a separate close/reopen persistence observation.

### Reconstruction correspondence

Separately compare the front orthographic view with the drawing:

- outer diameter;
- hole count and diameter;
- pitch-circle diameter;
- diagonal angular phase;
- calculated centre coordinates.

The 3.0 mm thickness remains raster-derived and should not be reported as drawing-conforming. No physical-unit measurement or manufacturing conformance is claimed.

## Scope boundary

This work models only the mounting flange. It does not add the three inner fixing features, horn-incorporating case/cage, rear housing, cover ring, three-screw joint, magnet/motor, diaphragm, phase plug or internal acoustic passage. Those remain separate evidence questions.
