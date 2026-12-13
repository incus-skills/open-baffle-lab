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
