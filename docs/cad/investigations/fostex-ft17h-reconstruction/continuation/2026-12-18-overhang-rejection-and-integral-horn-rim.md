# 2026-12-18 — Rejection of the overhang reconstruction

## User correction

The Library image `overhang.jpg` is a view of an **incorrect reconstruction**, not a source reference for the FT17H. The visible projecting ledge/overhang in that image must not be carried into the model.

The user clarified the physical topology:

- There is no such overhang on the driver.
- The horn rim and its sloping external profile are one continuous part.
- Do not model the rim as a separate component, add a projecting lip/ledge at the slope-to-rim junction, or use `overhang.jpg` to derive a dimension or profile station.

This is a user-confirmed correction to the reconstruction, not a new dimensional observation.

## Source audit at branch head

Branch inspected: `investigation/ft17h-modular-assembly`, head `74d6614aa8673df526aaef9b13a97de90a4a3b59`; PR #64 remains open and unmerged.

Relevant existing builders:

- `freecad/python/ft17h/components/front_case.py` owns the tractrix passage and its revolved mouth land/profile.
- `freecad/python/ft17h/components/mounting_flange.py` owns the Ø87 mounting flange and the provisional front conical transition. The transition is currently an additive PartDesign Revolution inside the existing `MountingFlange` Body, with a one-valid-solid postcondition. It is not a separate top-level assembly component.
- `freecad/python/ft17h/components/aluminium_cover.py` owns the distinct removable aluminium cover. That cover remains a separate component and is not the horn rim.

The current source therefore already distinguishes the removable aluminium cover from the structural front transition. However, the exact boundary between the horn mouth/rim profile and the external sloping profile must be represented as one continuous physical part; the incorrect rendered overhang is not a basis for changing any station or parameter. The existing builder split and profile junction need a targeted topology review before changing ownership or merging component builders. Do not mistake a shared Body's multiple PartDesign features for separate physical parts, or separate CAD Bodies for proof of separate physical parts.

## Evidence and parameter treatment

- `overhang.jpg`: rejected reconstruction/render; retained only as a negative regression reference.
- User statement: direct user-confirmed topology correction (no overhang; rim and sloping external profile are one part).
- Existing drawing-defined and image-derived dimensions: unchanged.
- Existing 7.5 mm cone rise and Ø41.5 mm central interface remain image-derived/provisional respectively; this correction does not promote or revise them.
- No new physical measurement, calibrated profile station, fit, or tolerance is established.

## Work boundary and next implementation

This audit does **not** claim the erroneous geometry has already been removed from the FreeCAD source. Before changing the meridian, identify the exact rim-to-slope junction in the existing source and preserve the drawing-governed dimensions and the separate removable cover. The implementation must then:

1. define the rim and external slope as one continuous closed meridian and one physical component;
2. remove the spurious projecting ledge shown in `overhang.jpg`;
3. retain the mounting flange's required outer mounting geometry and the separate aluminium cover;
4. keep all unknown section dimensions explicitly provisional/unresolved rather than scaling the rejected render;
5. add a regression test for the no-overhang topology and single-part continuity, plus the existing one-valid-solid and screw-seat checks.

The exact geometry correction and its tests remain pending; no CAD source or executable test was changed in this documentation-only record. The Skillselion `freecad-scripts` skill was loaded using `skill:github/awesome-copilot#freecad-scripts`, and its `references/geometry-and-shapes.md` and `references/scripting-fundamentals.md` were consulted. No local FreeCAD GUI/Neko inspection or physical measurement was available.


## Parameterized implementation follow-up — 2026-12-18

The user directed that the drawing be constructed with editable provisional values where direct measurements are absent, rather than leaving the geometry unmodelled pending measurements.

Updated `freecad/python/ft17h/components/mounting_flange.py`:

