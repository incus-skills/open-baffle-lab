# FT17H component assembly reconstruction

_Status: component-oriented FreeCAD macro authored; FreeCAD execution and drawing-overlay validation pending._

## Source and coordinate frame

Primary drawing: the user's Library file `/fostex_FT17H/fostex_FT17H.png` (front plan and side elevation). The model uses the established frame: X/Y are the front-view plane, Z=0 is the flange front face, +Z points rearwards, and the horn/cover projects into negative Z.

The two orthogonal views are interpreted together. The front view constrains concentric diameters and fixing patterns; the side elevation constrains axial stations, shoulders and external bevels. Photograph evidence is used for the phase-plug topology and the separate driver-to-horn screw pattern. The drawing-stated 49.5 mm overall depth and 38.5 mm rear depth are both retained. Together with the provisional 3.0 mm flange thickness, these locate the horn-mouth top at Z=-8.0 mm relative to the flange front-face datum: Z = 3.0 + 38.5 - 49.5. The axial station therefore inherits the provisional status of flange thickness.

## Components generated

| Component | FreeCAD representation | Evidence / boundary |
|---|---|---|
| Mounting flange | PartDesign Body, revolved XZ section and PartDesign Hole feature | Ø87 OD and 4 × Ø4.5 through-holes on Ø76 PCD are drawing-stated. The holes use a bevel-side ISO 4762 M4 socket-head-cap-screw counterbore definition in PartDesign Hole; M4 remains a provisional candidate, not an identified original fastener. The 3.0 mm plate thickness is raster-derived and may be insufficient to retain the standard counterbore floor. The plate retains Ø87 OD throughout. An integral annular shoulder on its front face slopes from Ø87 at the flange perimeter to Ø65 at the cover OD over 0.8 mm axial height; radial run 11.0 mm is derived from the two diameters. |
| Aluminium cover | Separate PartDesign Body and 360° Revolution | Ø65 OD, Ø41.5 ID and 7.1 mm axial section height are user-scaled measurements. Its own main external bevel is retained; the additional 0.8 mm bevel is not part of this component. |
| Tractrix horn passage | Separate PartDesign Body and 360° Revolution | Mouth ID Ø43.0 mm remains a provisional raster-derived reading. Throat ID is approximately Ø16.9 mm, identified by the user as the first concentric circle outside the phase plug in the front view. Circular tractrix expansion gives approximately 14.33 mm axial depth. A 0.8 mm normal-offset wall is a user-specified first-pass assumption. Not asserted as the manufacturer's actual flare. |
| Front case / horn-incorporating case | External cylindrical reference surface | Radius 30.0 mm and Z stations 3.0–23.5 mm are raster-derived. Zero-thickness external surface only; horn passage is now represented separately as a provisional solid. |
| Rear housing | Separate external cylindrical and tapered reference surfaces | Ø62.5 and 38.5 mm rear depth are drawing-stated. Intermediate station and rear-cap radius are raster-derived. No internal motor or chamber is represented. |
| Phase-plug bullet | Separate PartDesign Revolution | Bullet topology is photograph-observed; profile values remain generic model-scaffold placeholders. Its base is placed 0.8 mm behind the throat plane and its profile extends rearwards (+Z); this axial offset is a scaffold placeholder. |
| Phase-plug supports | Three separate rectangular solids in a grouped Part feature | Three supports are photograph-observed; dimensions and phase remain scaffold placeholders. They are positioned behind the throat plane. |
| Phase-plug carrier | Separate PartDesign annular Pad | Ring topology is photograph-observed; dimensions and axial offset behind the throat remain scaffold placeholders. |
| Central front-view features | Separate construction-only reference sketch | Three features and 120° spacing are drawing-visible; approximately 7.1 mm radius is raster-derived. Exact slot/hole geometry and diameter remain unresolved. |
| Driver-to-horn screw positions | Separate construction-only reference sketch | Three positions cross-identified in photographs; 24.7 mm pattern radius is image-registration provisional. This is distinct from both the central three-feature pattern and the four flange mounting holes. |
| Raised horn-mouth rim | Separate construction reference circle | Radius 21.5 mm follows the provisional Ø43.0 mm mouth ID; Z=-8.0 mm follows the overall/rear depth relation and provisional flange thickness. It remains separate from the aluminium cover. |

