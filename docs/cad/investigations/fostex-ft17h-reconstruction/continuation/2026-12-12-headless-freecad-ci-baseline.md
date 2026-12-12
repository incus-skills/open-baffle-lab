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
