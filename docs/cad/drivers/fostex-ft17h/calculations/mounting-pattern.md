# FT17H mounting-pattern geometry

_Status: derived from preliminary drawing transcription; not yet checked against the source image or CAD model_

## Purpose

Preserve the geometric construction used to place the four nominal mounting holes on the stated pitch-circle diameter.

## Inputs

| Input | Value | Unit | Status |
|---|---:|---|---|
| Pitch-circle diameter D_PCD | 76 | mm | Previously transcribed from supplied drawing; source image not yet linked/re-audited |
| Hole count | 4 | — | Previously transcribed from supplied drawing |
| Angular arrangement | 45°, 135°, 225°, 315° | degrees | Proposed symmetric placement convention; verify against drawing |

## Method

Pitch-circle radius:

r = D_PCD / 2 = 76 mm / 2 = 38 mm

For nominal hole centres at angles theta_i, measured counter-clockwise from +X:

x_i = r cos(theta_i), y_i = r sin(theta_i)

At the proposed diagonal angles, the coordinate magnitude is:

38 / sqrt(2) = approximately 26.8701 mm

The nominal centres are therefore:
- (+26.8701, +26.8701) mm
- (-26.8701, +26.8701) mm
- (-26.8701, -26.8701) mm
- (+26.8701, -26.8701) mm

## Result and status

- Pitch-circle radius: **38 mm**, derived from the transcribed 76 mm PCD.
- Nominal hole-centre coordinates: **±26.8701 mm** in X and Y for the proposed diagonal arrangement.
- Hole diameter: **4.5 mm**, retained as a source-dimension transcription, not calculated.
- Flange diameter: **87 mm**, retained as a source-dimension transcription, not calculated.

This is a geometric derivation from preliminary inputs. It is not a new physical observation, an independent verification of the drawing, or proof that the mounting pattern has been successfully constructed in FreeCAD.

## Verification plan

1. Recheck the source drawing's hole count, PCD, hole diameter and angular arrangement.
2. Compare the computed centres with the drawing's visible pattern and any explicit angular/coordinate dimensions.
3. After FreeCAD construction, inspect actual hole feature centres and verify that sqrt(x_i squared + y_i squared) = 38 mm within the declared modelling tolerance.
4. Save the FreeCAD file, reopen it, and repeat the geometry inspection before claiming persistence.

## Reuse history

This record formalises the mounting-pattern calculation from the earlier proposed CAD construction. No prior FreeCAD coordinate inspection or independent numerical check is currently recorded.
