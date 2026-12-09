# FT17H mounting-pattern geometry

_Status: calculation preserved from prior modelling proposal; drawing inputs visually checked; CAD implementation/independent verification pending_

## Purpose

Preserve the geometric construction used to place the four mounting holes on the stated pitch-circle diameter.

## Inputs

| Input | Value | Unit | Status |
|---|---:|---|---|
| Pitch-circle diameter D_PCD | 76 | mm | Drawing callout, visually checked against Library file fostex_FT17H.png |
| Hole count | 4 | — | Drawing callout 4-Ø4.5, visually checked |
| Hole diameter | 4.5 | mm | Drawing callout, visually checked |
| Angular arrangement | 45°, 135°, 225°, 315° | degrees | Derived from the visibly diagonal four-hole arrangement and centreline geometry; angle convention defined below |

Source drawing: Library folder `/fostex_FT17H/fostex_FT17H.png`. The source image is not yet committed to this repository, so this record retains an external Library dependency.

## Coordinate convention and method

Angles are measured counter-clockwise from +X, with the mounting-pattern centre at (0,0).

Pitch-circle radius:

r = D_PCD / 2 = 76 mm / 2 = 38 mm

For each hole centre:

x_i = r cos(theta_i), y_i = r sin(theta_i)

For the four diagonal positions, |x| = |y| = r / sqrt(2):

| Hole angle | X (mm) | Y (mm) |
|---:|---:|---:|
| 45° | +26.8701 | +26.8701 |
| 135° | -26.8701 | +26.8701 |
| 225° | -26.8701 | -26.8701 |
| 315° | +26.8701 | -26.8701 |

## Result and status

- Pitch-circle radius: **38 mm**, derived from the drawing-stated Ø76 mm PCD.
- Nominal hole-centre coordinates: **±26.8701 mm** in X and Y for the diagonal arrangement.
- Hole diameter: **4.5 mm**, drawing-stated.
- Flange diameter: **87 mm**, drawing-stated.

The source callouts and diagonal layout have now been visually checked against the original Library drawing. The coordinate calculation is still not independently checked against a constructed FreeCAD feature. It is not a physical-unit measurement or proof of successful CAD implementation.

## Separate inner three-feature pattern — raster-derived provisional coordinates

The drawing front view contains three inner fixing features distinct from the four Ø4.5 mm outer case-mounting holes. Their centres are nominally 120° apart, with the upper feature at 90° in the adopted coordinate frame and angularly midway between the two upper outer holes.

A first raster reading against the drawing centre axes and the known Ø76 mm outer PCD gives an approximate inner radius of 7.1 mm. This is not a drawing-stated dimension and is not an independently registered physical measurement.

Using \(R_i\approx7.1\) mm, \(\theta_i=90°,210°,330°\), and the same origin:

| Inner feature angle | X (mm) | Y (mm) |
|---:|---:|---:|
| 90° | 0.00 | +7.10 |
| 210° | -6.15 | -3.55 |
| 330° | +6.15 | -3.55 |

The drawing suggests that this nominal pattern shares the central axis, but the CAD parameters should retain independent centre offsets (c_{ix},c_{iy}) so registration and physical inspection can test the assumption. The drawing does not specify the inner feature/hole diameter or complete shape. Do not apply the outer Ø4.5 mm callout to these inner features.

## Verification plan

1. On FreeCAD implementation, inspect all four hole feature centres.
2. Verify each centre radius sqrt(x_i² + y_i²) = 38 mm within a declared modelling tolerance.
3. Verify pairwise symmetry and compare the model's front projection with the drawing.
4. Save, close, reopen and repeat the geometry inspection before claiming persistence.

## Reuse history

This record formalises the mounting-pattern calculation from the earlier proposed CAD construction. The result is preserved/reused, not recalculated from scratch in this update. The source inputs have now been visually checked against the original Library drawing; no independent FreeCAD geometry check has yet been performed.
