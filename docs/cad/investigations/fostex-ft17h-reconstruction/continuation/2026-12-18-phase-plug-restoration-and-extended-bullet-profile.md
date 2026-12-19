# Phase-plug support restoration and extended bullet profile — 2026-12-18

## Working position

The user confirmed that the three motor-fixing screw azimuths are now correct, but reported that the phase-plug radial arms and their supporting annular ring had disappeared. The user also requested a longer rounded bullet end and a better profile.

This is a correction to the immediately preceding angular-registration/profile work, not evidence that the complete phase-plug geometry was functioning. The radial supports and annular carrier remain part of the observed topology and must remain present in the assembled representation.

## Evidence inspected

- Library image `fostex_ft17h-phase-plug.jpg`: isolated phase-plug photograph. It directly shows a central rounded bullet, three radial arms and a continuous outer annular ring. It is topology and qualitative profile evidence, not a calibrated dimensional drawing.
- Library image `fostex_ft17h_angled-left_1.jpg`: prior CAD screenshot. It shows the current assembly viewing direction and the corrected motor screw azimuth; it is not a source for physical dimensions.
- The preceding angular-registration trace and current branch source/tests were re-read.
- `AGENTS.md`, `skills/agent-handoff-continuation/SKILL.md`, `PROJECT-STATE.md`, `PROGRESS.md`, continuation index and the current PR #64 metadata were inspected. PR #64 remains open and draft; no merge or rebase was performed.
- Preferred Skillselion skill `skill:github/awesome-copilot#freecad-scripts` was loaded. Bundled references `references/geometry-and-shapes.md` and `references/scripting-fundamentals.md` were read. The geometry reference covers interpolated BSpline curves, Sketcher geometry and BRep topology; the repository's FreeCAD 1.1.3 CI remains the version-specific executable check.

## Failure diagnosis

The phase-plug component builder contained this local-name collision:

```python
support_centres = list(support_centres(parameters))
```

Because assignment makes `support_centres` a local name throughout `build()`, Python attempted to read the uninitialised local rather than call the module-level helper. The exception occurred before the radial support compound, carrier ring and unified phase-plug feature were created.

