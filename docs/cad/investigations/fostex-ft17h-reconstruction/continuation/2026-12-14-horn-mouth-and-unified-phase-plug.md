# 2026-12-14 — Horn mouth registration and unified phase plug

## User direction

Compare the technical drawing's side elevation horn section with the top elevation. The tractrix inner curve must terminate at the internal diameter of the horn mouth, not the outermost ring. The phase-plug ring, three radial arms and bullet must be one part. The cylindrical bullet barrel is provisionally 4 mm high, with a rounded taper from full barrel diameter to the forward tip following the isolated phase-plug photograph.

## Evidence inspected

Inspected Library images:
- `fostex_FT17H.png`: technical drawing with top elevation and side elevation.
- `fostex_ft17h-phase-plug.jpg`: isolated front photograph of the phase plug.

In the drawing top view, three closely spaced concentric boundaries surround the horn mouth. Raster registration against the Ø87 flange gives an innermost boundary of approximately Ø40 mm; the two outward boundaries are consistent with the separately modelled 0.8 mm wall offset and 0.8 mm flat annular land. The former Ø43 mm parameter tracked approximately the outermost ring and was therefore not the correct tractrix internal mouth diameter. The side elevation independently shows a narrow flat top edge around the horn mouth. The drawing is not a calibrated CAD source; Ø40.0 remains preliminary/raster-derived pending registration against a known image datum or physical measurement.

The isolated phase-plug photograph shows a central rounded bullet, cylindrical rear barrel, three radial arms and an annular ring. It establishes the connected topology and qualitative barrel-to-tip profile, not any millimetre dimensions.

## Source changes

- `components/front_case.py`: `horn_mouth_id` changed from 43.0 to 40.0 mm. Its status remains preliminary; provenance now identifies the innermost horn-mouth boundary in the top elevation and explicitly distinguishes the former outer-ring interpretation.
- `components/phase_plug.py`: added explicit preliminary `bullet_tip_length=2.0 mm` and user-requested `bullet_barrel_height=4.0 mm`; derived scaffold `bullet_length=6.0 mm`. The meridian has a rounded multi-station taper from 0.35 mm tip radius to 4.2 mm full radius at 2 mm, followed by a constant-radius 4 mm barrel. Support contact is moved to station 5 mm in the barrel.
- Corrected the meridian closure to return along the axis at the rear barrel plane. The previous closure directly from the last barrel station to the tip-axis origin introduced an unintended diagonal section and could leave a multi-solid revolution.
- Added a `Part::MultiFuse` output `PhasePlugUnified` linking the three builder-owned source objects. Source sketches/features remain as hidden editable construction operands; the assembled model exposes one fused part. The fused output receives a stable `ComponentID=phase_plug`.
- Top-level presentation maps the phase-plug component to the unified object. Legacy subcomponent selectors resolve to that same object but named exploded views now move only `phase_plug`, preventing duplicate translations.
- Updated architecture and FreeCAD smoke tests for the 40 mm inner mouth, 4 mm barrel/2 mm provisional tip transition, one valid fused phase-plug solid, and unified exploded presentation.

## Exact source commits

- Horn internal mouth diameter: `8221c113da713deb77c66692dbedcc1b765f465d`
- Initial phase-plug profile and fusion output: `044dc142c0399c681609a74f0fc3b7bf11fc0a98`
- Unified assembly presentation map: `73ae9e65396ea254250910ad7dfa2e6ff5410d64`
- Exploded presentation uses one phase-plug part: `21d200d09bd52431074afca5937632a305be7343`
- Architecture contract tests: `e4de19a4614428e26c54be8982d7b4a0663db4a1`
- FreeCAD BRep smoke assertion: `b5b77605327cc572031aec0850e70d47d1ce5779`
- Meridian closure and explicit barrel/tip checks: `8ee560f9301b8a3ff22f04ba325173c1523c2b99`
- Assembly test double update: `327dbfdc4a69a5369593cda9f654370dc15f9f4c`

## Validation boundary

No local FreeCAD/Neko RPC connection is available in this session. The new `Part::MultiFuse` result has not yet been executed in the pinned FreeCAD runtime. CI must confirm the Boolean is one valid solid and survives save/reopen. The pure-Python contract tests are not yet run in this session. The drawing-derived Ø40 mouth ID and 2 mm tip transition remain provisional; the 4 mm barrel height is the user's requested provisional dimension.