## Flange-to-cover bevel correction

The user clarified the location and endpoints of the additional 0.8 mm bevel: it starts at the **Ø87 mm outside diameter of the mounting flange** and connects to the **Ø65 mm outside diameter of the aluminium cover**. It belongs on the top of the flange at the cover-mating transition, not on the aluminium cover.

The first implementation was wrong: it used the sloping segment as the flange's outer boundary, reducing the flange OD across the axial section, and its slope was inverted. That implementation is superseded.

The corrected macro retains a full Ø87 mm flange plate throughout its 3.0 mm provisional thickness. It adds the bevel as an integral annular shoulder on the front face: the shoulder runs from the flange perimeter at radius 43.5 mm to the cover perimeter at radius 32.5 mm, with the inner end 0.8 mm forward of the flange face. The 11.0 mm radial run is derived from the two diameters. The cover is positioned so its Ø65 mm outer edge meets the inner end of this shoulder. The aluminium cover no longer carries the extra short bevel; its own main external contour remains distinct.

The side elevation supports this orientation: the flange remains full-width, while the sloping transition is confined to the annular front-face region between the Ø87 flange perimeter and Ø65 cover edge. The flange thickness (3.0 mm) and some cover section stations remain provisional. FreeCAD execution and visual overlay comparison are still required; the corrected profile has not yet been recomputed in FreeCAD.

## First-pass tractrix horn geometry

The horn passage is now represented as a separate revolved wall rather than left entirely unmodelled. The front-view concentric boundaries are provisionally interpreted as Ø43.0 mm mouth ID and approximately Ø16.9 mm throat ID. The user identifies the first concentric circle outside the phase plug as the throat; this is an approximate view-derived dimension, not a labelled drawing callout. They must be checked against the two views and the photographs before being treated as measured values.

For a circular tractrix with mouth radius `R` and local radius `r`, the axial distance measured rearwards from the mouth plane is:

`z(r) = R ln((R + sqrt(R² - r²))/r) - sqrt(R² - r²)`

Using `R=21.5 mm` and `r=8.45 mm` gives a revised first-pass throat depth of approximately **14.33 mm**. With the mouth top located at `Z=-8.0 mm`, the throat plane is approximately `Z=+6.33 mm` relative to the flange front-face datum. The mouth top location uses the 49.5 mm overall depth, 38.5 mm rear depth and provisional 3.0 mm flange thickness.

The phase plug is positioned below/behind the throat, not used to define the throat diameter. The macro places the bullet base 0.8 mm behind the calculated throat plane (approximately Z=+6.33 mm), at approximately Z=+7.13 mm, and extends its provisional profile rearwards (+Z). The three supports and carrier are also placed behind the throat plane using separate provisional axial offsets (0.8 mm and 0.4 mm respectively). These offsets are scaffold placements only: their exact seating, dimensions and interfaces remain unresolved. The throat remains Ø16.9 mm, measured to the first concentric boundary outside the phase plug in the plan view. The outer horn wall is generated by offsetting the sampled inner tractrix profile by **0.8 mm along its local meridian normal**. This is a constant-normal-thickness geometric approximation, not a wall dimension found in the drawing. The current model does not yet establish the horn's attachment to the front case, throat termination, phase-plug clearance, lip details or whether the physical flare is truly tractrix.