This was reproduced by the exact-head Debian Testing / FreeCAD 1.1.3 CI failure in run [#50398434864](https://github.com/incus-skills/open-baffle-lab/actions/runs/50398434864), on the then-current head `b5b9e01a91e789ddef7136e906ac074225472e53`. The targeted horn/phase-plug smoke step failed with `cannot access local variable 'support_centres' where it is not associated with a value`; the top-level assembly smoke was skipped as a consequence. This failure is independent of the screw rotation.

## Source correction

In `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/components/phase_plug.py`:

- Renamed the local result to `arm_centres`, preserving the module-level `support_centres(parameters)` function call and the returned reference centres.
- Restored the build path that constructs the three support solids and annular carrier, then exposes their connected `PhasePlugUnified` assembly feature. Existing explicit support/bullet and support/carrier positive-volume overlap checks remain in place.
- Replaced the straight-segment meridian with one interpolated B-spline for the rounded nose and convex-to-near-conical flank. The rear constant-radius barrel and axial closure remain explicit straight edges in the sketch.
- Extended the provisional rounded-nose transition from 2.0 mm to 3.0 mm while retaining the provisional 4.0 mm barrel. Total provisional bullet length is now 7.0 mm; the support contact datum moves from 5.0 mm to 6.0 mm so it remains one millimetre before the rear plane.
- Added more profile stations to describe the rounded nose and smooth flank. These are qualitative, editable construction values selected from the isolated photograph; they are not measured dimensions or a calibrated extraction.

The 90-degree / +Y support datum remains user-confirmed angular registration. Motor screw phase continues to derive from the phase-plug support phase. No screw-pattern radius or independent motor phase was changed.

## Regression coverage updated

- `tests/test_assembly_architecture.py`: updated the provisional 3.0 mm nose, 7.0 mm total length and 6.0 mm support-contact expectations, retaining the constant-radius barrel and support-to-rear-plane relationship checks.
- `tests/headless_horn_phase_plug_smoke.py`: updated the expected bullet length and transition, and records the interpolated B-spline profile. Existing FreeCAD checks require a valid one-solid bullet, three support solids, one ring solid, positive overlap at both support interfaces, and one valid connected unified phase-plug solid surviving save/reopen.
- `tests/test_phase_plug_angular_registration.py` remains the pure-Python guard for the shared +Y / 12-o'clock angular datum and profile station ordering.

## Current source head and validation boundary

The source/test commits are:

- `cb94dd62a65c8da3de362ae93a2a5a0a257ac9b3` — builder name-collision fix and extended smooth profile.
- `4921774de4c5caf904c84b725d8273097ede3ac9` — architecture regression expectations.
- `833d4b980f753cfc1e98fa3a5fc797bd6f4a5361` — targeted FreeCAD smoke assertions and report.
- `b296ae05cb93069a56bec96d5f2a372c7e00aaff` — final smoke fallback/message correction.

Current branch head at trace authoring: `b296ae05cb93069a56bec96d5f2a372c7e00aaff`.

No CI run for this corrected head has yet been observed. The previous run #50398434864 is a failure on the pre-correction head and must not be represented as validation of these changes. Local interactive FreeCAD appearance is also unverified.

## Next bounded action

Run and inspect exact-head Debian Testing / FreeCAD 1.1.3 validation for the current branch head. If the B-spline sketch or unified Boolean fails, inspect the actual FreeCAD BRep and report/artifact before changing profile stations or weakening topology assertions. Stop short of claiming visual fidelity or dimensional accuracy: the user must inspect the rebuilt phase plug in their local FreeCAD view. Preserve the broader horn/flange and `overhang.jpg` work as separate unresolved items.


## Validation update — 2026-12-18

After the source/test commits, exact code/test head `b296ae05cb93069a56bec96d5f2a372c7e00aaff` triggered Debian Testing / FreeCAD 1.1.3 workflow run [#50400615809](https://github.com/incus-skills/open-baffle-lab/actions/runs/50400615809). At the latest poll, the job was still initializing its container; no test step had executed and no conclusion was available. Subsequent commits `43e449a89df9598cc6e3243cc8134b4d86b5a301` and `6cd402d9450342a6a6ad1506e0337d2becc093cd` add this continuation trace and index entry only. PR #64 remains open/draft/unmerged; current PR head is `6cd402d9450342a6a6ad1506e0337d2becc093cd`.


## User clarification and pointed-meridian correction — 2026-12-18

The user clarified the PNG profile interpretation: the phase-plug's visible upper edge is revolved about the centre axis to form a taper ending at a point. The oblique presentation should preserve the same apparent axial length as the PNG; this is not a request to shorten the plug. This clarification supersedes the preceding B-spline interpretation of a rounded nose and convex flank.

The component builder now uses a three-station meridian:
- pointed centreline apex at axial station 0;
- straight conical taper to the provisional maximum radius at station 3.0 mm;
- constant-radius rear barrel to station 7.0 mm.

The 3.0 mm taper length, 4.0 mm barrel length, 4.2 mm radius and 7.0 mm total length remain preliminary construction values. The PNG determines the qualitative pointed/revolved profile and relative visual length only; no raster-derived millimetre dimension is claimed. The three radial arms, annular carrier, support contact station, 90-degree (+Y / 12-o'clock) angular datum and corresponding motor screw orientation are unchanged.

Source/test changes:
- `components/phase_plug.py`: replaced the interpolated B-spline meridian with an explicit straight line from the axis apex to the full-radius station, followed by the unchanged cylindrical barrel closure. Parameter provenance now records the pointed taper interpretation.
- `tests/test_phase_plug_angular_registration.py`: replaced the rounded-nose assertions with checks for the three-station pointed taper, linear mid-station radius and full-radius barrel.
- `tests/test_front_acoustic_stack.py`: corrected stale stack expectations left behind by the earlier 7 mm / 6 mm extension (bullet origin -1.5 mm, support origin +5.5 mm, and explicit placement fixture separation of 7 mm).
- `tests/headless_horn_phase_plug_smoke.py`: records the pointed conical meridian and its provisional evidence boundary.

Before this correction, exact PR head `57069086f7c74078f6469891049cd3c9b4070eef` failed run [#50400729896](https://github.com/incus-skills/open-baffle-lab/actions/runs/50400729896) in the pure-Python stage. The three failures were stale front-acoustic-stack test expectations for the 7 mm bullet / 6 mm support contact and explicit placement relation; the FreeCAD geometry stages were skipped. Those expectations have been updated. This failure did not validate or invalidate the B-spline geometry.

The source/test commits for this pointed-profile correction are `e78334d5c0a85791acab4fd827186be4da98aeaa`, `a6419699b9065c280beafbaae1a90c7cf1c42d7e`, `f7b54a707e9b385ff3704ad9769c74045f3e3a49` and `dc9847bb72335b96fef45247ad0e490ccac1f4e9`. Exact-head CI for the corrected source/test head is pending; no passing result or local GUI visual inspection is claimed.