- Added named `front_cone_rim_radius` (20.75 mm default, provisional and constrained to `cover_id / 2`) and `front_cone_base_station_z` (0 mm datum). The Ø65 base radius remains derived from `cover_od / 2`.
- The external profile is represented as one slope beginning at the upper horn rim (20.75 mm radius, z=-7.5 mm using the existing provisional 7.5 mm rise) and reaching the Ø65 base at z=0. No extra radial lip or separate rim segment is inserted between the upper rim and slope.
- The upper rim radius is constrained to the central cover-ID interface, so changing that interface requires changing the rim parameter consistently rather than silently creating a discontinuity.
- Motor screw-seat slope and axial coordinates use the named upper rim radius and cone base. The three axial counterbores and shank-clearance paths therefore follow the same parameterized cone.
- The removable aluminium cover remains separate. Existing flange OD/PCD/mounting-hole pattern and motor screw angular registration were not changed.

Added pure-Python regression tests in `freecad/tests/test_mounting_flange_profile.py` for the direct rim-to-slope profile, coupled rim/interface perturbation, cone-base datum perturbation and screw-seat slope propagation.

Evidence status is retained: the rim/interface radius is provisional; the 7.5 mm rise is image-derived; z=0 is the flange-front datum. No physical measurement or dimensional certainty is claimed.

The exact-head CI workflow was triggered, but the first run became stale when the profile semantics were corrected from an initially misnamed Ø65 base radius to the actual upper horn rim. The current branch head has a newer exact-head run queued/pending. Do not treat the earlier run as validation of the corrected source. Local FreeCAD GUI inspection and physical conformance remain unverified.


### Parameter semantics correction and exact-head regression repair

A source review caught that the first parameter naming pass had assigned the Ø65 cone base radius to the name `front_cone_rim_radius`. That was incorrect: the horn rim is the upper, central Ø41.5 interface (radius 20.75 mm); the external slope expands outward from that rim to the Ø65 base (radius 32.5 mm).

The current implementation corrects this:
- `front_cone_rim_radius = 20.75 mm`, provisional and constrained to `cover_id / 2`;
- `front_cone_base_station_z = 0 mm`, drawing/front-face datum;
- `front_cone_height = 7.5 mm`, image-derived estimate, so the upper rim station is calculated at z=-7.5 mm;
- cone base radius remains `cover_od / 2 = 32.5 mm`.

The first exact-head run on the intermediate naming state failed in the pure-Python suite: an undefined local `inner_radius` and a missing guard against cover-ID/rim divergence. Both were corrected; the motor screw-seat helper now rejects a rim radius inconsistent with the central interface. The test perturbations change the cover ID and rim radius together.

Latest source/test head at this update: `57e480c32f09a5f00ecccfedc4c684e37105c07b`. Its exact-head FreeCAD workflow has been queued; no pass is claimed yet. Earlier failed/intermediate runs are not validation of this corrected head.


## Horn-passage / mounting-flange junction implementation — 2026-12-18

The follow-up source inspection established that the existing builders had no shared geometric interface contract between the tractrix horn passage and the flange-owned external cone. The source BReps overlapped, but the external slope was positioned from the provisional Ø41.5 cover interface rather than the horn passage's actual outer mouth-land boundary. The prior tests checked the cone profile in isolation and therefore did not test the no-overhang requirement at the horn/flange junction.

### Parameterized interface

Updated `freecad/python/ft17h/components/mounting_flange.py`:

