# 2026-12-18 — Phase-plug angular registration and bullet profile

## Objective and image evidence

This continuation records the phase-plug correction requested from two Library images:

- `fostex_ft17h_angled-left_1.jpg`: current/regression CAD view showing the three phase-plug radial arms and three corresponding motor-fixing screw locations. User direction: rotate both patterns anticlockwise so one arm and its corresponding screw lie on the 12-o'clock centreline.
- `fostex_ft17h_angled-left_1.png`: photographic comparison of the physical FT17H phase plug from a similar oblique angle. It is qualitative profile evidence, not a calibrated drawing or dimensional source.

The two images have distinct roles: the JPG establishes the required angular correction; the PNG guides qualitative bullet silhouette reconstruction. Neither image supplies a reliable millimetre scale.

## Changes made

- Phase-plug `support_phase` changed from 0° to 90° in the component-local FreeCAD frame (+X right, +Y up). This is the user-directed anticlockwise rotation to 12 o'clock.
- Motor `fixing_pattern_phase` changed to 90° as the current default, but the front acoustic assembly now treats `phase_plug.support_phase` as the authoritative datum. It derives the motor screw pattern phase from that value and rejects a conflicting independent motor-phase override.
- The top-level driver now passes the motor builder's resolved parameters to the separate visible screw-solid builder. This prevents the displayed screw solids from silently reverting to a stale independent motor phase.
- Added a pure helper for radial-support centre directions and a regression test comparing the angular positions of all three support arms and all three screw centres (radii intentionally differ).
- Updated motor and fastener metadata to distinguish the image-derived screw-pattern radius from the user-directed/assembly-derived angular phase.
- Revised the provisional bullet stations to a short rounded tip followed by a more nearly conical flank and the existing constant-radius rear barrel. The total length, 2.0 mm tip-transition station, 4.0 mm barrel length and 4.2 mm maximum radius remain unchanged provisional scaffold values. The shape change is qualitative, guided by the PNG, and is not a dimension extraction.

## Evidence and interpretation boundaries

- Angular orientation: user-confirmed geometric registration, 90° + 120°k; not an image-measured angle.
- Screw pattern radius: remains image-derived preliminary at 24.7 mm; unchanged by this correction.
- Bullet profile: image-observed qualitative topology/silhouette; all numerical stations remain preliminary.
- Phase-plug support radial/axial dimensions and carrier interface remain provisional.
- The three screws' centre locations are rotated with the arms. Their simplified Phillips cross recesses are not being assigned an additional independent clocking requirement.
- The separate small central three-point drawing datum, four outer flange screws and central PCB retaining screw remain distinct from the three motor/phase-plug fixing locations.

## Validation

- Added `test_phase_plug_angular_registration.py` for 12-o'clock phase, threefold arm/screw angular correspondence, rejection of independent conflicting motor phase, and bullet profile station ordering.
- Updated existing fastener-reference and FreeCAD smoke expectations from 0° to 90°.
- Exact source/test head `5b04ef5228b427fcae13227121a64a7c384cf103`, run [#50397881326](https://github.com/incus-skills/open-baffle-lab/actions/runs/50397881326), failed its pure-Python test stage (75 passed, 4 failed, 2 subtests passed). The failures were stale expected screw angles/centres, a stale bullet-tip radius expectation, and a report lookup that assumed a test-double motor builder returned the phase field. All four were corrected: expected centres are now 90°/210°/330°, tip radius is 0.25 mm, and the report safely falls back to the assembly-resolved phase for test doubles.
- Follow-up exact source/test head `d23424206f0508feb877f8247e3377331de83b36`, run [#50398083795](https://github.com/incus-skills/open-baffle-lab/actions/runs/50398083795), reached the pure-Python stage: 78 passed and one failed. The remaining failure was a stale architecture-test expectation that the motor default phase was 0°; it has been corrected to 90°.
- Follow-up head `08c8437f0834d0a7a3b7fca3265e2555ebacb142`, run [#50398243580](https://github.com/incus-skills/open-baffle-lab/actions/runs/50398243580), passed the pure-Python stage but failed the FreeCAD motor save/reopen smoke. The failure was a hard-coded probe at the old +X screw location `(24.7, 0)`; the actual pilot was correctly rotated to +Y. The smoke now probes the first centre from the resolved `concealed_centres` data rather than duplicating a coordinate.
- Current source/test head: `bd2ed36f292eba07f2ead199b557e15f77086c3f`. Exact-head CI rerun is pending; no passing result is claimed.
- No local FreeCAD GUI/Neko visual inspection is claimed. The regenerated angled view still needs inspection against both images, especially whether the arm and screw at +Y are visually registered and whether the nose/barrel silhouette is improved.

## Next action

Inspect the exact-head CI run and failure logs. If it passes, inspect a locally regenerated FreeCAD view at the same oblique orientation as the two Library images. Keep the 90° angular datum fixed unless the user revises it; refine only the qualitative profile if the visual comparison identifies a specific mismatch. Do not infer physical dimensions from the perspective image. Keep PR #64 open/draft and do not merge or rebase.
