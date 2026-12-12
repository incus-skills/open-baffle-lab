# Headless FreeCAD CI baseline — 2026-12-12

## Decision

The initial primary CI target matches the user's current local Devuan Freia package: FreeCAD `1.1.3+dfsg-3` on amd64. Do not jump directly to upstream CalVer as the first CI target. The version transition itself is a planned workflow-migration exercise.

## Repository changes

- Added `docs/cad/FREECAD-COMPATIBILITY.md` to define local/CI/upstream identities, validation layers, required build records and a controlled version migration procedure.
- Added `.github/workflows/freecad-ci.yml`, using the official `devuan/devuan:freia` container image and an exact apt package-version assertion for `freecad=1.1.3+dfsg-3`.
- Added `docs/cad/drivers/fostex-ft17h/freecad/tests/headless_motor_smoke.py`. It imports and executes the existing motor component builder in FreeCAD's bundled Python, recomputes a real document, checks each returned object's shape for null/invalid geometry, verifies the two C/D tangent datum coordinates lie on A's outer circumference, and writes a JSON report.
- CI uploads the build report and environment evidence even when the geometry step fails.

## Scope and limits

This is the first execution smoke test, not full CAD validation. It does not yet test the complete assembly, carrier-surround Boolean continuity, physical seating, save/reopen persistence, repeat-run behaviour or integrated-vs-modular regression. A valid shape does not establish physical correctness.

The first successful run exposed the tested Devuan Freia image digest, which is now pinned in the workflow. The FreeCAD apt package version is independently asserted; if the exact package disappears from Freia repositories, CI must fail rather than silently install another version.

## Migration sequence

1. Establish and pass the 1.1.3+dfsg-3 headless baseline.
2. Preserve its report and environment identity.
3. Exercise migration to upstream FreeCAD 26.3 as a separate candidate job/branch; compare API, kernel and geometry results before changing the primary target.
4. Apply the same documented procedure for FreeCAD 27.x.

## Validation status

The initial workflow run completed successfully (see the execution record below). Follow-up modifications to the smoke test are awaiting their own CI execution. Interactive FreeCAD inspection remains necessary.


## First CI execution result

