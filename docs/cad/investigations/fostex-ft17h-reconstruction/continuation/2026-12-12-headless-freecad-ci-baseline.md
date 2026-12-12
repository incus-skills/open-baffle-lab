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

The Devuan Freia container tag is a moving release tag. The apt package version is asserted exactly, but the container image digest is not yet pinned. Before treating this as a fully reproducible long-term required check, record and pin the tested container digest. If the exact package disappears from Freia repositories, CI must fail rather than silently install another FreeCAD version.

## Migration sequence

1. Establish and pass the 1.1.3+dfsg-3 headless baseline.
2. Preserve its report and environment identity.
3. Exercise migration to upstream FreeCAD 26.3 as a separate candidate job/branch; compare API, kernel and geometry results before changing the primary target.
4. Apply the same documented procedure for FreeCAD 27.x.

## Validation status

The GitHub files have been committed to the PR branch. The workflow has not yet been observed running successfully. The initial headless motor smoke test and its FreeCAD Boolean/shape assertions therefore remain unverified until GitHub Actions executes them. Interactive FreeCAD inspection remains necessary.
