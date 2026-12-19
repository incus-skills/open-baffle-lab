# 2026-12-14 — Calibrated lateral drawing profile and horn/cover axial relationship

## Working position

This increment continues PR #64 on `investigation/ft17h-modular-assembly`. It is an evidence-analysis increment only: no CAD geometry, parameter value, component placement, or test assertion was changed. PR #64 remains draft and unmerged.

## Exact-head validation rechecked

The previously active exact-head workflow run #581 has completed successfully:
- Head: `eeed411eea9a53ec51a29c5440644499fb6477f7`.
- Run: https://github.com/incus-skills/open-baffle-lab/actions/runs/49415934176
- Job: `152103437791`, Devuan Freia / FreeCAD `1.1.3+dfsg-3`.
- All 11 pure-Python test modules passed, followed by the motor, aluminium-cover, horn/unified phase-plug and top-level assembly smoke stages. The validation artifact was uploaded as #16820600900:
  https://github.com/incus-skills/open-baffle-lab/actions/runs/49415934176/artifacts/16820600900
- The assembly smoke stage reached its terminal report and returned PASS. This remains headless construction/persistence evidence, not local interactive inspection or physical fit validation.

## Drawing source and calibration method

Inspected the Library raster `fostex_FT17H.png` (1385 × 626 pixels), specifically its lateral elevation. The image is treated as a scaled but potentially anisotropically resized raster. Horizontal and vertical scales were therefore fitted independently from the labelled dimensions; no unlabeled feature was promoted to a canonical dimension.

Measured raster spans (pixel centres, approximate):
- Horizontal Ø87 dimension: 515 px over 87 mm, or 5.9195 px/mm.
- Horizontal Ø65 dimension: 377 px over 65 mm, or 5.8000 px/mm.
- Vertical 49.5 mm dimension: 308 px, or 6.2222 px/mm.
- Vertical 38.5 mm dimension: 240 px, or 6.2338 px/mm.

Least-squares scale estimates through the origin:
- Horizontal: 5.8767 px/mm. The two independent horizontal calibrations differ by about 2.1%; retain a conservative approximately ±1% scale uncertainty and do not use this calibration for fine radial inference yet.
- Vertical: 6.2266 px/mm. The two independent vertical calibrations agree within about 0.2%, making the vertical calibration materially stronger.

A cross-check between the two labelled vertical datum levels gives 68 px / 6.2266 px/mm = 10.921 mm, compared with the labelled difference 49.5 - 38.5 = 11.0 mm. The 0.079 mm residual is within raster edge/endpoint uncertainty and supports the vertical calibration.

## Unlabelled central top-profile step

Across the central flat portion of the lateral elevation, the upper horizontal edge occupies rows 184–185 and the lower horizontal edge is at row 190. Their centre-to-centre separation is approximately 5.5 px.

Using the vertical calibration:
- Raster-derived separation: 5.5 px / 6.2266 px/mm = 0.8833 mm.
- A 0.9 mm separation would occupy 5.604 px at this scale.
- Difference between the raster estimate and 0.9 mm: approximately 0.017 mm, far below defensible raster measurement precision.

Record this as **approximately 0.88 mm, provisional/image-derived**, with a conservative uncertainty of about ±0.15 mm from line thickness, edge selection and raster sampling. It is not a drawing-stated dimension.

The geometry at the adjacent edges matters: the sloping profile rises from the Ø65-width shoulders to the lower of the two central horizontal lines. The upper line is a separate, narrow central top edge. Thus the lateral view contains two distinct axial levels separated by approximately 0.9 mm; this is not merely an overall-dimension rounding effect.

## Relationship to current CAD parameters

Source inspection at the exact PR head found:
- `aluminium_cover.py` models a thin annular cap with provisional sheet thickness 0.5 mm, a 7.1 mm section height, and a separate sloping external contour.
- `front_case.py` retains `horn_protrusion_from_cover = 1.0 mm`, labelled user-confirmed, with provenance explicitly noting that its axial placement remains subject to reconciliation with the 49.5/38.5 mm drawing datums.
- `assembly/driver.py` places the horn-mouth top land 1.0 mm beyond the cover's current `cover_rear_face` reference. The assembly smoke test asserts this exact 1.0 mm relationship.
- The assembly report's overall horn-to-rear-case surface distance remains 50.4 mm against the 49.5 mm drawing dimension: a 0.9 mm difference.

The raster's approximately 0.88 mm central step is strikingly close in magnitude to both the 0.9 mm assembly discrepancy and the current 1.0 mm horn/cover offset. It is therefore a credible clue to the disputed interface, but it is not yet proven to be the same pair of physical surfaces. The 0.88 mm step could represent the cover's local cap/seat thickness, an axial setback, or a related transition in the horn/cover stack. The drawing's unlabelled lines alone do not identify those surfaces unambiguously.

**No sign, datum or geometry correction is selected in this increment.** In particular, do not simply replace 1.0 with 0.9, or subtract 0.9 mm from the assembly depth. First register the complete lateral CAD silhouette against the calibrated drawing and identify which CAD faces correspond to the upper and lower raster lines and to the 49.5/38.5 mm dimension endpoints.

## Evidence boundary

- Drawing-stated: Ø87, ×65, 49.5 mm and 38.5 mm.
- Raster calibration: horizontal/vertical pixel scales calculated from those labelled dimensions; horizontal scale is less consistent than vertical.
- Image-derived provisional observation: approximately 0.88 mm separation between the two central horizontal profile edges.
- Existing CAD construction values: cover sheet thickness 0.5 mm; cover section height 7.1 mm; horn/cover placement offset 1.0 mm.
- Calculated validation observation: 50.4 mm CAD surface distance versus 49.5 mm drawing dimension.
- Unresolved: physical identity and orientation of the two central profile lines relative to the CAD cover top/underside, horn annular land, cover rear-most sloping edge and flange datum.

No local FreeCAD/Neko session was available. The user's local document was not inspected or modified.

## Bounded next action

Produce a registered lateral-profile overlay using the calibrated independent X/Y scales. Compare the cover's top edge, cap underside, outer sloping contour, horn-mouth land and flange datum separately. Test competing datum mappings without changing production geometry; only after the mapping explains both the local approximately 0.88 mm step and the overall 49.5/38.5 mm dimensions should a provisional parameter or placement be revised.
