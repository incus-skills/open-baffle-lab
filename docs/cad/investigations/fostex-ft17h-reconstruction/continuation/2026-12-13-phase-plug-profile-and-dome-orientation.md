# FT17H phase-plug profile and voice-coil dome orientation correction — 2026-12-13

## User evidence and interpretation

The user identified two additional Library photographs:
- `fostex_FT17H/fostex_ft17h-ldsound.ru-7_002.jpg`: front view of the installed dome and carrier.
- `fostex_FT17H/fostex_ft17h-ldsound.ru-8_002.jpg`: reverse view showing the dome, carrier and voice-coil former/winding relationship.

Inspected both images directly. The front photograph shows the convex dome face directed outward toward the horn mouth. The reverse photograph exposes the rear dome/former relationship. This resolves the prior orientation question: the dome's convex face is toward the horn (negative assembly Z); its skirt meets the former at the shared datum, with the former/motor extending rearwards (+Z). The images establish qualitative orientation and topology, not calibrated dimensions or an axial section.

The user also clarified the isolated phase-plug reference: the bullet retains its widest diameter toward the support/carrier ring plane and terminates level with that plane; it does not taper down before reaching the ring plane or continue as a tapered tail beyond it.

## Source changes

Updated:
- `python/ft17h/components/phase_plug.py`
- `python/ft17h/components/voice_coil.py`
- `python/ft17h/assembly/front_acoustic_stack.py`
- `tests/test_front_acoustic_stack.py`

Phase-plug construction:
- Replaced the old 12 mm double-taper scaffold with a 4.0 mm provisional bullet profile whose maximum 4.2 mm radius is maintained from the final profile station through the bullet end plane.
- The bullet end plane is now the carrier-ring start plane.
- The three support solids occupy the final 1.2 mm of the bullet's axial span and extend a further 0.3 mm into the carrier annulus. The 0.3 mm overlap is an editable provisional construction parameter, not a measured dimension.
- The support/carrier assembly placement is derived from the bullet length; the assembly rejects a support terminal plane that does not coincide with the bullet end/carrier-ring plane.
- The contact station (2.8 mm), bullet length, radii, support thickness and carrier overlap remain provisional. The three-support topology is image-observed; no image-derived millimetre dimensions are claimed.

Voice-coil construction:
- Reversed the spherical-cap clipping/origin so the cap occupies local Z=-4.5..0 mm and its convex face projects toward the horn (-Z).
- The dome skirt remains at local Z=0, where it meets the former; the former continues rearward in +Z.
- Dome radii and cap height remain preliminary construction parameters.

## Functional reference and policy

Loaded Skillselion skill `skill:github/awesome-copilot#freecad-scripts` and reviewed its `SKILL.md`. No bundled reference document was needed for this bounded Part geometry/profile change. The repository provisional-parameter policy was consulted. All new or adjusted numeric geometry values remain explicitly preliminary and editable.

## Validation boundary

- Source files were re-fetched and reviewed at the current PR head after writes.
- The source-level front-acoustic-stack test was updated for the ring-plane placement contract.
- No Python test suite was executed in this environment.
- No FreeCAD 1.1.3 build, recompute, BRep validity, support/carrier contact, dome orientation in GUI, save/reopen or repeat-run test was executed here.
- No GitHub Actions run was returned for the then-current head. Do not claim CI success.
- The user must inspect the updated local assembly in FreeCAD: confirm the bullet is cylindrical at its widest section up to the carrier plane, supports engage both bullet and carrier, the dome convex face points toward the horn, and the former extends into the motor.

## Next bounded action

Run the targeted source tests and pinned FreeCAD 1.1.3 headless assembly smoke test on the latest PR head, then inspect the assembly locally. If the support/ring interface or dome/former seating differs from the photographs, revise only the corresponding parameterised interface while preserving the observed topology and provisional status.


## Validation failure and test correction

The first Actions run for this correction (run 161, head `3bb26312700ef99833d5eecb9571a86c17d75340`) completed with one failure in the pure-Python architecture test. The test still asserted the former support contact station (4.0 mm) and former profile radius (3.5 mm), although the corrected model now uses a 2.8 mm support start and a 4.2 mm maximum-radius cylindrical terminal section. The other 23 tests passed; FreeCAD geometry and top-level assembly smoke tests were skipped because the test job stopped at this stale assertion.

Updated `tests/test_assembly_architecture.py` on the PR branch to assert the corrected 2.8 mm support start, 4.2 mm profile radius through the 4.0 mm terminal station, 1.0 mm radial overlap at the support start, support span ending at bullet length, and positive provisional carrier engagement.

The test correction is committed as `bd7caf917b30495287d1e51b06b2cca33b471a95`. A new Actions run for this exact head has not yet appeared at the time of this record. Do not infer validation success from the previous run.


## Follow-up CI result and profile-test correction — 2026-12-13

