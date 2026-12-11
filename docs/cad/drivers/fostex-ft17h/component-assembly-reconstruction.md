# FT17H component assembly reconstruction

_Status: component-oriented FreeCAD macro authored; FreeCAD execution and drawing-overlay validation pending._

## Source and coordinate frame

Primary drawing: the user's Library file `/fostex_FT17H/fostex_FT17H.png` (front plan and side elevation). The model uses the established frame: X/Y are the front-view plane, Z=0 is the flange front face, +Z points rearwards, and the horn/cover projects into negative Z.

The two orthogonal views are interpreted together. The front view constrains concentric diameters and fixing patterns; the side elevation constrains axial stations, shoulders and external bevels. Photograph evidence is used for the phase-plug topology and the separate driver-to-horn screw pattern. The drawing-stated 49.5 mm overall depth and 38.5 mm rear depth are both retained. Current raster-derived flange thickness (3.0 mm) and horn-rim station (-7.7 mm) imply 49.2 mm, leaving a 0.3 mm closure discrepancy; the macro records it rather than forcing a drawing-stated dimension to fit.

## Components generated

| Component | FreeCAD representation | Evidence / boundary |
|---|---|---|
| Mounting flange | PartDesign Body, constrained Sketcher plan, Pad | Ø87, 4 × Ø4.5 on Ø76 PCD are drawing-stated. 3.0 mm thickness is raster-derived. The Ø41.5 central aperture is a provisional interface derived from the cover ID, not a separate drawing callout. |
| Aluminium cover | Separate PartDesign Body and 360° Revolution | Ø65 OD, Ø41.5 ID and 7.1 mm axial section height are user-scaled measurements. The upper bevel height is 0.8 mm, as clarified by the user. |
| Front case / horn-incorporating case | External cylindrical reference surface | Radius 30.0 mm and Z stations 3.0–23.5 mm are raster-derived. Zero-thickness surface only; no internal passage or wall thickness is invented. |
| Rear housing | Separate external cylindrical and tapered reference surfaces | Ø62.5 and 38.5 mm rear depth are drawing-stated. Intermediate station and rear-cap radius are raster-derived. No internal motor or chamber is represented. |
| Phase-plug bullet | Separate PartDesign Revolution | Bullet topology is photograph-observed; profile values remain generic model-scaffold placeholders. |
| Phase-plug supports | Three separate rectangular solids in a grouped Part feature | Three supports are photograph-observed; dimensions and phase remain scaffold placeholders. |
| Phase-plug carrier | Separate PartDesign annular Pad | Ring topology is photograph-observed; dimensions and axial position remain scaffold placeholders. |
| Central front-view features | Separate construction-only reference sketch | Three features and 120° spacing are drawing-visible; approximately 7.1 mm radius is raster-derived. Exact slot/hole geometry and diameter remain unresolved. |
| Driver-to-horn screw positions | Separate construction-only reference sketch | Three positions cross-identified in photographs; 24.7 mm pattern radius is image-registration provisional. This is distinct from both the central three-feature pattern and the four flange mounting holes. |
| Raised horn-mouth rim | Separate construction reference circle | Radius about 20–21 mm and Z=-7.7 mm are raster-derived placeholders. It is not merged into the aluminium cover. |

## Corrected aluminium-cover section

The previous cover sketch was an incorrect trapezoidal approximation. It assumed a constant axial thickness and treated 0.8 mm as a radial flat-land width. The user clarified that **0.8 mm is the height of the upper bevel**. That earlier interpretation is superseded.

The new revolved section retains the larger external bevel and adds the upper-surface bevel as a separate transition. The macro uses a 0.8 mm axial upper-bevel height. Its 1.3 mm radial run and 1.3 mm top-land width are provisional readings from the scaled side elevation, not user-supplied dimensions. The 7.1 mm section height includes the upper bevel.

These section stations are editable macro parameters. The top-land and bevel radial values must remain image-derived until the generated profile has been compared with the source drawing.

## What is deliberately not modelled

- Internal horn passage, throat flare, wall thickness or hidden front-case geometry.
- Magnet/motor internals and dome diaphragm, for which the current drawing does not provide sufficient section dimensions.
- Actual screw head, thread, counterbore or seat geometry.
- Terminal-tab geometry and unshown rear details.
- Adhesive layer, material properties, manufacturing tolerances or edge radii.

The front-case and rear-housing objects are analytic external surfaces, not filled solids. This preserves the external silhouette without implying unknown wall or interior geometry.

## FreeCAD artefact

Macro: [build_ft17h_component_assembly.FCMacro](freecad/build_ft17h_component_assembly.FCMacro)

The macro creates a single assembly document with separate component objects and an evidence spreadsheet. It checks that the flange, cover, phase-plug bullet and carrier each produce one valid solid, and checks the flange/cover bounding dimensions. It also asserts that the front-case and rear-housing references remain zero-thickness surfaces.

The assembly macro was syntax-checked outside FreeCAD. The current execution environment does not contain the FreeCAD Python module, so no FreeCAD recompute, shape-validity result, save/reopen result or visual conformance is claimed. Run it in FreeCAD 1.1.3 and save as `FT17H_Component_Assembly.FCStd`.

## Validation after execution

1. Confirm the macro completes without a PartDesign or OpenCASCADE error.
2. Confirm the flange sketch is fully constrained and the Pad is one valid solid.
3. Confirm the cover is one valid revolved solid with Ø65 × 7.1 mm bounding dimensions and a visible upper bevel.
4. Inspect the cover in side view against the original drawing, especially the main bevel, upper bevel and top-land transition.
5. Confirm the front-case and rear-housing objects are surfaces with no solids.
6. Inspect the separate phase-plug bodies and the two reference sketches; do not promote scaffold dimensions to physical measurements.
7. Save, close and reopen the FCStd; record persistence separately from dimensional correspondence.
8. Compare front and side projections with the original drawing. CAD validity and reconstruction validity remain separate outcomes.

## Method correction

The modelling task is now to construct component geometry from the orthogonal views, rather than continue expanding a reference-only specification. The FreeCAD Scripts skill informs the use of Sketcher, PartDesign Revolution/Pad and analytic surface objects; it does not substitute for drawing interpretation. Geometry that is not established by the source remains a visible, editable placeholder or an explicitly omitted interior.
