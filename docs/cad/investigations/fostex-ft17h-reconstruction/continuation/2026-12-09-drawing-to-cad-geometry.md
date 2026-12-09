# Continuation — FT17H drawing-to-CAD geometry specification

_Date: 2026-12-09_  
_Working branch: `investigation/agent-ingress-ft17h-cad-continuity`  
_Context: PR #58, draft/open at time of work_

## Starting position

Resumed the FT17H CAD reconstruction from the investigation state and existing Library source images. The task was to interpret the dimensioned drawing sufficiently to support a parameterised FreeCAD external-envelope model, and preserve the result in the repository.

Source images inspected in this session:

- `/fostex_FT17H/fostex_FT17H.png` — dimensioned drawing, 1385 × 626 px.
- `/fostex_FT17H/fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg` — exposed three-screw photograph, 460 × 458 px.

The images were accessed from the user's Library and materialised into the working container for inspection. They were not added to Git; the drawing remains an external Library dependency for a clean clone.

## Work performed

- Inspected the dimension drawing at native resolution and in enlarged front/side crops.
- Interpreted the 38.5 mm dimension as running from the rear face of the flange to the rear-most axial face.
- Interpreted the 49.5 mm dimension as running from the raised horn-top reference plane to the same rear-most face.
- Recorded the 11.0 mm difference between those two axial references.
- Confirmed the drawing-defined Ø87 flange, four Ø4.5 mm outer holes on Ø76 mm PCD, Ø65 mm front horn/waveguide reference diameter and Ø62.5 mm rear housing diameter.
- Identified the three separate inner fixing features in the drawing front view. Their nominal 120° spacing and angular phase are visible; a first raster digitisation gives an approximate radius of 7.1 mm. This is explicitly not a dimensioned value.
- Digitised an initial outer axial silhouette, keeping flange thickness, horn crown radius and rear profile transitions as editable image-derived placeholders.
- Preserved the distinction between the three inner fixing features and the four outer mounting holes. No Ø4.5 mm diameter has been assigned to the inner features.
- Updated the model-input inventory, mounting-pattern calculation, driver index, measurement plan and investigation state. Added a dedicated axial-profile specification.

## Results and limits

The new [axial profile and mounting-pattern specification](../../../drivers/fostex-ft17h/axial-profile-and-mounting-pattern.md) is the current input for the first FreeCAD external envelope.

The exact drawing-stated axial relation is retained independently of the raster-derived flange thickness/profile stations. The first raster readings imply approximately 3.0 mm flange thickness and a horn-top plane around 7.7 mm forward of the flange front datum; their small closure discrepancy against 49.5 mm is retained rather than hidden by changing a drawing dimension.

The inner three-feature radius is approximate. Its shape/diameter, fastener standard, axes and detailed joint geometry remain unresolved. The drawing suggests a common centre, but independent inner-pattern centre offsets remain exposed so later registration/measurement can challenge concentricity.

No FreeCAD document, script, solid, save/reopen validation, physical measurement or disassembly was performed. This work creates CAD inputs; it does not claim CAD implementation or physical conformance.

## Tool/runtime state

- Source images were materialised for visual inspection in the working container.
- GitHub repository updates were made through the connected repository integration on the existing PR branch.
- No local FreeCAD runtime or MCP calls were made in this work unit.

## Next useful action

Build the first parameterised external envelope in FreeCAD from the new specification. Start with the flange and outer four-hole pattern, then the revolved horn/case and rear silhouette. Keep the three inner features separate and parameterised; do not invent their drill diameter or detailed slot geometry. Verify the document lifecycle and save/reopen behaviour before claiming a persistent model.


## FreeCAD construction artifact authored

After the drawing-derived specification, authored the first local FreeCAD macro:

- `docs/cad/drivers/fostex-ft17h/freecad/build_ft17h_envelope.FCMacro`
- Usage and validation notes: `docs/cad/drivers/fostex-ft17h/freecad/README.md`

The macro creates a parameter/status spreadsheet, a revolved external-envelope proxy, four drawing-defined outer mounting holes and a separate three-marker inner reference sketch. The inner markers are construction geometry only; no inner hole diameter or cut is invented.

The revolved profile is closed to the axis and fills unknown internal regions. It is explicitly a silhouette/envelope proxy, not a valid internal driver/horn model and not suitable for volume, mass, acoustic or manufacturing inference. The spreadsheet records provenance but is not yet expression-linked to sketch geometry; the macro parameter block is the editable regeneration source.

The macro has **not** been executed in FreeCAD. Revolution/Pocket validity, sketch orientation, orthographic comparison, save/reopen persistence and actual FCStd output remain unverified. No FreeCAD runtime is available in this work session. The next action is local execution and inspection using the README checklist.