Pinned Devuan Freia / FreeCAD 1.1.3 Actions run [#49117730832](https://github.com/incus-skills/open-baffle-lab/actions/runs/49117730832), job 151091759189, completed with **23 passed and 1 failed** in the pure-Python suite. The failure was in the architecture test's expected profile radius at the 2.8 mm support-start station. The test expected 4.2 mm, but the actual piecewise-linear profile is defined by `(radius, axial station)` pairs: the 2.8 mm station is still on the taper between `(2.4, 2.2)` and `(4.2, 3.0)`, giving radius 3.75 mm. The maximum 4.2 mm radius is maintained from the 3.0 mm station through the 4.0 mm bullet end.

Corrected the architecture assertions to expect 3.75 mm at the support start and 0.55 mm radial overlap with the provisional 3.2 mm support inner radius. This preserves the source geometry and its stated profile; it does not promote any provisional dimension. The motor geometry and top-level assembly smoke tests were skipped because the pure-Python test step failed. The next action is to rerun this exact corrected head under the pinned FreeCAD environment. No FreeCAD BRep validation is claimed from run #49117730832.


## Pinned FreeCAD 1.1.3 validation — passed — 2026-12-13

The corrected source head `270d9f3e984b24489ab6fafe40c321a45481cdef` passed GitHub Actions run [#49122906502](https://github.com/incus-skills/open-baffle-lab/actions/runs/49122906502), using the pinned Devuan Freia image and FreeCAD `1.1.3+dfsg-3` (revision `20260725`, OCCT 7.9.2). Results:

- Pure-Python motor/voice-coil interface and architecture tests: **24 passed, 2 subtests passed**.
- Headless motor plus carrier-surround BRep smoke test: **PASS**.
- Top-level modular driver assembly smoke test: **PASS**.
- Both smoke tests saved and reopened their FCStd documents and validated persisted geometry.
- Artifact: [freecad-1.1.3-motor-validation](https://github.com/incus-skills/open-baffle-lab/actions/runs/49122906502/artifacts/16679817237), containing the two FCStd documents and JSON reports.

Motor report findings: front plate is one valid solid with a 16.2 mm through-bore; bore is open at both axial faces. Pole-piece/front-plate common volume is 0.0 mm³, pole-piece top and plate inner-face datum are both Z=3.0 mm, and the derived 1.45 mm radial clearance gives `13.3 + 2 × 1.45 = 16.2 mm`. Carrier surround is one valid solid, volume 59.6902604182 mm³, with zero common volume against the motor front plate at the shared recess datum. Motor/surround C/D angles and tangent datums match. These are checks of the current construction parameters, not physical measurements or tolerance acceptance.

Top-level report findings: 21 assembly member objects persisted across save/reopen; 19 have non-zero solid counts. PCB/case placement matches and the PCB has no BRep intersection with the case wall; the voice-coil former clears the pole-piece envelope; the winding envelope is contained in the motor-owned gap void. The report explicitly limits scope to builder composition, valid BReps, assembly grouping, these paired interfaces and FCStd persistence—not physical fit, collision freedom, acoustic, thermal, magnetic or electrical validation.

**Topology observations to carry forward rather than silently normalise:** the report records two solids in `TractrixHorn` and two solids in `PhasePlugBullet`, while the corresponding BReps pass `isValid()`. `PhasePlugSupports` is deliberately a three-solid compound. The current smoke test checks non-null/valid shapes but does not assert expected solid counts for the horn or bullet. Their multi-solid topology therefore remains an explicit review item: establish whether it is an intended result of the construction or a builder/profile issue before fusing, splitting or otherwise changing material topology. No geometry has been altered in response to the counts.

The top-level assembly report also lists unresolved interfaces: rear magnet/backplate/magnetic circuit; terminal blocks, contacts, solder joints and lead routing; physical motor-fixing fastener identity and host holes; flange counterbore seat versus flange thickness; and physical seating/clearance of the front acoustic clamp stack. These remain open; CI success does not resolve them.

The passing CI validates source head `270d9f3e984b24489ab6fafe40c321a45481cdef`. The subsequent continuation-only commit records these results; no source geometry was changed by that documentation update. User-side FreeCAD GUI inspection remains necessary for visual assembly interpretation and any presentation issues.


## User clarification — cover-concealed motor-front fixing locations — 2026-12-13

The user clarified that the three central drawing features are the screw locations hidden by the aluminium cover and correspond to the three mounting screws on the motor front shown in Library image `fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg`. This resolves the former `registration_feature_*` functional-identity ambiguity. The motor builder metadata and parameter provenance now identify those three central references as the cover-concealed motor-front fixing locations. They remain reference markers, not physical holes or counterbores.

Keep these distinct from the separate outer three-point driver-to-horn fixing pattern (the legacy 24.7 mm radius / 281-degree phase image-registration scaffold). Do not merge the two patterns. The exposed image also establishes two visually distinct counterbored fastening groups: the three motor-front fixing screws and the four outer flange mounting screws. Host components own their respective holes/seats. The outer four-hole flange pattern remains flange-owned. Fastener identity, counterbore diameters/depths, screw-head dimensions and engagement remain unresolved; no dimensions are inferred from the photograph. The next geometry increment must establish the correct host face and common coordinate registration before cutting holes, then use explicit provisional fastener-seat parameters until physical screw measurements are available.

Source change is limited to motor parameter provenance and labels plus architecture assertions. No hole/counterbore geometry was added in this increment. The PCB rotation and phase-plug/dome clearance correction remain separate assembly-placement tasks and are not claimed complete by this clarification.
