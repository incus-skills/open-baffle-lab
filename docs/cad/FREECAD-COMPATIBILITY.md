# FreeCAD compatibility and migration policy

## Purpose

Record the supported FreeCAD execution environments for repository CAD construction and validation. Component builders and their parameter/evidence records remain the authoritative construction sources; generated FreeCAD documents and exports are build artefacts.

## Initial baseline

| Role | Environment | Policy |
|---|---|---|
| Local development | Devuan Freia, Debian Testing lineage, amd64 | FreeCAD `1.1.3+dfsg-3` |
| Primary CI | Devuan Freia container, amd64 | Install and assert exact package version `1.1.3+dfsg-3` |
| Upstream compatibility | FreeCAD 1.1.3 | Record separately if tested; do not imply binary identity with the Devuan DFSG build |

The initial CI target intentionally matches the user's current local distribution package. It is not the newest upstream release. The package version assertion is deliberate: if the Freia repository no longer provides the pinned package, CI must fail visibly and the environment migration must be reviewed rather than silently installing a different version.

## Validation layers

1. Pure-Python tests validate parameter records, provenance, registry entries, interface contracts and calculations without importing FreeCAD.
2. Headless FreeCAD tests construct real documents, invoke the same component builders used interactively, recompute, and validate generated shapes and exports.
3. Interactive inspection remains necessary for visual topology review, assembly relationships, evidence interpretation and engineering judgement.

Headless and GUI workflows must call the same geometry builders. GUI-only presentation code must not be required by headless geometry construction.

## Required build record

Every headless validation run should record:

- exact FreeCAD executable version and distribution package version;
- Python and OpenCASCADE versions when available;
- repository commit SHA and workflow run;
- component builder and parameter-set identity;
- recompute result, null/valid shape status, solid count and bounding box;
- interface-check results and export status.

Do not treat successful recompute or STEP export alone as proof of physical correctness.

## Version migration procedure

A FreeCAD version change is a controlled validation-environment migration:

1. Preserve the currently passing workflow and its exact environment definition.
2. Add the candidate version as a separate compatibility job or branch of the matrix; do not replace the primary target immediately.
3. Run the same pure-Python and headless geometry tests against the candidate.
4. Compare build reports, shape validity, solid counts, bounding boxes, placements, interface clearances and STEP exports. Record kernel and Python changes.
5. Classify differences as environment/API changes, kernel/topology changes, or actual project geometry regressions.
6. Resolve or explicitly accept documented differences, retain before/after reports, and obtain project approval before changing the primary CI target.
7. Update this policy, container/build definition and continuation trace together.

### Planned transitions

- **Initial:** Devuan Freia FreeCAD `1.1.3+dfsg-3`.
- **First migration exercise:** upstream CalVer FreeCAD `26.3`. This tests the migration procedure and the new upstream release-numbering scheme; it does not automatically become the primary target.
- **Next migration:** FreeCAD `27.x`, using the same procedure after the 26.3 transition has been evaluated.

The project must not infer API compatibility from version-number similarity. Record the exact FreeCAD, Python and OpenCASCADE versions in each report.

## Current limitations

The initial CI increment validates the motor builder as a real FreeCAD document smoke test. It does not yet claim full assembly validation. The motor's A/B/C/D geometry, Boolean intersections, carrier-surround correspondence, save/reopen persistence and complete assembly composition require subsequent dedicated checks and interactive review.
