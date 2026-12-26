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

The first CI execution of the new mocked composition tests exposed an unnecessary local `import FreeCAD` in the orchestrator. The orchestrator does not directly use the FreeCAD API; removing that import restored isolation of the composition contract. The other 16 pure-Python tests passed in that run.

Added `tests/headless_driver_assembly_smoke.py` and extended the pinned FreeCAD 1.1.3 workflow to execute the real top-level assembly, inventory builder-owned objects, check valid BReps and top-level grouping, verify PCB/front-case placement inheritance, and save/reopen the FCStd document. This is a software composition/persistence test only, not physical-fit or collision validation.

The first headless top-level assembly execution reached the flange builder and exposed a FreeCAD 1.1.3 API mismatch: assigning `ThreadSize = "M4"` to an unthreaded PartDesign Hole failed because M4 was not present in that installation's thread-size enumeration. The flange's mounting holes are unthreaded; the thread catalogue was the wrong mechanism for defining their counterbore. The builder now leaves thread properties untouched and assigns explicit `CounterboreDiameter` and `CounterboreDepth` construction parameters, labelled provisional placeholders. The 7.0 mm diameter is the nominal M4 head diameter without a clearance allowance; the 4.0 mm depth is the nominal head height, not a verified seating depth. The 3.0 mm provisional flange thickness still conflicts with that recess depth and remains explicitly unresolved.

The run that exposed the thread-catalogue issue passed all 18 pure-Python tests and the existing motor/surround FreeCAD smoke test; only the new top-level assembly smoke step failed at the flange Hole feature. The next run then exposed that FreeCAD 1.1.3 does not expose `CounterboreDiameter` / `CounterboreDepth` on `PartDesign::Hole`. That run again passed the 18 pure-Python tests and motor/surround smoke test, but failed before the assembly could be validated.

Corrective commit `69335581e3a2ad1a3590224cbf0d461c8fb3294c` now keeps the unthreaded PartDesign Hole as a through-hole and constructs the counterbore with a separate native PartDesign Pocket. The Pocket uses the explicit 7.0 mm diameter and 4.0 mm depth placeholders, starting from the bevel-side sketch plane. This is an API-compatible feature separation, not a resolution of the physical seating conflict: 4.0 mm remains greater than the 3.0 mm provisional flange thickness, and no fastener clearance or real hardware fit is claimed.

The CI run for commit `69335581e3a2ad1a3590224cbf0d461c8fb3294c` completed with the 18 pure-Python tests and existing motor/surround smoke test passing. The top-level assembly reached composition/recompute but the smoke-test object inventory failed with `Top-level assembly returned no CAD objects`. This was a test-harness assumption: the returned component handles do not all use the limited `body`, `object` or `objects` keys expected by the collector. It did not establish that the assembly itself contains no geometry.

Commit `b443a2bd5efa109fee54ffbc06b98295c8e39a25` changes the smoke test to discover FreeCAD shape objects recursively through the heterogeneous component-handle structure, while excluding sketch objects. This is intended to make the inventory follow the actual builder return graph rather than imposing one handle-key convention. The next CI run must establish whether the resulting inventory and direct assembly membership checks are sound; no top-level validation pass is claimed yet.

## Next bounded action

Inspect the CI result for commit `b443a2bd5efa109fee54ffbc06b98295c8e39a25`. Check that recursive inventory identifies only the intended component-owned shape objects and that assembly membership assertions match the ownership model. Correct any actual import, feature-direction, shape-validity, contract or placement failure without weakening the tests. If the top-level smoke test passes, inspect its JSON report and FCStd artifact, then record the run, FreeCAD version, component inventory and validation boundaries. Do not interpret the smoke test as physical-fit or collision validation; preserve the interface-specific unresolved list.


The CI run for `b443a2bd5efa109fee54ffbc06b98295c8e39a25` (run 108) completed with the 18 pure-Python tests and motor/surround smoke test passing, but the top-level smoke test failed its assembly-membership assertion. The log identified three objects absent from the *direct* top-level group: `CoverRevolution`, `FT17H_DriverAssembly` and `FlangeCounterborePocket`. Inspection of the builder contracts showed why the recursive handle walk was the wrong ownership boundary: it descends into each PartDesign::Body's feature history and into nested composition handles, which can expose the assembly parent itself. Those internal features are owned by their component Body; they are not intended to be direct members of the assembly App::Part.

