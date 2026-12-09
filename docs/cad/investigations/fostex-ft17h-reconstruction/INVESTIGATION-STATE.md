# FT17H CAD reconstruction — investigation state

_Status: initiated; drawing source inspected; CAD artefact construction not yet validated_  
_Last reconciled with repository: 2026-12-09_

## Objective

Develop an inspectable, editable geometric reconstruction of the Fostex FT17H in FreeCAD from available source drawings and photographs, while preserving the distinction between source-defined geometry, derived geometry, estimated placeholders and unknown internal construction.

The immediate purpose is to establish a reproducible reconstruction workflow and learn which source-to-model relationships can be represented and inspected. This is not yet a manufacturing, structural or acoustic validation task.

## Relationship to project state

This is a scoped investigation within the wider Open Baffle Lab project. It does not define the project or settle a universal CAD document structure. Root PROJECT-STATE.md remains authoritative for project-wide understanding; root PROGRESS.md remains the shared chronology.

## Current working position

### Source evidence

The user's Library folder `/fostex_FT17H` contains the dimension drawing `fostex_FT17H.png` and four photographs `fostex_ft17h-ldsound.ru-1.jpg`, `-3.jpg`, `-4.jpg` and `-5.jpg`. All five images were inspected on 2026-12-09.

The drawing visibly states Ø87 flange, 4 × Ø4.5 holes, Ø76 PCD, Ø65 front horn/waveguide reference diameter, Ø62.5 rear housing, and 38.5 / 49.5 depth dimensions. The four-hole arrangement is diagonal. See the model-input inventory for source status and datum caveats.

The photographs show assembled front geometry and several disassembly states, including a detached horn ring and exposed rear motor/terminal area. They support component decomposition and visual interpretation, but do not provide scale-calibrated dimensions for internal geometry.

The Library originals are not yet present in this Git repository. A clean clone cannot independently inspect them until the source assets are committed or otherwise made available through a durable repository-accessible source reference. Check redistribution provenance/permissions before committing third-party photographs.

### CAD and tooling

- FreeCAD 1.1.3 was used with the Neka FreeCAD MCP add-on to establish a local connection and create a simple cube.
- This demonstrates only basic connection and primitive creation. Document lifecycle, multi-solid composition, Boolean operations, native feature parameterisation, property/shape inspection and save/reopen persistence have not yet been verified.
- The proposed Neka add-on pin is tag 0.1.33; verify the installed checkout and API before relying on methods or return schemas.
- Keep the RPC endpoint local. Record actual FreeCAD/add-on versions and runtime details when the reconstruction script is run.
- No FCStd model or validated reconstruction script is currently committed.

### Geometry scenario

The model-input inventory records drawing dimensions and clearly separated estimated placeholders. The first model should use native, inspectable FreeCAD features where practical. The photographs suggest useful independently revisable front horn/ring and rear motor/terminal groupings, but their internal geometry remains provisional until dimensioned evidence is available.

The mounting-pattern calculation is preserved in the driver calculations directory. Its Ø76 PCD input and diagonal four-hole arrangement have now been visually checked against the drawing. The derived centres have not yet been inspected in FreeCAD.

## Completed in this investigation record

- Created a provisional CAD documentation entry point and task route.
- Preserved the earlier FT17H geometric input transcriptions and placeholder assumptions.
- Inspected the original Library dimension drawing and four disassembly/appearance photographs.
- Checked the drawing callouts and diagonal mounting pattern against the original dimension image.
- Formalised the four-hole mounting-pattern calculation and identified CAD verification steps.
- Distinguished existing published chart calculations/observations from CAD geometric calculations.

These are source-inspection and documentation outcomes only. They do not mean the FT17H CAD model has been built.

## Open questions and dependencies

1. Establish exact axial endpoints/datum interpretation for the 38.5 mm and 49.5 mm drawing dimensions before finalising axial feature placement.
2. Check provenance and redistribution permissions; decide whether to commit the original drawing and photographs into repository source records for clean-clone reproducibility.
3. Determine which components shown in the disassembly photographs should be separate CAD bodies/features for the intended first model question.
4. Verify FreeCAD MCP methods, API and return structures for document creation, code execution, inspection, save and reopen.
5. Build the first editable geometric envelope and inspect its feature tree and solids.
6. Verify the coordinate convention and all derived placements in the actual model.
7. Decide how the spreadsheet/provenance ledger relates to model-driving properties; do not imply expression linkage unless implemented.
8. Preserve the script, model, tool versions, run output and validation evidence when the first build is performed.

## Next useful action

Resolve the drawing's axial datums and source-asset provenance, then perform a minimal FreeCAD document lifecycle/save-reopen probe. Once these are understood, construct the flange and mounting pattern first; keep the horn/ring and rear motor assemblies as separately revisable features.

## Continuity pointers

- CAD workspace entry: docs/cad/README.md
- FT17H driver record: docs/cad/drivers/fostex-ft17h/README.md
- Model inputs: docs/cad/drivers/fostex-ft17h/model-input-inventory.md
- Calculation record: docs/cad/drivers/fostex-ft17h/calculations/mounting-pattern.md
- Continuation directory: continuation/README.md
- No historical CAD continuation trace is available in this directory. This state is a reconstruction of available repository records and the preceding discussion, not a verbatim transcript of a prior session.
