# FT17H CAD reconstruction — investigation state

_Status: initiated; CAD artefact construction not yet validated_  
_Last reconciled with repository: 2026-12-09_

## Objective

Develop an inspectable, editable geometric reconstruction of the Fostex FT17H in FreeCAD from available source drawings and images, while preserving the distinction between source-defined geometry, derived geometry, estimated placeholders and unknown internal construction.

The immediate purpose is to establish a reproducible reconstruction workflow and learn which source-to-model relationships can be represented and inspected. This is not yet a manufacturing, structural or acoustic validation task.

## Relationship to project state

This is a scoped investigation within the wider Open Baffle Lab project. It does not define the project or settle a universal CAD document structure. Root PROJECT-STATE.md remains authoritative for project-wide understanding; root PROGRESS.md remains the shared chronology.

## Current working position

### Evidence

- The repository contains a Fostex manufacturer specification/response-graph record and a separate third-party published chart record.
- The FT17H chart work contains source images, digitised observations and direct cursor transcriptions, but these are not CAD geometry inputs by default.
- A dimension drawing was used in the preceding session to transcribe the preliminary external dimensions listed in the model-input inventory. The source image has not yet been linked to this CAD record and the transcriptions require audit.
- No project physical-unit measurements of the FT17H are recorded.

### CAD and tooling

- FreeCAD 1.1.3 was used with the Neka FreeCAD MCP add-on to establish a local connection and create a simple cube.
- This demonstrates only basic connection and primitive creation. Document lifecycle, multi-solid composition, Boolean operations, native feature parameterisation, property/shape inspection and save/reopen persistence have not yet been verified.
- The proposed Neka add-on pin is tag 0.1.33; verify the installed checkout and API before relying on methods or return schemas.
- Keep the RPC endpoint local. Record actual FreeCAD/add-on versions and runtime details when the reconstruction script is run.
- No FCStd model or validated reconstruction script is currently committed.

### Geometry scenario

The model-input inventory records the earlier envelope transcription and clearly separated estimated placeholders. The first model should use native, inspectable FreeCAD features where practical and keep the flange, horn placeholder, rear housing and terminals independently revisable.

The mounting-pattern calculation is preserved in the driver calculations directory. Its result is derived from a preliminary PCD transcription; it has not yet been checked against the original drawing or a FreeCAD feature.

## Completed in this investigation record

- Created a provisional CAD documentation entry point and task route.
- Preserved the earlier FT17H geometric input transcriptions and placeholder assumptions without promoting them to measured or verified dimensions.
- Formalised the four-hole mounting-pattern calculation and identified its verification steps.
- Distinguished existing published chart calculations/observations from CAD geometric calculations.

These are documentation and continuity outcomes only. They do not mean the FT17H CAD model has been built.

## Open questions and dependencies

1. Recover and link the dimension drawing used for the prior transcription; verify the callouts and view datums.
2. Confirm the intended mounting-hole angular arrangement from the drawing.
3. Decide which external features are needed for the first reconstruction question; do not infer hidden internal parts.
4. Verify FreeCAD MCP methods, API and return structures for document creation, code execution, inspection, save and reopen.
5. Build the first editable geometric envelope and inspect its feature tree and solids.
6. Verify the coordinate convention and all derived placements in the actual model.
7. Decide how the spreadsheet/provenance ledger relates to model-driving properties; do not imply expression linkage unless implemented.
8. Preserve the script, model, tool versions, run output and validation evidence when the first build is performed.

## Next useful action

Recover the dimension drawing and verify the mounting pattern and overall envelope before committing to the initial FreeCAD geometry. In parallel, inspect the installed Neka MCP tag/API and perform a minimal document lifecycle/save-reopen probe. Keep the two strands separate until their dependencies converge.

## Continuity pointers

- CAD workspace entry: docs/cad/README.md
- FT17H driver record: docs/cad/drivers/fostex-ft17h/README.md
- Calculation records: docs/cad/methodology/calculation-records.md
- Continuation directory: continuation/README.md
- No prior CAD session continuation trace has yet been committed in this investigation. This state is a reconstruction of the currently available records and the preceding discussion, not a verbatim transcript of a prior session.
