# FT17H — shared nominal datum and magnetic-gap interpretation

_Date: 2026-12-11_  
_Working branch: `investigation/ft17h-constrained-mounting-flange`  
_Status: drawing-derived nominal datum interpretation updated; image measurement still pending._

## Working position at handoff

The current work is the evidence-led FreeCAD reconstruction of the Fostex FT17H. The original technical drawing `fostex_FT17H.png` is held in the user's Library at `/fostex_FT17H/fostex_FT17H.png`; it is not committed to the repository.

The user challenged the earlier wording that treated common concentricity only as a working geometric hypothesis. Reconsideration of the drawing supports a stronger interpretation: the four outer mounting holes, three inner drive-unit fixing positions, and acoustic features (throat, mouth and central phase-plug axis) are represented about one common centreline. This is the nominal geometry communicated by the drawing and should be encoded in the CAD datum.

## Evidence interpretation

- The four outer mounting holes are explicitly dimensioned on a Ø76 mm PCD.
- The drawing front view shows three inner fixing positions at nominal 120° spacing, centred on the same drawing axes.
- The throat, mouth and central phase-plug geometry are drawn concentrically about that same centreline.
- The bare-drive photograph with phase plug shows three drive-unit fixing holes that the user identifies with the corresponding three front-case fixing positions.
- The drawing therefore supports a shared nominal centre for the flange mounting pattern, inner fixing pattern and acoustic axis.

This is stronger than a free hypothesis. It is a drawing-derived nominal design relationship. It does not, however, establish a numerical manufacturing concentricity tolerance or prove that every physical unit is perfectly concentric.

## Datum policy adopted

Use the centre of the four-hole flange pattern / drawing axes as the primary front-view XY datum.

Nominal CAD geometry:
- Four outer mounting holes follow the drawing's Ø76 mm PCD and diagonal arrangement.
- Three inner drive-unit fixing positions are centred on the same datum, with their 120° arrangement.
- Throat, mouth and phase-plug axis are nominally concentric with that datum.

Evidence/inspection geometry:
- Preserve image-derived centre estimates and per-landmark residuals.
- Do not force measured image landmarks to exact coincidence during registration.
- Report centre offsets, rotation, scale and residuals as evidence, including uncertainty and image-plane limitations.
- Treat any measured offset as a deviation or unresolved registration effect until independent evidence supports a physical design offset; do not silently redefine the nominal datum.

The approximately 7.1 mm inner pattern radius remains a drawing-raster estimate, not a dimensioned callout. The three fixing-feature diameter and detailed geometry remain unresolved.

## Voice-coil and magnetic-gap interpretation

The nominal 16 mm voice-coil dimension is user-identified, but the drawing and photograph do not yet establish exactly which physical diameter convention it denotes or which visible image boundaries correspond to it. It must not currently be used as a direct pixel-to-millimetre calibration.

The two visible magnetic-gap boundaries in the bare-drive-without-phase-plug photograph must be identified and measured independently from the common centre:
1. inner gap boundary (pole-piece side);
2. outer gap boundary (surrounding magnetic structure side).

Keep separate:
- nominal voice-coil diameter and its convention (former OD, winding OD or other);
- inner and outer magnetic-gap diameters;
- former wall thickness;
- winding radial build;
- radial clearance on each side.

The 0.15–0.25 mm former-to-pole-piece radial-clearance range supplied in the discussion is external typical engineering context, not an FT17H specification. It is a plausibility constraint only. It does not determine the opposite-side clearance or either gap diameter without the former/winding geometry.

## Repository changes in this work unit

- Updated `docs/cad/drivers/fostex-ft17h/drive-unit-registration.md` to adopt the shared nominal centreline and correct the calibration procedure.
- Updated `docs/cad/investigations/fostex-ft17h-reconstruction/INVESTIGATION-STATE.md` to supersede the earlier tentative-centre wording and record the revised interpretation.
- Added this continuation trace and linked it from `continuation/README.md`.

No FreeCAD macro geometry was changed in this increment. The registration macro's independent centre-offset fields remain useful for recording measured residuals, but the nominal arrangement should use the common origin. The nominal 16 mm reference circle remains an annotation/reference only until its physical correspondence is resolved.

## Next actions

1. Re-open the original drawing and identify the common centre/axes and the three inner fixing centres precisely enough to refine the existing raster-derived 7.1 mm pattern radius.
2. Inspect the two bare-drive photographs together. Mark the three corresponding fixing-hole centres in each; register the views and preserve all landmark residuals.
3. In the photograph without the phase plug, mark the inner and outer magnetic-gap boundaries independently and fit each circle relative to the common datum. Record eccentricity rather than forcing a perfect circle.
4. Determine whether the 16 mm nominal value denotes former outside diameter, winding outside diameter or another specified voice-coil convention. Until then, do not use it to calibrate the gap image.
5. Identify an independent scale reference in the same image plane, or derive scale from a drawing dimension whose corresponding visible feature is unambiguous.
6. Transfer the phase-plug centre from the with-phase-plug view into the common front-case frame using the three-hole correspondence.
7. Keep axial/Z placement separate from front-view registration.

No physical measurement, image-scale calibration, magnetic-gap diameter, voice-coil clearance or manufacturing tolerance was established in this work unit.
