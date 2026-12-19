# FreeCAD compatibility and migration policy

## Purpose

Record the supported FreeCAD execution environments for repository CAD construction and validation. Component builders and their parameter/evidence records remain the authoritative construction sources; generated FreeCAD documents and exports are build artefacts.

## Runtime roles

| Role | Environment | Policy |
|---|---|---|
| Routine CI (push and pull request) | Debian Testing-derived GHCR image, amd64 | Default runtime; prebuilt image pinned by digest and containing exact package `1.1.3+dfsg-3` plus pytest |
| Optional compatibility CI | Devuan Freia container, amd64 | Available only through manual workflow selection; not a required PR/push gate |
| Local interactive development | User-managed host environment | Record the actual local FreeCAD version/runtime when observed; do not infer it from CI |
| Upstream compatibility | FreeCAD upstream release | Record separately if tested; do not imply binary identity with either distribution build |

The primary CI environment is a deliberately built Debian Testing-derived image, published to GHCR and consumed by immutable digest. FreeCAD and pytest are installed when that image is built, not during each routine validation run. The image currently pins FreeCAD `1.1.3+dfsg-3`; its package inventory and apt source information are retained in an image manifest. The image build is an explicit infrastructure operation, separate from geometry validation.

Devuan Freia remains available as a manually selected compatibility alternative in the same workflow. It is not part of routine push/PR validation and its package-install step runs only when that optional path is explicitly selected. This preserves a distribution comparison path without making the default validation depend on Docker Hub pulls or repeated package installation. Do not describe Devuan as the primary runtime or as an outstanding requirement for a passing Debian run.

The pinned package version is deliberate: if Debian Testing or Devuan no longer provides the selected version when an image is rebuilt or the alternative is run, that environment must fail visibly rather than silently installing a different version. The GHCR image digest freezes the already-built Debian runtime for normal CI; rebuilding it is a controlled environment update.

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

### Current runtime selection

- **Default:** Debian Testing-derived GHCR image, FreeCAD `1.1.3+dfsg-3`, pinned at `sha256:da256b98464508a2cf67c17fe397ac03036f79707de8fa5071d36f6487ea2838`; used for all routine push and pull-request validation.
- **Optional alternative:** Devuan Freia base image, pinned at `sha256:a791e5afea5a3c33e0d2905790fc555b8d64e6d5a1bcac5bb0dfaa932cc71ba1`; selected only through manual workflow dispatch, with the exact FreeCAD package installed and asserted in that manually selected job.
- Image definition: `.github/freecad-ci/Dockerfile`.
- Image publication workflow: `.github/workflows/build-freecad-ci-image.yml`.
- Routine geometry validation consumes the prebuilt Debian image and does not install FreeCAD again.

### Planned transitions

- **Current:** Debian Testing-derived GHCR image with FreeCAD `1.1.3+dfsg-3` is the default CI target; Devuan Freia remains an optional compatibility path.
- **First migration exercise:** upstream CalVer FreeCAD `26.3`. This tests the migration procedure and the new upstream release-numbering scheme; it does not automatically become the primary target.
- **Next migration:** FreeCAD `27.x`, using the same procedure after the 26.3 transition has been evaluated.

The project must not infer API compatibility from version-number similarity. Record the exact FreeCAD, Python and OpenCASCADE versions in each report.

## Current limitations

Headless CI validates the component builders, top-level FT17H assembly, exploded presentations, assembled/exploded save-reopen persistence and report-only cover-interface diagnostics in the pinned Debian runtime. These checks do not establish interactive visual quality or local GUI behaviour. Interactive inspection and physical cover-interface evidence remain separate requirements; see the current FT17H continuation trace.


## First successful headless baseline — 2026-12-12

GitHub Actions run [49003265861](https://github.com/incus-skills/open-baffle-lab/actions/runs/49003265861) completed successfully. The job installed and asserted `freecad 1.1.3+dfsg-3`, ran the motor builder through `freecadcmd`, recomputed the document, checked returned shapes for null/valid status, checked both C/D tangent coordinates against A's radius, and uploaded a JSON report.

Observed environment: FreeCAD 1.1.3 revision 20260725; Python 3.14.10; OpenCASCADE shared libraries report major version 7.9 (package logs identify OCCT 7.9.2+dfsg-5). The local Devuan package identity matches, but this runtime stack is a container build and should not be assumed bit-for-bit identical to the user's host.

The tested Devuan Freia image digest is now pinned in the workflow: `sha256:a791e5afea5a3c33e0d2905790fc555b8d64e6d5a1bcac5bb0dfaa932cc71ba1`.

The JSON report records the motor front-plate result as two solids, while other returned solids include one solid each and the datum-reference compound has zero solids as expected for vertex references. This is not automatically a failure, but the two-solid front-plate result must be examined before deciding whether it represents intended disconnected material or an unintended Boolean/topology outcome. Shape validity alone does not settle that question.