## Flange mounting-hole and fastener definition\n\nThe four mounting-hole centres remain drawing-defined: 4 × Ø4.5 mm on the Ø76 mm PCD. They are modelled with a PartDesign Hole feature rather than a generic Pocket. The hole profile is placed at the bevel surface at the PCD radius (Z=-0.4 mm in the current shoulder geometry), so the counterbore opens on the bevel/front side; the hole axes remain parallel to the global Z axis.\n\nThe selected cut definition is ISO metric M4 with a Counterbore head cut, which uses FreeCAD's ISO 4762 socket-head-cap-screw counterbore dimensions. The M4 socket-head cap screw is only the provisional candidate agreed for driving the hole definition; it is not evidence of the original FT17H screw identity. The Ø4.5 mm through-hole is retained from the drawing rather than replaced by a threaded/tap-drill hole.\n\nThe flange thickness is currently 3.0 mm and raster-derived. Check the Hole feature's computed counterbore depth and resulting shape: if the standard counterbore breaks through the rear face, the model has exposed a conflict between the provisional flange thickness and the selected fastener definition. Do not silently shorten the standard counterbore or promote the provisional flange thickness to confirmed. The actual fastener and seating geometry require source/physical confirmation.\n\n## What is deliberately not modelled

- Hidden front-case geometry, throat termination, phase-plug clearance or the horn-to-case joint.
- Magnet/motor internals and dome diaphragm, for which the current drawing does not provide sufficient section dimensions.
- Original fastener identity and physical seat correspondence remain unverified. The current M4 / ISO 4762 counterbore is a screw-definition-driven provisional model; compare its computed depth with the flange thickness before treating the recess as a usable seat.
- Terminal-tab geometry and unshown rear details.
- Adhesive layer, material properties, manufacturing tolerances or edge radii.

The front-case and rear-housing objects are analytic external surfaces, not filled solids. This preserves the external silhouette without implying unknown wall or interior geometry.

## FreeCAD artefact

Macro: [build_ft17h_component_assembly.FCMacro](freecad/build_ft17h_component_assembly.FCMacro)

The macro creates a single assembly document with separate component objects and an evidence spreadsheet. It checks that the flange, cover, phase-plug bullet and carrier each produce one valid solid, and checks the flange/cover bounding dimensions. It also asserts that the front-case and rear-housing references remain zero-thickness surfaces.

The assembly macro has been updated to generate the first-pass tractrix horn wall and to include it in the one-solid validity checks. The current execution environment does not contain the FreeCAD Python module, so no FreeCAD recompute, shape-validity result, save/reopen result or visual conformance is claimed. Run it in FreeCAD 1.1.3 and save as `FT17H_Component_Assembly.FCStd`.

## Validation after execution

1. Confirm the macro completes without a PartDesign or OpenCASCADE error.
2. Confirm the flange sketch is fully constrained and the Pad is one valid solid.
3. Confirm the cover is one valid revolved solid with Ø65 × 7.1 mm bounding dimensions and a visible upper bevel.
4. Confirm the tractrix horn is one valid revolved solid, inspect the Ø43.0 mm mouth and Ø16.9 mm throat openings, and compare the inner and outer profiles against both drawing views.
4. Inspect the cover in side view against the original drawing, especially the main bevel, upper bevel and top-land transition.
5. Confirm the front-case and rear-housing objects are surfaces with no solids.
6. Inspect the phase-plug bullet beginning at the throat plane and the supports/carrier behind it; verify this axial ordering in side view. Inspect the two reference sketches and do not promote scaffold dimensions to physical measurements.
7. Save, close and reopen the FCStd; record persistence separately from dimensional correspondence.
8. Compare front and side projections with the original drawing. CAD validity and reconstruction validity remain separate outcomes.

## Method correction

The modelling task is now to construct component geometry from the orthogonal views, rather than continue expanding a reference-only specification. The FreeCAD Scripts skill informs the use of Sketcher, PartDesign Revolution/Pad and analytic surface objects; it does not substitute for drawing interpretation. Geometry that is not established by the source remains a visible, editable placeholder or an explicitly omitted interior.