- Added `resolve_conical_interface()`, which calls the front-case builder's existing tractrix meridian function and resolves the upper external-slope endpoint from the same horn parameters and assembly placement used by `front_acoustic_stack`.
- With the current construction inputs (Ø40 mm horn mouth ID, 0.8 mm normal-offset wall, 0.8 mm radial mouth-land extension, horn passage placement Z=-8.0 mm), the outer mouth-land edge is radius 21.6 mm at global Z=-7.200143 mm. The visible external slope now runs directly from that point to the Ø65 base radius 32.5 mm at the Z=0 flange datum. The profile has no separate projecting rim/lip segment.
- The independent 7.5 mm image-derived height estimate is retained as `front_cone_height_reference_estimate`; it is no longer forced onto the visible slope station. The visible slope height (7.200143 mm at current defaults) is calculated from the shared rim and base stations.
- The 20.75 mm central overlap-root radius remains derived from `cover_id / 2`. A 0.3 mm `front_cone_join_overlap_depth` is explicitly a provisional Boolean-construction allowance, not a physical dimension or tolerance. Its root station lies inside the horn mouth land; the external slope begins at the horn land's outer edge.
- Independent overrides of derived rim radius/station/height are rejected, preventing a stale duplicated value from recreating the mismatch.
- `motor_screw_seat_datum()` now uses the same resolved external-rim radius and station as the cone profile, so all three screw-seat calculations follow the actual shared slope.

### Assembly representation

Updated `freecad/python/ft17h/assembly/driver.py`:

- The cover placement is resolved before building the flange, so the horn passage placement is known first.
- The same `front_case` parameter set and `horn_passage` Z placement are passed to both the flange interface resolver and the front-acoustic-stack builder.
- The assembly composes the editable source Bodies into one derived `Part::Feature`, `FrontHornFlangeIntegral`, by Boolean union. The positive-volume common region and one-valid-solid result are mandatory. The source `MountingFlange` and `TractrixHorn` Bodies remain in the document as hidden builder-owned construction sources; the fused object is the single visible physical-member representation. The aluminium cover remains a separate removable component.
- This preserves independent builder ownership and parameter/evidence records while representing the user-confirmed continuous horn-rim/external-slope part as one assembled solid. The fused feature is regenerated by the assembly builder; it is not a replacement source of truth.

### Regression and validation changes

- `test_mounting_flange_profile.py` now tests the direct horn-outer-rim-to-base slope, hidden overlap root, propagation of horn mouth/wall/land/placement changes, rejection of independent derived-rim overrides, and screw-seat use of the same resolved slope.
- `test_driver_assembly.py` checks that the same horn parameter set and placement reach the flange builder and that the assembly exposes the fused one-solid representation.
- `headless_driver_assembly_smoke.py` checks positive common volume, a valid one-solid union, source/union volume bounds, exact rim radius/station correspondence and records the volume-identity residual. Headless FreeCAD has no GUI `ViewObject`; visibility assertions are therefore conditional on that API being present, while BRep checks remain unconditional.
- `.github/workflows/freecad-ci.yml` gates the report on the joined one-solid BRep, positive overlap, shared rim radius/station and the separate 7.5 mm image-derived reference.

### Exact-head CI history