Run [49003265861](https://github.com/incus-skills/open-baffle-lab/actions/runs/49003265861) passed. The runtime reported FreeCAD 1.1.3 revision 20260725, package `1.1.3+dfsg-3`, Python 3.14.10 and OCCT 7.9.2+dfsg-5. The actual motor builder ran under `freecadcmd`, recomputed and passed null/valid-shape assertions; the C/D projected datum coordinates lie on A's outer circumference. JSON report artifact ID: `16629520942`.

The report shows `MotorFrontPlate` as a valid shape containing two solids. This is now a specific topology review item: determine whether the disconnected solids are intended or indicate a Boolean/profile issue. The C/D datum compound contains two vertices and zero solids, as expected. No physical accuracy or complete assembly fit is implied by this smoke test.

The CI workflow now pins the exact tested Devuan Freia container digest. The observed FreeCAD package version matches the local package identity, but the container's Python/OCCT versions must also be considered when comparing with the local host.


## Continuation update — motor/surround validation and multi-driver architecture

### Confirmed baseline

The initial headless FreeCAD 1.1.3+dfsg-3 run passed. The tested Devuan Freia image digest is pinned in `.github/workflows/freecad-ci.yml`. The earlier run establishes a motor-builder execution baseline only; it does not establish full mechanical correctness.

### Current geometry question: two-solid front plate

The current motor builder constructs the front plate by subtracting an annular gap volume from a solid cylinder. Subtracting an annulus can leave an inner central island as a second solid, while a separate pole-piece envelope is also constructed. The report's two-solid result therefore has a plausible topological explanation, but its intended material ownership is unresolved: determine whether the central island belongs to the front plate, is an accidental duplicate of the pole piece, or represents an intentionally separate region. Do not simply change the solid count or fuse/cut geometry until this is reconciled with the source photograph, model boundary and motor construction evidence.

### New headless test increment

The smoke test has been extended to:
- build the carrier surround using the exact resolved motor parameter set;
- assert valid, positive-volume, single-solid surround geometry;
- assert C/D angular and tangent-datum equality across motor and surround builders;
- save and reopen the generated FCStd document and check key shapes persist.

This extension has been committed but its CI result is not yet confirmed. It remains a construction-level check; it does not establish physical fit, correct cardboard thickness, or actual wire routing. The front-plate two-solid topology is reported as unresolved rather than asserted as correct.

### Multi-driver configuration perturbation

The FT17H is one of three drivers in the initial loudspeaker projection: Alpha-15A bass, Beta-12LTA midrange and FT17H high frequency. More CAD model material is available for the Alpha and Beta than for the FT17H. This raises a project-wide architecture question: avoid allowing the FT17H's component tree to become the universal CAD schema.

A separate investigation note has been added at `docs/cad/architecture/multi-driver-configuration-cad-investigation.md`. It distinguishes driver-specific definitions, genuinely reusable mechanical/interface contracts, and configuration-level assemblies. It proposes that driver instances and their placements be configuration data, while preserving each driver's model fidelity, evidence and provenance. This is an investigation scaffold, not an adopted directory schema or instruction to reorganise the FT17H tree now.

### Resume point

1. Run the expanded motor/carrier-surround/save-reopen smoke test in the pinned 1.1.3 CI environment and fix execution errors without changing geometry assumptions silently.
2. Inspect the FCStd and STEP geometry interactively when a FreeCAD instance is available; classify the motor front-plate central island against the intended material topology.
3. Add explicit geometric checks for the recess and two C/D relief cuts, including the relationship between motor and carrier surround; distinguish shape-validity tests from fit/clearance tests.
4. Inventory the Alpha-15A and Beta-12LTA CAD source files, provenance, formats, units and redistribution constraints before deciding whether to generalise or migrate directory structure.
5. Keep this branch's detailed continuation separate from shared `PROGRESS.md` until integration, consistent with `AGENTS.md`.


### Test implementation correction

Before closing the generated FreeCAD document for the save/reopen check, the test now captures the carrier-surround volume/solid count and motor front-plate solid count. The report therefore does not rely on Python wrappers to document objects after their source document has been closed. This is a test-harness correction only; it does not change component geometry or parameters.

The expanded test commit is `1b31c97233525811f54c31b02e0e303af20fd925`. Its push-triggered CI run [49010275856](https://github.com/incus-skills/open-baffle-lab/actions/runs/49010275856) was still in progress at the time of this continuation update. The preceding run [49010230423](https://github.com/incus-skills/open-baffle-lab/actions/runs/49010230423) was also in progress and predates this harness correction.


## Confirmed expanded headless validation — 2026-12-12

The corrected motor + carrier-surround + save/reopen test passed in GitHub Actions run [49010314726](https://github.com/incus-skills/open-baffle-lab/actions/runs/49010314726), commit `ded71e628f459e7e49095b745a8fcbaf53a34848`. Job `150747618294` completed successfully. Artifact [16632236633](https://github.com/incus-skills/open-baffle-lab/actions/runs/49010314726/artifacts/16632236633) contains the JSON report, OpenCASCADE library listing, saved `.FCStd` and its backup. The report was downloaded and inspected.

Observed:
- Carrier surround: one valid solid; volume 59.6902604182 mm³.
- Motor/surround C/D angle parity: true.
- Motor/surround tangent datum parity: true.
- C/D farthest tangent points on A: (1.54555286255, -7.95118018593) mm and (-1.54555286255, 7.95118018593) mm.
- Save/reopen persistence: passed for the named motor and carrier-surround objects.
- Motor front plate: two valid solids; intended material ownership remains unresolved.

This confirms builder execution, current shape validity, metadata/datum parity and document persistence. It does not yet prove that C/D cuts are dimensionally correct, that the physical cardboard component fits, or that the complete assembly is valid.

## Next geometry test refinement

A further test increment has now been committed to calculate the analytic expected carrier-ring volume (annulus minus two semicircular C/D cuts), assert the resulting FreeCAD volume, and test volumetric seating overlap between the carrier ring and motor front plate at their common local recess datum. It also records the intersection volume between each front-plate solid and the separately modelled pole-piece envelope, to help classify the two-solid front-plate result without prematurely changing geometry. This new increment is awaiting CI.

The pole-piece intersection is diagnostic, not an assertion that overlap is necessarily wrong: the front plate's annular gap subtraction leaves a central island, while the pole piece is represented separately. The model's intended material ownership must be resolved before fusing, cutting or suppressing either representation.

## Multi-driver source inventory and architecture

The current repository tree contains Alpha-15A source/electromechanical records and a headless LEM diagnostic, Beta-12LTA source records, and the FT17H parametric component reconstruction. No native Alpha-15A or Beta-12LTA CAD file (FCStd, STEP/STP, IGES/IGS or STL) was found in the repository tree inspected on this date. This does not establish that no such CAD assets are available elsewhere; external/local/Library assets referred to by the user still require exact filename, format, source/revision, units and redistribution status to be inventoried.

The multi-driver architecture note is now present on this PR branch at `docs/cad/architecture/multi-driver-configuration-cad-investigation.md`. It distinguishes driver definitions, genuinely shared mechanical interfaces and configuration-level assembly. It explicitly avoids adopting the FT17H folder structure as a universal schema or migrating files before a second-driver pilot. The first configuration remains Alpha-15A bass, Beta-12LTA midrange and FT17H high frequency, without hard-coding a permanent three-driver limit.

## Resume point

1. Run the new analytic C/D volume and seating-overlap assertions under the pinned FreeCAD 1.1.3 environment; inspect pole-piece overlap metrics.
2. Review the generated FCStd interactively when a local FreeCAD instance is available, especially front-plate central island and pole-piece ownership.
3. Inventory the actual Alpha-15A and Beta-12LTA CAD assets available outside the repository, preserving originals and recording provenance/format/units/licence before import.
4. Select the better-documented second driver as a pilot for a driver definition + assembly instance workflow; do not generalise or migrate the FT17H structure before this test.
5. Keep detailed branch findings in these investigation artefacts until integration; do not append shared `PROGRESS.md` prematurely.


## Pole-piece representation decision — 2026-12-12

The pole piece is now explicitly treated as a **separate CAD component that is physically integral to the magnetic motor assembly**. These are different classifications: separate geometry/parameter/interface ownership in the CAD model does not imply an independently replaceable service part or an acoustically/mechanically separate driver unit.

The motor builder's pole-piece object now carries:
- physical assembly role: integral member of the magnetic motor assembly;
- replaceability: not modelled as an independently replaceable/service part;
- a label that identifies its separate CAD representation without implying independent physical replaceability.

The front-plate metadata records the unresolved representation boundary. The annular magnetic-gap subtraction leaves a central island within the current front-plate shape, while the pole piece is separately represented. This is not to be "fixed" by blindly fusing or deleting one solid. The model must distinguish the front plate's material boundary from the pole-piece member and avoid double-counting coincident material in assembly mass/volume reporting.

### CI status and reporting correction

The expanded analytic C/D volume and motor-front-plate seating test passed in PR workflow run [49013910988](https://github.com/incus-skills/open-baffle-lab/actions/runs/49013910988), job `150759418402`, using the pinned FreeCAD 1.1.3+dfsg-3 environment.

Review of the test source found that the calculated expected volume, common volume and pole-piece intersections were not included in the emitted JSON report. The test now writes these values, together with the pole-piece physical-role classification, into the report. This is a reporting correction; the existing assertions remain unchanged. The latest metadata/report changes require a fresh CI execution.

### Resume point

1. Run CI for the metadata and report changes.
2. Inspect the new JSON values for analytic-vs-kernel surround volume, motor-plate common volume, and pole-piece intersection with each front-plate solid.
3. Reconcile the central island and pole-piece ownership against the available drawing/photo and intended motor construction. Preserve separate CAD identity while ensuring assembly-level physical material is not double-counted.
4. Keep the pole piece grouped under the motor magnetic assembly in the eventual assembly tree; do not present it as a replaceable driver-level part.


## Motor magnetic-gap boundary correction — 2026-12-12

Following review of the observed front-view topology and the clarified physical construction, the motor builder's former annular subtraction was identified as the source of the two-solid front-plate result. It cut only the annular region from a solid plate and therefore left a central island. That island was not evidence of a separate front-plate feature; it was an artefact of the Boolean construction relative to the intended pole-piece ownership.

The builder has now been corrected:

- The front plate receives a **full cylindrical through-bore** at the outer magnetic-gap diameter. The central island is no longer retained as front-plate material.
- The pole piece remains a separate CAD solid and an integral member of the magnetic motor assembly.
- A single authoritative parameter, `magnetic_gap_radial_clearance`, now drives the bore ID: `gap_outer_id = pole_piece_od + 2 * magnetic_gap_radial_clearance`. The present 1.45 mm value is a derived preliminary seed from Ø13.3/Ø16.2 image-profile estimates, not a measured clearance.
- The pole-piece top is terminated at the front plate inner-face datum, represented in the current local frame by `Z = front_plate_depth` (currently 3.0 mm). Its lower axial extent remains a provisional station; the back plate and bonded/pressed interface are not yet modelled.
- The central concentric land has been changed to an annular solid so it does not cap the through-bore.
- The annular gap remains available as a separate clearance-volume reference; it is not fused to either material component.

The headless test now asserts: a single front-plate solid, no front-plate/pole-piece volumetric intersection, pole-piece top coplanar with the inner-face datum, and derived bore ID consistent with the single radial-clearance parameter. It reports the relevant dimensions and intersection metrics.

The motor/voice-coil composition helper now obtains gap and axial stations from `motor.resolve_parameters()`, rather than reading the raw default parameter dictionary. This is necessary because the bore diameter is now derived. The standalone FreeCAD-independent fit contract's axial end default has been aligned to the 3.0 mm plate-depth datum.

### Deliberate limits

This increment does not add the magnet or back plate, does not assert the actual pole-piece lower termination or its joining method, and does not treat the 1.45 mm radial gap or 3 mm plate depth as measured physical dimensions. The current voice-coil fit remains an envelope-level check; it does not yet establish dynamic coil travel, winding overhang, axial end clearances or thermal/mechanical tolerances.

### Resume point

1. Run the updated motor/carrier-surround smoke test in the pinned FreeCAD 1.1.3 CI image.
2. Inspect the generated FCStd and JSON report for front-plate solid count, through-bore, pole-piece top datum and zero material intersection.
3. Run the motor/voice-coil composition and pure-Python fit tests after the derived-parameter propagation change.
4. Review the resulting geometry interactively when a local FreeCAD instance is available; specifically inspect the annular central land, B/C/D recesses, and the through-bore/outer gap wall.
5. Keep the pole-piece lower station, back-plate joint, magnet geometry and actual axial magnetic circuit explicitly unresolved pending evidence.


### Derived-interface regression coverage

Updated `test_motor_voice_coil_assembly.py` to cover the new parameter contract: defaults resolve through the motor builder, a supplied radial clearance derives the bore ID, front-plate depth determines the axial end/top datum, and a legacy raw `gap_outer_id` override cannot bypass the authoritative derived relationship. The standalone fit default now uses the same 3.0 mm axial end.

These Python tests are committed but their CI execution remains pending alongside the updated FreeCAD headless test.
