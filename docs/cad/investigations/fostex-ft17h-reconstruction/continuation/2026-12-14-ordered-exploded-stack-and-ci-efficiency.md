# 2026-12-14 — Ordered exploded stack and FreeCAD CI efficiency

## Working position

This increment addresses the user's observation that the cardboard carrier appears below the motor front plate in the motor/phase-plug exploded view, and their request to reduce the repeated cost of rebuilding/testing FreeCAD geometry.

The user-specified order is from the horn-facing side toward the motor:

1. Dome.
2. Cardboard carrier.
3. Coil former.
4. Motor front plate.

This is an ordering requirement for the exploded presentation. It does not authorise changing the assembled component placements or builder geometry.

## Ingress and evidence inspected

Re-read current branch `AGENTS.md`, `skills/agent-handoff-continuation/SKILL.md`, `PROJECT-STATE.md`, `PROGRESS.md`, the continuation index, the exploded-view audit, current assembly architecture and component inventory, component registry, assembly orchestrator, exploded-view adapter, motor, carrier-surround, voice-coil and front-acoustic-stack builders, pure-Python architecture tests, full assembly smoke test, motor smoke test and FreeCAD CI workflow.

Inspected both named Library images:
- `fostex_ft17h-ldsound.ru-1.jpg` (759 × 720): assembled front view with the central bullet/support structure and surrounding horn/mounting plate.
- `fostex_ft17h-phase-plug.jpg` (192 × 202): isolated phase-plug component showing a bullet-shaped central member, cylindrical rear section, annular support/carrier and three radial supports.

The images support topology and component correspondence, not calibrated axial distances. The user's explicit axial order governs the exploded-view presentation.

The component source confirms:
- `voice_coil.py` creates distinct `dome`, `former` and `winding_envelope` outputs. The dome convex face points hornward (-Z); the former extends motorward (+Z).
- `carrier_surround.py` owns the annular cardboard carrier-surround representation.
- `motor.py` exposes a distinct `front_plate` object.
- `front_acoustic_stack.py` places the motor, cardboard surround, former and dome on the common motor placement datum. The phase-plug carrier is a separate forward acoustic support ring, not the cardboard carrier surround.

## Source changes

- Added stable nested registry identities `voice_coil_dome` and `voice_coil_former`; existing `carrier_surround` and `motor_front` identities remain.
- Updated the assembly presentation map so `voice_coil_dome` maps only the dome, `voice_coil_former` maps the former plus its non-physical winding-clearance envelope, and `motor_front` maps only the motor builder's front plate rather than all motor objects.
- Reordered the detail view to display the user-specified sequence. Current axial presentation offsets are -18 mm (dome), -9 mm (cardboard carrier), +9 mm (former) and +18 mm (motor front plate), relative to their assembled placements. These are illustrative display translations, not measured separation or extraction distances. Phase-plug bullet, supports and its own carrier remain separate horn-facing items.
- Extended pure-Python architecture tests to require all four stable identities and strictly increasing motorward Z presentation offsets.
- Extended the FreeCAD assembly smoke test to verify that the four displayed objects are distinct and their actual transformed placement origins follow dome → cardboard carrier → former → motor front plate. Existing inventory, BRep-volume, restore and save/reopen assertions remain.
- Added `tests/headless_freecad_suite.py` to execute the motor and full assembly document smoke scripts sequentially in one FreeCAD process. The motor smoke now closes its original document before the assembly smoke starts.
- Updated `.github/workflows/freecad-ci.yml`: pure-Python tests remain a separate fast stage; both document-level smoke suites share one FreeCADCmd process in the existing Devuan Freia container. Push validation is restricted to `main` and the stacked base branch, while feature-branch validation is via pull_request; a concurrency group cancels superseded runs. Assertions and the pinned FreeCAD version are unchanged.

## Exact commits

- Registry identities: `46357055ed87fd5cd958a5dda89d437d45e1e772`
- Assembly presentation mapping: `61404448e121972ddff4c976870e5384a460a011`
- Detail exploded-view offsets/order: `cc140d21bd4a7e3df6b4d3a8d35c50dff282977b`
- Pure-Python stack-order tests: `6f65e54d60bb425bc93b10be16a1f55017d75743`
- FreeCAD smoke-test placement/order checks: `348d8fe9eedce57ed73603cc302b583d50f6ee01`
- Motor smoke document close: `1e15c27851385961eda58998af1b728d414eb79c`
- Combined FreeCAD test runner: `e7d918a01f644b4db262db8e7ef94c02b35df6ae`
- Workflow consolidation and trigger/concurrency change: `7dedeaaa11ffd294bd6360cddc8fcb927299c246`

## CI status and pre-existing blocker

At the latest exact-head check:
- Branch head: `7dedeaaa11ffd294bd6360cddc8fcb927299c246`.
- PR #64 remains open, draft and unmerged, targeting `investigation/ft17h-front-case-profile-scaffold`.
- Exact-head PR workflow run [#49293861792](https://github.com/incus-skills/open-baffle-lab/actions/runs/49293861792) was in progress on Devuan Freia / FreeCAD `1.1.3+dfsg-3`; no result is claimed yet.
- The previous exact-source run [#49285734321](https://github.com/incus-skills/open-baffle-lab/actions/runs/49285734321) failed in the top-level smoke test before reaching exploded-view assertions. Its log reports PCB terminal-facing relief probe common volume of 4.368 mm³ at bounds `(-14.6,-30,19)` to `(14.6,-22,20)`. This is a known unresolved blocker from the preceding PCB orientation increment; this task did not change that geometry or weaken its test.
- Earlier paired push/PR runs were produced for feature branch commits. The workflow trigger change is intended to avoid future duplicate push-plus-PR runs; older in-flight runs may still complete.

## Tool/runtime limitation

The current session's Skillselion skill listing did not expose the mandated `skill:github/awesome-copilot#freecad-scripts` entry or a Skillselion read action. The repository's `docs/cad/FREECAD-SKILL-REFERENCE.md` identifies the exact catalog ID, but I cannot claim the skill was loaded in this session. No new FreeCAD API method was introduced; the existing adapter is used. Exact compatibility remains gated by the pinned CI run. No local FreeCAD/Neko RPC connection was available, so no interactive GUI observation is claimed.

## Remaining uncertainties

- Axial offsets are visual placeholders; the sequence is user-confirmed but distances are not.
- The cardboard carrier remains a preliminary annular representation, not a measured paper profile.
- The winding-clearance envelope is a non-physical representation and follows the former in the exploded detail.
- The known PCB terminal-facing relief BRep test remains failing and must be resolved from the actual shape/orientation, not by weakening the probe.
- The exact-head combined FreeCAD process run remains pending at this trace's creation.

## Bounded next action

Inspect exact-head run #49293861792 and its artifact/logs. Confirm the pure-Python order tests and whether the combined FreeCAD runner reaches the new four-object order assertion. Resolve the independent PCB relief/orientation failure before claiming the overall assembly workflow passes. Then ask the user to execute `build_ft17h_motor_phase_plug_detail.FCMacro` locally and inspect the visual ordering; do not alter the component builders or treat display offsets as physical dimensions.