## Bounded next action

Run the exact-head Devuan Freia / FreeCAD 1.1.3 workflow. If the phase-plug Boolean fails to produce exactly one solid, inspect the individual common volumes and placements, and correct only the interface geometry without weakening the one-solid assertion. Then inspect the horn mouth and phase-plug profile in the user's local FreeCAD GUI.


## Exact-head CI result and process-isolation correction

- Pure-Python contract tests passed at source head `aa5f18efbd8d9b41e6436c292e367d7ab986e54c`.
- Workflow run [#49310494977](https://github.com/incus-skills/open-baffle-lab/actions/runs/49310494977) failed in the attempted single-FreeCAD-process runner before the top-level assembly smoke completed. Its console reported `Cannot access attribute 'Name' of deleted object` while transitioning from the completed motor smoke script to the assembly script. The uploaded artifact [#16764780113](https://github.com/incus-skills/open-baffle-lab/actions/runs/49310494977/artifacts/16764780113) contains the motor smoke FCStd and JSON report; motor geometry and save/reopen passed. It contains no assembly report, so no new phase-plug BRep result can be inferred.
- This is a FreeCAD document-lifecycle failure in the test orchestration, not a demonstrated geometry failure. The same-process runner `headless_freecad_suite.py` was removed and the workflow restored to two separate `FreeCADCmd` invocations inside the same Devuan container. The pinned packages are still installed once and the pure-Python suite remains in the same job.
- Workflow restoration commit: `069ffc4cabcb7d8b16fe96c8976767fe940f098d`.
- Unsafe runner removal commit: `17b1cb619656ff07e5bda95c892faa4631e0ec55`.
- The front-acoustic-stack test was updated for the 6 mm overall bullet and 4 mm barrel: `aa5f18efbd8d9b41e6436c292e367d7ab986e54c`.
- The separate-process exact-head run at head `17b1cb619656ff07e5bda95c892faa4631e0ec55`, [#49311067931](https://github.com/incus-skills/open-baffle-lab/actions/runs/49311067931), was in progress at this record's preparation. Re-query after subsequent documentation commits; no full geometry pass is claimed.


## Drawing-land radial construction correction and focused BRep smoke

A second inspection of the top-view concentric boundaries clarified that the 0.8 mm wall offset and 0.8 mm flat top land are two successive radial increments. The innermost tractrix diameter is approximately Ø40.0 mm, the wall's outer boundary approximately Ø41.6 mm, and the outside of the flat land approximately Ø43.2 mm. Updated `front_case.py` so the outer meridian endpoint is `mouth_radius + wall + flat_width`; the planar land is the annulus between `mouth_radius + wall` and `mouth_radius + wall + flat_width`. The face-colour detection area calculation now uses that same annular band. Source commit: `6a6320ee29bf3903810229e21e420a00c8819439`.

The full assembly smoke test previously hard-coded the old Ø43 mm/Ø21.5 mm mouth values. It now derives the inner mouth radius, throat radius, wall and flat width from the front-case builder parameter records, checks the separate 0.8 mm flat band, and calculates its expected annular BRep area from those inputs. Source/test commit: `db80214a66d30088d7568019fd49c7c9824a34ef`.

Added `tests/headless_horn_phase_plug_smoke.py` to validate the changed geometry independently of the unrelated PCB/case collision. It checks the horn's Ø40 mm internal mouth, valid horn BRep and planar annular land; bullet solid validity and 4 mm constant-radius barrel; three radial supports; positive common volume at bullet/support and support/carrier joints; one valid fused phase-plug solid; and save/reopen persistence. It writes `horn-phase-plug-validation-report.json`. The workflow now runs this focused smoke between motor and full-assembly smoke tests. Script commits: `d47edbfc5a8da50ff0f911c984d960a8a6a46e33`, `7113f0e28fbc0d2e877c43faaf41e2677d86770d`; workflow step commit: `58afd117c5370e94f57d19c3e521dc7853afb7b5`.

## Exact-head CI history

- [#49310494977](https://github.com/incus-skills/open-baffle-lab/actions/runs/49310494977), head `aa5f18efbd8d9b41e6436c292e367d7ab986e54c): pure-Python tests passed; experimental shared-FreeCAD-process runner failed during document teardown with `Cannot access attribute 'Name' of deleted object`. Motor smoke itself passed and produced artifact [#16764780113](https://github.com/incus-skills/open-baffle-lab/actions/runs/49310494977/artifacts/16764780113). The unsafe combined runner was removed.
- [#49311067931](https://github.com/incus-skills/open-baffle-lab/actions/runs/49311067931), head `17b1cb619656ff07e5bda95c892faa4631e0ec55): pure-Python tests and motor smoke passed. Full assembly smoke stopped at the existing PCB terminal-facing relief probe: 4.368 mm³ common volume at bounds `(-14.6,-30,19)` to `(14.6,-22,20)`. The horn/phase-plug portion occurs later in that script and was not reached. This is the same pre-existing PCB issue, not a result about the revised horn or phase plug.
- Exact-head run [#49311990814](https://github.com/incus-skills/open-baffle-lab/actions/runs/49311990814), source head `db80214a66d30088d7568019fd49c7c9824a34ef`, includes the separate-process workflow, focused horn/phase-plug smoke and dynamic full-assembly horn assertion. It was in progress at the time this record was updated; re-query before reporting its result.

## Remaining validation boundary

The 40 mm mouth diameter remains raster-derived/preliminary; the 2 mm tip transition and Ø8.4 mm bullet diameter remain preliminary. The 4 mm barrel height is user-requested provisional. The focused FreeCAD smoke is intended to establish valid connected BRep and persistence, not physical fit or acoustic correctness. The full-driver smoke remains independently blocked by the PCB relief overlap. No local FreeCAD/Neko GUI session is available here; user-side visual inspection is still required.


## Reinspection against the drawing and exact-head BRep assertion correction

The original Library technical drawing `fostex_FT17H.png` was materialised and visually inspected in this session. The top elevation supports three radial boundaries: the tractrix internal mouth (approximately Ø40.0 mm), the wall-offset outer boundary (approximately Ø41.6 mm), and the outside of the flat land (approximately Ø43.2 mm). These remain raster-derived, not dimension callouts. The side elevation shows the horn passage widening continuously towards this mouth and a narrow flat at the mouth. The existing `front_case.py` meridian preserves the sampled tractrix ID, normal-offset 0.8 mm wall and separate 0.8 mm land width; the mouth endpoint is at radius 21.6 mm. No acoustic-profile dimensions beyond the approximate mouth registration were promoted to drawing-specified status.

The isolated `fostex_ft17h-phase-plug.jpg` was also reviewed. The current phase-plug builder already creates a 4.0 mm constant-radius cylindrical barrel behind a 2.0 mm provisional rounded taper-to-tip, plus three radial supports and annular ring. It retains editable builder-owned source features and exposes `PhasePlugUnified` as one `Part::MultiFuse` result. The assembly presentation map uses only this unified object, avoiding duplicate exploded movement. The focused smoke test checks one valid fused solid and save/reopen persistence. Barrel height is user-requested provisional; tip profile, 2 mm transition and Ø8.4 mm full barrel diameter remain preliminary.

The exact-head run [#49312364846](https://github.com/incus-skills/open-baffle-lab/actions/runs/49312364846), head `e27e677483ff903036d0cfa16ff409b57f962f2b`, passed the pure-Python suite and motor smoke but failed the focused horn smoke before phase-plug assertions. The failing test expected only the 0.8 mm flat-land band area (radii 20.8–21.6 mm), whereas the actual mouth-end planar annular face spans from the tractrix ID boundary (radius 20.0 mm) to the outer land boundary (radius 21.6 mm), including both the wall-offset band and flat land. This is a regression-test boundary error, not yet a demonstrated horn BRep defect.

Corrected `headless_horn_phase_plug_smoke.py` to calculate and assert the actual mouth-end face area from tractrix ID radius to outer land radius, while reporting the wall outer diameter separately. No builder geometry or dimension was changed. Correction commit: `e891b85208e4f740e5c8c54cc70ddcd6781a49e0`.

## Remaining validation

The new exact-head run triggered by `e891b85208e4f740e5c8c54cc70ddcd6781a49e0` must confirm the horn mouth face and proceed through the one-solid phase-plug Boolean and save/reopen checks. The top-level assembly smoke and local GUI visual inspection remain separate gates. No local FreeCAD/Neko connection is available in this session.


## Follow-up: exact-head smoke failure and cover/flange/horn interface clarification

Rechecked exact-head workflow [#49313500647](https://github.com/incus-skills/open-baffle-lab/actions/runs/49313500647), head `2a42c6e1d2ed9806fe391954fba425fec3bc6017`. Pure-Python motor/voice-coil tests and motor geometry smoke passed. The targeted horn/phase-plug test did not reach its BRep assertions: it called `App.saveAs(fcstd_path)`, but FreeCAD 1.1.3 exposes saveAs on the document, not the FreeCAD module. Corrected this to `doc.saveAs(fcstd_path)` in commit `6ac7c437c823fd3493bf941e9e4f482eb4a0f2de`. This is a test harness/API correction; no geometry or assertion was weakened. Exact-head rerun is pending.

User clarified the aluminium-cover structural relationship: the cover underside is bonded to a mating surface belonging to the mounting flange and its transition bevel; that mating surface is itself part of the separately constructed horn. Thus the cover, flange/bevel and horn must remain separate component/builders, with coincident mating geometry and an explicit adhesive/interface relationship. The flange bevel is not a bevel on the horn-mouth outside edge. The horn mouth's outer edge remains unbevelled.

The aluminium-cover builder currently revolves a filled four-edge annular section (Ø65 OD, Ø41.5 provisional ID, 7.1 mm height, 1.3 mm provisional top land). It has no independently represented 0.5 mm sheet wall or bonded underside interface. User's 0.5 mm wall request is provisional. Do not model this as a closed cup or invent an independent bottom/base: the underside is the bonded mating face against the flange/horn surface. Keep the cover's inner face and the flange/horn mating surface as distinct component geometry. Next geometry increment must derive the cover's inner contour as a 0.5 mm offset of its external sheet contour and terminate it at the bonded interface, while keeping the mounting-flange transition bevel and horn passage separate. Add a focused section/BRep thickness and contact-coincidence test before full assembly smoke.


## Aluminium cover thin-cap implementation and CI failure follow-up

User clarified that the aluminium cover underside is bonded to a mating surface owned by the mounting flange and its bevel, and that mating surface is part of the separately built horn. The cover is therefore not a cup and must not grow an independent bottom/base or a deep inner cylindrical wall. The horn-mouth outside edge remains unbevelled. The component builders remain separate; the contact/bond relation must be represented by coincident interface geometry, not fused ownership.

Implemented a provisional thin annular cap section in `components/aluminium_cover.py`: top face plus outer sloping wall, offset inward by user-requested 0.5 mm, with a thin inner-edge return and underside bond face. Added `cover_wall_thickness=0.5 mm` with `provisional_placeholder` evidence status. Builder still owns `AluminiumCover` Body and external assembly placement. New focused test `headless_aluminium_cover_smoke.py` checks valid one-solid BRep, section stations, provisional thickness, and FCStd save/reopen. Added this test to `.github/workflows/freecad-ci.yml`. Changes: builder `3ac8f86893f3aef2c052966f9bed3cc5667c6794`; test `ad566badb6ad88463dc7bd9c42dd3230e274220d`; CI stage `ba0f3ef284f1302560eaad51be23840ad09e4613`.

The latest run [#49349320758](https://github.com/incus-skills/open-baffle-lab/actions/runs/49349320758), head `00e312f129d5368edce693ddc69f3a09b2ed3c35`, shows:
- Pure-Python suite: 43 passed, 2 subtests passed.
- Targeted horn/unified phase-plug BRep and save/reopen: PASS.
- Motor smoke: failed after successful construction/save/reopen because the script closed the source document, then attempted to close its invalidated wrapper a second time. Removed the duplicate close in `headless_motor_smoke.py`, commit `67d55ed51490b06014146c66ea0495b6a317c7f7`.
- Complete assembly smoke: PCB central terminal-facing relief probe still intersects 4.368 mm³. This is a genuine outstanding geometry/test mismatch; do not weaken the assertion. The builder authors the relief on +Y then rotates the board 180 degrees about its centre; the assembly test expects the relief at -Y. Investigate the applied TopoShape rotation and final BRep location before altering PCB geometry.

The new aluminium-cover test has not yet run on the pinned runtime. Bond-face coincidence with the flange/bevel/horn is also not yet tested. The cover section currently makes an explicit construction interpretation of the user's bonded thin-cap description; inspect its resulting section and compare against the drawing before treating the underside profile as settled. No local FreeCAD/Neko instance was available for GUI inspection.
