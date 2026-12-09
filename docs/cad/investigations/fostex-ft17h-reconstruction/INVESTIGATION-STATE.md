# FT17H CAD reconstruction — investigation state

_Status: initiated; drawing source inspected; CAD artefact construction not yet validated_  
_Last reconciled with repository: 2026-12-09_

## Objective

Develop an inspectable, editable FreeCAD representation of the Fostex FT17H from available drawings, photographs and (if justified) physical measurements. Preserve the distinction between the as-manufactured assembly, its reusable electroacoustic mechanism, and alternative acoustic integrations.

The CAD model is also a measurement-planning instrument: it should expose unknowns and identify what needs to be measured before any decision to disassemble a physical driver. The eventual use of the mechanism is open. Candidate configurations include retaining the original horn, using the mechanism with a custom horn, or investigating its integration into the open-baffle design. These choices depend on mechanical characterisation and acoustic simulation/measurement; none is selected or validated here.

## Relationship to project state

This is a scoped investigation within the wider Open Baffle Lab project. It does not define the project or settle a universal CAD document structure. Root PROJECT-STATE.md remains authoritative for project-wide understanding; root PROGRESS.md remains the shared chronology.

## Current working position

### Source evidence

The user's Library folder `/fostex_FT17H` contains the dimension drawing `fostex_FT17H.png` and four photographs `fostex_ft17h-ldsound.ru-1.jpg`, `-3.jpg`, `-4.jpg` and `-5.jpg`. All five images were inspected on 2026-12-09.

The drawing visibly states Ø87 flange, 4 × Ø4.5 holes, Ø76 PCD, Ø65 front horn/waveguide reference diameter, Ø62.5 rear housing, and 38.5 / 49.5 depth dimensions. The four-hole arrangement is diagonal. See the model-input inventory for source status and datum caveats.

The photographs show assembled front geometry and several disassembly states, including a detached ring and exposed driver components. The user's direct physical description clarifies that the case incorporates the horn; a brushed-aluminium ring is adhesively attached as a cover over three screws; those three screws secure the driver assembly to the horn. The driver internals comprise a magnet/motor, an aluminium dome diaphragm and a bullet-shaped aluminium phase plug. The photograph `fostex_ft17h-ldsound.ru-4.jpg` reveals the screw locations, but does not dimension them. The user's description establishes their fastening role; exact positions, axes, thread details and joint geometry remain to be measured or otherwise established. The photographs do not provide scale-calibrated dimensions for internal geometry.

The Library originals are not yet present in this Git repository. A clean clone cannot independently inspect them until the source assets are committed or otherwise made available through a durable repository-accessible source reference. Check redistribution provenance/permissions before committing third-party photographs.

### Cross-source image correspondence

Four newer Library images isolate the phase plug, the exposed drive with phase plug, the exposed drive without phase plug, and the front case/horn with its three driver-to-horn fixing locations exposed. The user identifies landmark correspondences between these isolated views, the earlier physical-unit photographs and the dimensioned manual drawing.

The dimension drawing itself shows the three inner fixing features in the front view. Their centres are nominally spaced at 120°, with the upper feature midway between the two upper outer mounting holes. A first raster digitisation gives an inner pattern radius of approximately 7.1 mm (nominal PCD approximately 14.2 mm) and phase 90° in the adopted front-view frame. This radius is image-derived, not dimensioned. The inner feature/hole diameter and exact geometry remain unresolved. The drawing suggests a common nominal centre, but the CAD model should retain independently adjustable inner-pattern centre offsets so the photo registration and physical unit can test rather than assume concentricity.

This is an instance of a general capability now documented in [Image-to-Geometry Registration](../../../../skills/image-to-geometry-registration/SKILL.md). Agents should look for shared landmarks across source images and dimensioned drawings, transfer only justified geometric constraints, and keep observed, user-identified, registered, derived and unresolved information distinct.

### CAD and tooling

- FreeCAD 1.1.3 was used with the Neka FreeCAD MCP add-on to establish a local connection and create a simple cube.
- This demonstrates only basic connection and primitive creation. Document lifecycle, multi-solid composition, Boolean operations, native feature parameterisation, property/shape inspection and save/reopen persistence have not yet been verified.
- The proposed Neka add-on pin is tag 0.1.33; verify the installed checkout and API before relying on methods or return schemas.
- Keep the RPC endpoint local. Record actual FreeCAD/add-on versions and runtime details when the reconstruction script is run.
- No FCStd model or validated reconstruction script is currently committed.

### Geometry and configuration scenario

The model-input inventory records drawing dimensions and clearly separated estimated placeholders. Keep the horn-incorporating case, brushed-aluminium adhesive-attached cover ring, three-screw driver-to-horn joint and driver assembly independently identifiable. Within the driver assembly, distinguish the magnet/motor, aluminium dome diaphragm and bullet-shaped aluminium phase plug. Do not treat the cover ring as the fastening mechanism, conflate the horn/case with the driver internals, or invent undocumented dimensions and interfaces.

