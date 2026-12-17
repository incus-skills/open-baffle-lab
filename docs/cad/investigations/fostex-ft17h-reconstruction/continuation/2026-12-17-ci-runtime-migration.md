# 2026-12-17 — Debian-default CI runtime and Devuan alternative

## Operator direction

The operator requested that the existing Devuan image configuration remain available as an option while Debian becomes the new default.

## Runtime implementation

- Added `.github/freecad-ci/Dockerfile`, based on `debian:testing-slim`, installing the exact `freecad=1.1.3+dfsg-3` package and `python3-pytest` at image-build time.
- Added `.github/workflows/build-freecad-ci-image.yml`; it publishes the prebuilt runtime to GHCR when the image definition changes or by manual dispatch.
- Image build run [#49910673237](https://github.com/incus-skills/open-baffle-lab/actions/runs/49910673237) completed successfully. The Docker build executed the Dockerfile's FreeCAD executable/version assertion and produced:
  `ghcr.io/incus-skills/open-baffle-lab/freecad-ci@sha256:da256b98464508a2cf67c17fe397ac03036f79707de8fa5071d36f6487ea2838`.
- Updated `.github/workflows/freecad-ci.yml`: Debian GHCR image is the default for push and pull-request validation; manual workflow dispatch offers `debian` and `devuan`. Devuan retains its original pinned image digest and installs/asserts the same FreeCAD package version only when selected. Geometry test commands and report assertions are shared.
- Updated `docs/cad/FREECAD-COMPATIBILITY.md` to record Debian as primary CI, Devuan as the manual alternative, and the two pinned image identities.

## Stale test expectation correction

The exact-head Devuan run [#49910690430](https://github.com/incus-skills/open-baffle-lab/actions/runs/49910690430) successfully initialized its container, installed FreeCAD and reached the pure-Python suite. It failed two assertions that still encoded the superseded 1.0 mm / `user_confirmed` horn projection and old -8.9 mm horn station. This is a stale test-contract failure, not a runtime failure.

Updated:
- `test_assembly_architecture.py`: expect 0.1 mm and `calculated`, matching the operator-approved 49.5 mm drawing datum.
- `test_driver_assembly.py`: expect horn station Z=-8.0 mm, matching the same drawing-governed datum.

No geometry builder, model parameter, or smoke-test assertion was changed in this correction.

## Validation state

- Debian image publication: **passed**, run #49910673237, image digest recorded above.
- The image build ran the FreeCAD command-line version check, but the full project test suite has not yet been demonstrated in the Debian image.
- Default Debian exact-head workflow run #49951077369 (head at the CI workflow switch) was rerun after its first container initialization was cancelled. Its second attempt was observed in progress at container initialization; no geometry test result or pass is claimed.
- A later exact-head run is required for the latest branch head after the compatibility-policy documentation update.
- Devuan alternative has not yet been manually dispatched against the corrected test expectations.
- No local FreeCAD GUI, Neko MCP or RPC inspection is claimed.

## Next bounded action

Obtain a successful Debian-default exact-head run and inspect all test results and uploaded JSON/FCStd artifacts. Then run the same workflow with manual input `runtime=devuan` to verify the retained alternative. If Debian initialization fails at GHCR authentication or image pull, inspect the container initialization log before changing the image or geometry code.

## Debian exact-head run and report-contract correction

- Debian-default PR run [#49951273363](https://github.com/incus-skills/open-baffle-lab/actions/runs/49951273363) on `ae3d492de74de5fc9cbdf9d2011a2265d467bc7e` successfully pulled the pinned GHCR image, initialized the container, and reported FreeCAD `1.1.3+dfsg-3` / FreeCAD 1.1.3.
- The complete pure-Python suite passed: 59 tests and 2 subtests. Motor, aluminium-cover, and horn/unified-phase-plug smoke tests passed. The top-level assembly smoke script itself also printed PASS after its save/reopen checks.
- The workflow nevertheless failed its post-smoke JSON assertion because it expected the obsolete key `user_confirmed_vs_drawing_implied_protrusion_conflict_mm`. The current report schema intentionally records the historical value as `superseded_user_confirmed_vs_drawing_protrusion_difference_mm`; the report already emits that field and value. This is an assertion/schema-name mismatch, not a geometry failure.
- Corrected only the workflow assertion to use the authoritative report key in commit `e58ef313405211f376dba54fcc530c1822802810`. No geometry builder, parameter, smoke-test geometry, or report schema was changed.
- A fresh exact-head Debian run is now required to verify the corrected workflow assertion and continue into the report-only cover-interface BRep diagnostic. The uploaded artifact from #49951273363 remains available for inspection, but the run is not green.
- Devuan manual-dispatch validation remains outstanding. No local FreeCAD GUI, Neko MCP or RPC inspection is claimed.
