# FT17H top-level driver assembly composition — 2026-12-12

## Working position

- Repository: `incus-skills/open-baffle-lab`
- Branch: `investigation/ft17h-modular-assembly`
- Pull request: [#64 — Establish modular FT17H assembly and exploded-view architecture](https://github.com/incus-skills/open-baffle-lab/pull/64)
- Base: `investigation/ft17h-front-case-profile-scaffold`
- Status at start: PR open and draft; provisional-parameter policy already present.
- FreeCAD operation reference loaded: Skillselion `skill:github/awesome-copilot#freecad-scripts`, including its geometry-and-shapes reference. Project-specific contracts and source builders remain authoritative.

## Purpose of this increment

Close the next architecture gap by providing one top-level assembly composition entry point. This is not a new geometry reconstruction. Existing component builders remain the sole owners of their shapes; the new module composes their returned handles, assembly placements and interface records.

## Changes

- Added `python/ft17h/assembly/driver.py`.
  - Creates/reuses one `FT17H_DriverAssembly` App::Part parent.
  - Calls the existing mounting-flange and aluminium-cover builders.
  - Calls the front-acoustic-stack helper once, which composes the front case/horn, phase plug, motor, carrier surround and voice-coil envelopes.
  - Adds the rear-housing builder at its returned reference placement.
  - Builds the terminal carrier PCB from the same front-case parameter set and placement as the already-created case.
  - Adds the reference-only motor-fixing locations at the motor assembly placement.
  - Passes explicit component parameter sets through to the corresponding builders; does not duplicate component geometry.
  - Returns component handles, interface names, placements, unresolved interface declarations and an evidence-boundary statement.
- Added `build_ft17h_driver_assembly.FCMacro` as the standalone FreeCAD entry point.
- Exported `driver` from `ft17h.assembly`.
- Added `tests/test_driver_assembly.py` with mocked-builder checks for single-case reuse, parameter propagation, placement inheritance/override and explicit unresolved interfaces.

## Important composition decision

The existing `front_case_terminal.build` helper independently invokes the front-case builder. Calling it after the front acoustic stack would create a second front-case instance in the same document. The top-level driver therefore calls the terminal-PCB component builder directly, passing the existing case's parameters and placement. This preserves the case-owned opening as the authoritative interface and avoids duplicate geometry.

## Explicitly unresolved

The composition does not claim a complete physical or electrical FT17H reconstruction. Outstanding interfaces include:

- rear magnet, back plate, pole-piece lower termination and complete magnetic circuit;
- terminal blocks, pads, contacts, solder joints and voice-coil lead routing;
- identified motor-fixing hardware and coordinated host-side holes/seats;
- flange counterbore seating versus the current provisional flange thickness;
- verified physical seating/contact and collision validation across the front acoustic clamp stack.

The carrier PCB remains a preliminary plate. The fastener builder remains reference-only. Existing provisional dimensions remain construction inputs under the repository-wide provisional-parameter policy; composition does not promote them to measured or precise values.

## Validation boundary

Source-level composition tests have been added, and the pinned FreeCAD CI workflow has been updated to execute `test_driver_assembly.py` as part of its pure-Python test stage. At the time this trace was revised, GitHub Actions runs for the current head were still in progress. No FreeCAD 1.1.3 execution, complete assembly shape validation, collision analysis, save/reopen check or repeat-run validation is claimed for this top-level composition increment. Record actual run IDs, conclusions and any artifact inspection here after CI completes.

## Next bounded action

Inspect the CI result for the current PR head. Correct any actual import, contract or placement failure without weakening the tests. If source-level tests pass, add a headless FreeCAD 1.1.3 smoke test for the top-level assembly that inventories the expected component identities, validates non-null/valid shapes and placements, and saves/reopens the composed document. Do not interpret that smoke test as physical-fit validation; preserve the interface-specific unresolved list.
