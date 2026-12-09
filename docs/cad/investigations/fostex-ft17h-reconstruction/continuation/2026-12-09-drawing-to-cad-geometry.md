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

## Local FreeCAD execution observation — 2026-12-09

_User-reported result; not independently inspected in this work session._

After the document-existence check was corrected in the macro, the user reports that the macro runs and produces a closed shape reflecting the technical drawing's outer-case dimensions.

This establishes that the corrected macro reaches document/geometry generation and that a closed external-envelope shape is produced in the user's FreeCAD environment. It is an initial execution observation, not a completed CAD validation.

Not yet established by this report:

- whether the Revolution and outer Pocket features individually report valid states;
- whether all four outer mounting holes are present, through-cut, Ø4.5 mm and correctly located on the Ø76 mm PCD;
- whether the three inner construction markers are present and correctly displayed;
- whether front/side orthographic comparisons have been made;
- whether the document has been saved and successfully reopened.

The observed closed shape is consistent with the macro's deliberately closed external-envelope proxy. It must not be interpreted as evidence of the horn passage or other internal geometry. The proxy fills unknown internal regions and remains unsuitable for mass, volume, wall-thickness, acoustic or manufacturing inference.

The macro's first-run document lookup failure and correction are also part of the execution history: FreeCAD raises NameError when that document does not exist. The macro now checks membership in App.listDocuments() before closing an existing document.

## Next validation step

Inspect the feature tree and report the Revolution and Pocket validity separately. Then inspect the four outer holes in front and side views, followed by the three inner construction-only markers. Record save/reopen behaviour and the FreeCAD version. Do not infer those checks from the fact that a closed shape is visible.

## FreeCAD feature validity check — 2026-12-09

_User-supplied FreeCAD Python-console output._

The user inspected the generated document's two principal PartDesign features using `Shape.isValid()` and `Shape.isNull()`. Reported output:

```text
EnvelopeRevolution exists: True valid: True null: False
OuterMountingHolePocket exists: True valid: True null: False
```

This confirms that both named feature objects exist and each currently exposes a non-null shape that FreeCAD reports as valid. It upgrades the result beyond the initial visual observation: the revolution and the final pocket feature have valid shape representations according to this check.

Scope limitation: this check does not independently establish that the four holes are correctly positioned, Ø4.5 mm, through the flange, or visually consistent with the drawing. It also does not validate the inner construction markers, axial dimensions, orthographic silhouette correspondence, or save/reopen persistence. No inference about internal horn/driver geometry is warranted.

## Remaining immediate checks

Inspect the flange in front and rear views to confirm the four outer holes are visible and correctly placed. Confirm the three inner markers remain construction references only. Then save, close and reopen the FCStd document and repeat the feature validity check.

## Front-view visibility check — 2026-12-09

_User-reported observation._

In the generated model's front view, the user can see all four outer mounting holes. The three additional inner features previously identified from the drawing are not visible in that view.

This is not yet evidence that the inner features were omitted from the source sketch. In the authored macro they were deliberately represented as construction-only circles, not pockets or solid cut-outs. Construction geometry is normally shown while editing its sketch and is not necessarily displayed as part of the finished 3D model. Therefore, their absence as visible openings in the solid is consistent with the current implementation.

The next discriminating check is to open the inner-pattern sketch for editing and determine whether its three construction circles are present. If present, the current result is a display/representation distinction rather than missing sketch geometry. If absent, inspect the sketch geometry creation and visibility state before changing the model. No inner holes should be cut until their physical form and dimensions are established.


## Inner fixing reference sketch inspection — 2026-12-09

_User-supplied FreeCAD Python-console output._

The user inspected the sketch object `InnerFixingReferences` and reported:

```text
0 Circle construction: True
1 Circle construction: True
2 Circle construction: True
```

This confirms that the sketch contains three geometry elements, each a circle and each flagged as construction geometry. The three inner references are therefore present in the sketch; their absence as openings in the finished solid is expected and consistent with the intended representation. They are references, not cut holes.

The user also supplied selection-console lines identifying `InnerFixingReferences.Edge1` near (0, 7.45, 0.008), and a selection/deselection of the sketch horizontal axis. This is consistent with an inner reference near the expected pattern radius, but does not by itself establish the centres, equal radii, angular spacing, or registration of all three circles.