The reconstruction has three linked but distinct concerns: (1) as-manufactured reconstruction, (2) electroacoustic mechanism characterisation independent of the original housing/horn, and (3) alternative acoustic integration. Candidate alternatives include a custom horn and possible open-baffle integration. Their feasibility depends on measured/simulated driver behaviour and on understanding the mechanism's acoustic termination; they are not design decisions at this stage.

The CAD model should expose unresolved parameters and drive a measurement plan. The user has physical units but prefers not to disassemble one without an advance list of missing dimensions and observations. Capture non-invasive assembly-state evidence first, then identify which unknowns are decision-critical before preparing any disassembly procedure.

The outer mounting-pattern calculation is preserved in the driver calculations directory. Its Ø76 PCD input and diagonal four-hole arrangement have been visually checked against the drawing. The derived centres have not yet been inspected in FreeCAD.

The new [axial profile and mounting-pattern specification](../../drivers/fostex-ft17h/axial-profile-and-mounting-pattern.md) resolves the drawing's axial dimension endpoints: 38.5 mm runs from the flange rear face to the rear-most face; 49.5 mm runs from the raised horn-top reference plane to the same rear-most face. The difference is 11.0 mm. It also records the separate inner three-feature pattern and an initial raster-derived axial silhouette. Flange thickness and profile transition stations remain approximate; the exact dimensioned axial relations are preserved separately from those placeholders.

## Completed in this investigation record

- Created a provisional CAD documentation entry point and task route.
- Preserved the earlier FT17H geometric input transcriptions and placeholder assumptions.
- Inspected the original Library dimension drawing and four disassembly/appearance photographs.
- Checked the drawing callouts and diagonal mounting pattern against the original dimension image.
- Formalised the four-hole mounting-pattern calculation and identified CAD verification steps.
- Interpreted the 38.5 mm and 49.5 mm dimension endpoints from the side-view extension lines.
- Digitised the three inner fixing-feature centres from the drawing front view as a provisional 120° pattern, keeping its radius and feature geometry explicitly image-derived/unresolved.
- Created a parameterised axial-profile and mounting-pattern specification for the first FreeCAD envelope.
- Distinguished existing published chart calculations/observations from CAD geometric calculations.

These are source-inspection and documentation outcomes only. They do not mean the FT17H CAD model has been built.

## Open questions and dependencies

1. Compare the raster-derived axial profile stations and inner-pattern radius with the drawing at higher effective resolution or a registered physical view; retain their provisional status until checked.
2. Annotate and interpret the additional screw locations visible in `fostex_ft17h-ldsound.ru-4.jpg`; establish their coordinates, axes and functions only to the level supported by evidence.
3. Check provenance and redistribution permissions; decide whether to commit the original drawing and photographs into repository source records for clean-clone reproducibility.
4. Determine which components shown in the disassembly photographs should be separate CAD bodies/features, particularly the housing versus the electroacoustic mechanism.
5. Build the initial non-invasive measurement register and identify which unknowns affect the original assembly, reusable mechanism, custom-horn interface or open-baffle integration.
6. Verify FreeCAD MCP methods, API and return structures for document creation, code execution, inspection, save and reopen.
7. Build the first editable external envelope and inspect its feature tree and solids.
8. Verify the coordinate convention and all derived placements in the actual model.
9. Decide how the provenance ledger relates to model-driving properties; do not imply expression linkage unless implemented.
10. Preserve the script, model, tool versions, run output and validation evidence when the first build is performed.

## Next useful action

Run `docs/cad/drivers/fostex-ft17h/freecad/build_ft17h_envelope.FCMacro` in the local FreeCAD GUI. Inspect Revolution and Pocket validity, front/side silhouette, the four outer holes and the three construction-only inner markers. Save, close and reopen the FCStd file. Record FreeCAD version, observed geometry, feature validity and any corrections in a dated continuation trace. The macro is authored but has not been executed or validated in this environment.

## Continuity pointers

- CAD workspace entry: docs/cad/README.md
- FT17H driver record: docs/cad/drivers/fostex-ft17h/README.md
- Model inputs: docs/cad/drivers/fostex-ft17h/model-input-inventory.md
- Axial profile and mounting-pattern specification: ../../drivers/fostex-ft17h/axial-profile-and-mounting-pattern.md
- FreeCAD construction macro and validation checklist: ../../drivers/fostex-ft17h/freecad/README.md
- Measurement and access plan: measurement-plan.md
- Calculation record: docs/cad/drivers/fostex-ft17h/calculations/mounting-pattern.md
- Continuation directory: continuation/README.md
- Latest continuation trace: [2026-12-09 — Drawing-to-CAD geometry specification](continuation/2026-12-09-drawing-to-cad-geometry.md). This is a trace of the current work unit, not a verbatim transcript.