Commit `4e9b7900b938abc5efa0fabe3259c7513c088393` changes the headless smoke inventory to enumerate shape-bearing objects directly from `FT17H_DriverAssembly.Group`. The test now validates the assembly's direct component roots and lets each PartDesign::Body encapsulate its own feature history. It retains BRep validity/solid checks, PCB-to-case placement equality and save/reopen membership checks. This corrects the ownership model rather than relaxing the assertion. CI for this commit must still establish whether the actual direct members all recompute and persist successfully; no top-level validation pass is claimed yet.


## Successful headless top-level assembly validation — 2026-12-13

GitHub Actions run [49056479636](https://github.com/incus-skills/open-baffle-lab/actions/runs/49056479636), run 111, passed on code commit `4e9b7900b938abc5efa0fabe3259c7513c088393`, using Devuan Freia and FreeCAD `1.1.3+dfsg-3` (reported application version 1.1.3). All workflow steps passed: pure-Python motor/voice-coil interface tests, FT17H motor geometry smoke test, top-level driver assembly smoke test, and validation artifact upload.

The archived `driver-assembly-validation-report.json` reports:
- validation: `passed`;
- six top-level component IDs: `mounting_flange`, `aluminium_cover`, `front_acoustic_stack`, `rear_housing`, `terminal_pcb`, `fastener_references`;
- 21 inventoried direct component objects, 19 with at least one solid;
- PCB/case assembly placement match: true;
- save/reopen: passed, with 21 members and 21 inventoried objects persisted.

The saved `FT17H_modular_driver_assembly.FCStd` is 223,140 bytes in artifact `freecad-1.1.3-motor-validation` (artifact ID `16651931799`). The report records bounds and volume for each inventoried object. In particular, it confirms the horn-incorporating front case, tractrix first-approximation horn, phase plug bullet/carrier/supports, motor front plate/pole/gap references, cardboard carrier surround, voice-coil former/dome/winding envelopes, rear housing, terminal PCB and fastener-location references are present in the composed document.

This is a successful *software composition and persistence* milestone, not evidence of physical fit. The report explicitly excludes physical fit, collision, acoustic, thermal, magnetic and electrical validation. It retains five unresolved interfaces: rear magnet/backplate/magnetic circuit; terminal blocks/contacts/solder/leads; motor fixing fasteners and host holes; flange counterbore seating versus flange thickness; and physical seating/clearance of the front acoustic clamp stack. The provisional 4.0 mm counterbore depth against 3.0 mm flange thickness is not silently reconciled. The horn's tractrix first approximation and other provisional envelope geometry are not elevated to measured or accepted physical dimensions by this run.

Next bounded engineering stage: add explicit paired interface contracts and geometry-level checks for the voice-coil former against the magnetic gap (including axial/radial clearance and shared datum), and the terminal PCB against its case cutout (including placement, envelope and relief). These checks must distinguish construction parameters from evidence and must not claim physical validation until measurements or physical inspection support it.


## Paired interface BRep checks added — 2026-12-13

The successful composition report showed the PCB and case shared a placement, and the voice-coil fit contract reported positive radial clearance and axial overlap. Those scalar/placement checks alone did not establish that the generated paired shapes actually satisfy their current construction interfaces. The headless assembly smoke test now adds three BRep-level checks:

1. PCB shape common with the case shell must have negligible volume; the board is expected to occupy the case-owned opening, not the case wall.
2. Voice-coil former shape common with the motor pole-piece envelope must have negligible volume.
3. The winding-envelope shape common with the motor-owned annular gap-void reference must equal the full winding-envelope volume within a numerical tolerance, confirming containment in the current gap construction.

The report now records these three checks separately. These are construction-geometry checks only. They do not turn the preliminary pole/gap/former/winding values into measured dimensions, nor establish physical running clearance, concentricity under manufacturing tolerances, axial excursion, thermal expansion or magnetic performance. In particular, the motor gap void is a reference envelope, not a material body.

Implementation commits: `a89d264651aa9b267d8b7a1d129c451e9513904a` and `711c93c07c4ddc1750b0e25094ddb3756dc44a77`. CI must run before these checks are treated as validated. If they pass, the next extension should exercise explicit parameter perturbations at the interface boundary (including clearances collapsing to zero/negative and cutout dimensions changing) and retain failure explanations rather than silently accepting invalid construction.


## Winding-envelope BRep mismatch found and corrected — 2026-12-13

CI run 117 (`49056932009`) passed all pure-Python motor/voice-coil interface tests and the motor geometry smoke test, but the top-level BRep check failed: the winding envelope was not contained by the motor-owned annular gap void. The archived run artifact contains only the preceding motor smoke report and FCStd; the assembly smoke test stopped at this assertion, so it did not produce a top-level assembly report or persistence result.

Inspection identified a genuine construction-shape mismatch, not a reason to weaken the test. The voice-coil builder represented `VoiceCoilWindingEnvelope` as a *solid cylinder* extending through the central pole region. The motor's gap void is correctly annular (outer radius from the bore ID, inner radius from pole OD). The fit contract already orders the radial envelopes as pole -> former -> winding -> outer gap, so the winding BRep must be an annulus around the former, not a solid cylinder.

Commit `8431261050ac619169b00051ec8dfbe9f69dd25c` corrects the voice-coil builder: the winding outer cylinder is cut by an inner cylinder at the former OD, creating the annular winding envelope over the same axial interval. The dimensions remain provisional; this change makes the BRep topology agree with the existing interface contract and physical component relationship, without changing any parameter values. The next CI run must establish BRep containment, former/pole clearance, PCB/case interface checks and save/reopen persistence. No successful assembly validation is claimed for run 117.


## Annular winding interface validation passed — 2026-12-13

Both duplicate PR validation runs for source commit `8431261050ac619169b00051ec8dfbe9f69dd25c` completed successfully:
- Run 118: [49057622971](https://github.com/incus-skills/open-baffle-lab/actions/runs/49057622971)
- Run 119: [49057618687](https://github.com/incus-skills/open-baffle-lab/actions/runs/49057618687)

Each run passed the pinned Devuan Freia / FreeCAD 1.1.3 workflow steps: pure-Python motor/voice-coil interface tests, motor geometry smoke test, top-level assembly smoke test and artifact upload. The archived run-118 report and FCStd were downloaded and inspected, not inferred from the green workflow badge.

The JSON report states `validation: passed`, `save_reopen: passed`, six component IDs, 21 direct assembly objects (19 with solids), and all 21 members/objects persisted after reopening. The three BRep interface checks all report true:
- `pcb_case_opening_brep_clearance`;
- `voice_coil_former_pole_brep_clearance`;
- `voice_coil_winding_contained_in_gap_brep`.

The saved document is `FT17H_modular_driver_assembly.FCStd` (223,311 bytes). The report retains the scope limitation: software composition, BRep validity, current construction clearances and persistence only—not physical fit, tolerance stack, excursion, acoustic, thermal, magnetic or electrical validation. The five unresolved interfaces remain unchanged, including flange counterbore seating versus flange thickness. No placeholder is promoted to measured evidence.

Next bounded increment: add pure-Python parameter-boundary/perturbation tests around the motor gap and former/winding relationships. Cover valid positive clearances, zero/negative radial clearance, inconsistent bore ID versus pole OD plus twice the declared radial clearance, winding OD that exceeds the available gap, and axial interval non-overlap. Tests must exercise the authoritative relationship `bore_ID = pole_piece_OD + 2 * radial_gap_clearance` and preserve the current provisional nominal values; they must reject invalid combinations with explicit reasons rather than silently clamping or rewriting inputs.


## Motor-gap parameter-boundary tests added — 2026-12-13

After the successful run-118/119 BRep and persistence validation, the pure-Python interface contract has been strengthened. `VoiceCoilGapFit` now carries the explicit `radial_gap_clearance` and `bore_id` parameters and enforces the authoritative relationship:

`bore_ID = pole_piece_OD + 2 * radial_gap_clearance`

It also requires the gap outer boundary to use that same bore ID, and rejects non-positive magnetic-gap clearance. Existing nominal construction values are unchanged: pole OD 13.3 mm, radial magnetic-gap clearance 1.45 mm, bore ID 16.2 mm; the separate former/winding clearances remain 0.2 mm each in the current provisional fit.

New tests cover:
- authoritative pole-to-bore calculation;
- inconsistent bore ID;
- zero and negative radial magnetic-gap clearance;
- winding OD exceeding the available gap;
- zero axial overlap;
- minimum inner-clearance threshold boundary.

The test uses a margin below the nominal 0.2 mm to avoid making floating-point representation itself the acceptance criterion. Invalid parameter combinations must fail with explicit `ValueError` reasons. These are software contract tests, not physical measurement or manufacturing-tolerance claims.

Implementation commits: `582000b6a6c30d09e37ff8900db7bdde5c5b5c55`, `9057144aa9c165c7967f880150bbaf489e9f5a7c`, `3bef033113bc40a8aac201efb8ddb849d5020c76`. The tests have not yet been executed in CI at the time of this record. Next gate: run the pinned FreeCAD 1.1.3 workflow, inspect the pure-Python boundary test result and confirm the top-level BRep/persistence checks remain green.