Remaining checks are to inspect the three circle centres/radii and compare their pattern with the drawing, then continue with outer-hole dimensions/through-cut and document save/reopen validation. Do not convert the inner references into pockets or infer fastener diameter from their construction-circle radii.


## Inner fixing reference coordinates and radii — 2026-12-09

_User-supplied FreeCAD Python-console output._

The user inspected the three elements in `InnerFixingReferences` and reported:

```text
0 centre: Vector (4.347496136973104e-16, 7.1, 0.0) radius: 0.35
1 centre: Vector (-6.148780366869514, -3.5500000000000007, 0.0) radius: 0.35
2 centre: Vector (6.148780366869512, -3.550000000000003, 0.0) radius: 0.35
```

The three construction-circle centres form the intended nominal pattern: radius 7.1 mm from the sketch origin, angular positions 90°, 210° and 330°, with 120° separation. This corresponds to a nominal 14.2 mm PCD. All three construction circles have radius 0.35 mm (diameter 0.70 mm).

Interpretation boundary: the 0.70 mm diameter belongs to the sketch's construction markers; it is not evidence of a physical fixing-hole diameter, screw diameter, or clearance. The centre coordinates remain image-derived estimates rather than dimensioned drawing values. This console output verifies the generated sketch geometry and its current values, not physical conformance.

The inner-reference sketch inspection is now complete at the level of existence, construction status, centres and radii. Remaining CAD checks include verifying the drawing-defined outer-hole geometry and through-cut, reviewing the envelope silhouette, and saving/closing/reopening the document.


## Outer mounting-hole sketch dimensions — 2026-12-09

_User-supplied FreeCAD Python-console output._

The user inspected all four elements of `OuterMountingHoles` and reported:

```text
0 centre: Vector (26.870057685088806, 26.870057685088803, 0.0) radius: 2.25
1 centre: Vector (-26.870057685088803, 26.870057685088806, 0.0) radius: 2.25
2 centre: Vector (-26.870057685088813, -26.870057685088803, 0.0) radius: 2.25
3 centre: Vector (26.8700576850888, -26.870057685088813, 0.0) radius: 2.25
```

This confirms four sketch circles of radius 2.25 mm (diameter 4.5 mm), with centres at the four sign combinations of (26.8700576851, 26.8700576851) mm. Each centre is 38 mm from the sketch origin, giving a 76 mm PCD, and the positions are 90° apart with a 45° angular offset from the sketch axes.

The sketch geometry therefore matches the drawing-defined Ø4.5 mm / Ø76 mm PCD mounting pattern to the reported numerical precision. This verifies the sketch inputs, not independently the final Pocket's through-cut or the physical flange. The Pocket shape validity was previously checked, but through-cut extent remains a separate validation.


## Outer mounting-hole Pocket depth and through-cut interpretation — 2026-12-09

_User-supplied FreeCAD Python-console output, interpreted alongside the authored macro._

The user reports:

```text
Pocket length: 3.5 mm
Pocket valid: True
Pocket volume: 147342.2531597187
```

The macro defines the provisional flange thickness as 3.0 mm, with the flange spanning global z = 0 to z = 3.0 mm. It places the `OuterMountingHoles` sketch at z = 3.0 mm (the flange rear plane), and creates a PartDesign Pocket with `Length = FLANGE_THICKNESS + 0.5` and `Reversed = False`. In this sketch orientation, the normal Pocket direction is towards negative z, through the flange and 0.5 mm beyond its front face.

Together with the reported valid Pocket shape, this establishes that the four outer holes are configured as through-cuts across the modelled flange, with a 0.5 mm depth overrun relative to the current 3.0 mm flange-thickness placeholder.

Evidence qualification: the through-cut conclusion is for the generated CAD geometry and its authored feature direction/depth. The 3.0 mm flange thickness is raster-derived, not a drawing-stated dimension or physical measurement. The reported Pocket volume is retained as raw output only; it is not used as a validation metric. This does not establish physical flange thickness or conformance of an actual FT17H.