- Commit `7ac482a5de3cffcf6476397dfe2f963b358d6cf8`, run [#50389725617](https://github.com/incus-skills/open-baffle-lab/actions/runs/50389725617): failed in the top-level assembly smoke because headless FreeCAD exposes `ViewObject` as `None`. The implementation now checks for an actual view object before setting or asserting visibility; geometry assertions were not relaxed.
- Commit `615d37c6f4bf42f50d7a882ac9703c1309be598c`, run [#50390053237](https://github.com/incus-skills/open-baffle-lab/actions/runs/50390053237): passed the positive-overlap and one-solid checks but failed an overly strict floating-point inclusion/exclusion equality for OCCT `common` and `fuse` volumes. The check was replaced with topological/volume-bound assertions (union contains material from both sources and removes the positive-volume duplicate intersection), while the residual is retained in the report for inspection.
- Commit `c0fd315ed3b8dee19d408115cefbee502f934107`, run [#50390712528](https://github.com/incus-skills/open-baffle-lab/actions/runs/50390712528): the new fusion passed the positive-overlap, one-valid-solid and volume-bound checks. The report logged flange 21302.949625007 mm³, horn 1315.667259356 mm³, common 16.849932198 mm³, joined 22601.768069202 mm³ and inclusion/exclusion residual 0.001117036 mm³. The smoke then failed because its separate screw-seat assertion still recomputed the cone using the superseded cover-ID rim/old axial origin. The smoke assertion now consumes the same `front_cone_interface` rim radius and station as the builder and screw-seat calculation; this is a test-datum correction, not a geometry relaxation.
- Commit `3818f5c423da12c23b68b6c4114c6dd2b70066d4`, run [#50390313189](https://github.com/incus-skills/open-baffle-lab/actions/runs/50390313189), was cancelled when the follow-up assembly-handle and registry commits superseded it; it is not a validation result.
- The derived physical member is now registered as `front_horn_flange`, exposed in the top-level assembly handle and presentation-object map, and documented in the assembly architecture/inventory. The exploded presentations retain it as a fixed reference member; they do not split the integral part into separate flange and horn steps.
- Exact source/test head `725b88e1c96a94ea03355f4e16c7eff8216c2df4` passed Debian Testing / FreeCAD `1.1.3+dfsg-3` run [#50390935895](https://github.com/incus-skills/open-baffle-lab/actions/runs/50390935895). Duplicate run [#50390945137](https://github.com/incus-skills/open-baffle-lab/actions/runs/50390945137) was cancelled after the same source head had a run in progress; it is not a separate result.
- Artifact [#17268795423](https://github.com/incus-skills/open-baffle-lab/actions/runs/50390935895/artifacts/17268795423), SHA-256 `1065064fd13afdb846ed5b2acb622896fde854483124991bf3870efa2988480e`, was downloaded and inspected. The joined BRep is valid with one solid, bounds X/Y ±43.5 mm and Z=-8.0 to +4.356128 mm; source common volume is 16.849932198 mm³ and joined volume 22601.768069202 mm³. The report also confirms three motor screw seats, no screw/host or screw/cover BRep intersection, four flange through-holes, counterbores confined to the bevel, assembly save/reopen, exploded detail switching and exploded restore/save/reopen. Assembly and persisted-member counts are 27; solid-bearing object count is 24; complete-driver exploded moves are 20.
- The headless report explicitly marks GUI visibility as unavailable because FreeCADCmd has no `ViewObject`; the helper sets source/derived visibility when that GUI API exists, but this run does not prove the local viewport appearance. The visible slope/rim continuity is validated by the derived profile equality and one-solid fusion, not by local visual inspection.
- Follow-up branch-head run [#50391427851](https://github.com/incus-skills/open-baffle-lab/actions/runs/50391427851) passed on `9a461729dc6741007c058005656665dd516cb095` after the assembly README, component inventory, progress and continuation updates. A compare from the tested source/test head `725b88e1c96a94ea03355f4e16c7eff8216c2df4` confirmed that the subsequent commits through the skill-reference refresh touch documentation only (`PROGRESS.md`, FreeCAD skill reference, assembly README/inventory and continuation record/index). The later continuation/index refreshes are documentation-only as well. No CAD source, tests or workflow changed after the passing source/test head.

### Evidence boundary and resume point

`overhang.jpg` remains a rejected reconstruction and was not used to derive dimensions. The new rim station is a calculation from the existing horn builder's provisional wall/land parameters and the assembly placement; it is not a physical measurement. The 0.3 mm overlap is a CAD construction allowance only. The 7.5 mm image-derived estimate remains independently visible in the parameter record. The generated one-solid Boolean result, if CI passes, establishes CAD topology/validity in the pinned runtime only; local FreeCAD GUI appearance, physical continuity/material construction and physical dimensions remain unverified.

Next: obtain a local FreeCAD GUI/Neko observation of the regenerated `FrontHornFlangeIntegral` and confirm the viewport has no visible lip at the horn-rim/external-slope junction. Keep the 7.5 mm image estimate, 0.3 mm Boolean overlap and horn wall/land inputs explicitly provisional; request physical measurement only where it can distinguish the remaining axial/profile uncertainty. Do not merge/rebase PR #64.
