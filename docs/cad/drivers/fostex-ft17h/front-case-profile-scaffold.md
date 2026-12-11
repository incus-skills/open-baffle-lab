# FT17H front-case axial profile scaffold

_Status: reference-only FreeCAD macro authored; execution and drawing-overlay inspection pending._

## Purpose and scope

This is the next component-oriented modelling step after the constrained flange baseline. It establishes a shared axial reference for the horn-incorporating front case without inventing an internal passage or closing unknown geometry.

The artefact is deliberately a **construction sketch**, not a solid or surface reconstruction. It places the current drawing-defined radial references and provisional horn-top station in one inspectable coordinate frame. A straight segment between two stations is included only to make the provisional external relationship visible; it is not an assertion that the stock horn has a straight conical profile.

## Coordinate frame

- Sketch local X is radial distance from the nominal acoustic/mechanical axis.
- Sketch local Y maps to global Z.
- Global Z=0 is the adopted flange front-face datum.
- Positive global Z points rearwards; the horn projects in negative Z.

## Parameters

| Parameter | Value | Status | Interpretation |
|---|---:|---|---|
| Flange outside diameter | 87 mm | Drawing-stated | External flange reference |
| Front horn/waveguide reference diameter | 65 mm | Drawing-stated | Not the throat diameter |
| Horn top reference plane | -7.7 mm | Raster-derived provisional | Axial station from existing side-view digitisation |
| Horn rim radius | 20.5 mm | Raster-derived provisional | Approximate midpoint of retained 20–21 mm range |
| Horn outer interpolation | Straight segment | Model display aid | Not a physical contour claim |
| Internal passage | Not modelled | Unresolved | No internal wall or passage boundary inferred |
| Wall thickness | Unresolved | Unresolved | No value supplied by the drawing |
| Stock tractrix conformity | Not asserted | Unresolved | No stock flare profile established |

The exact axial relation between the horn-top reference plane and rear-most face remains 49.5 mm. This scaffold does not alter that relation or use the raster-derived horn-top station to revise the drawing callout.

## FreeCAD artefact

Macro: [build_ft17h_front_case_profile_scaffold.FCMacro](freecad/build_ft17h_front_case_profile_scaffold.FCMacro)

The macro creates:
- an App::Part container for the front-case reference;
- a Sketcher construction sketch in the global XZ plane;
- axis and flange-front datum references;
- radial ticks for the drawing-stated Ø87 and Ø65 references;
- a provisional horn-top radial reference and straight construction interpolation;
- an evidence spreadsheet and object metadata.

It creates no solid, no shell, no pocket, no horn passage, no internal wall and no acoustic tractrix geometry. Spreadsheet entries annotate the macro inputs; they are not expression-linked live controls. Edit the macro parameter block and rerun to regenerate the sketch.

## Validation status

Authored only. It has not yet been executed in FreeCAD 1.1.3. Therefore no claim is made about successful recompute, Sketcher display, saved FCStd persistence or visual correspondence.

After execution, check:
1. the sketch appears in front view with radial X and axial Z orientation as documented;
2. the Ø87 and Ø65 radial references are correctly placed at Z=0;
3. the horn-top station remains visibly marked at the provisional Z value;
4. all geometry is construction geometry and no solid is created;
5. the document saves, closes and reopens with the sketch, spreadsheet and metadata intact;
6. the orthographic side view can be compared against the source drawing without fitting the straight interpolation as a physical contour.

## Next modelling step

Use this sketch as a datum and measurement-planning scaffold. Add external contour stations only when their source correspondence is sufficiently clear. Candidate future operations include a surface of revolution for the observed external skin or a constrained profile for a supported solid boundary. Neither is selected by this scaffold.

Keep the flange, horn-incorporating case, rear housing, cover ring, driver-to-horn joint and driver mechanism separately identifiable. Do not use this reference sketch to infer the cover-ring adhesive interface, fastener head seats, wall thickness or hidden horn passage.
