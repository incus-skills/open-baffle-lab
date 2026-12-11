# FT17H aluminium cover section

_Status: parameterised FreeCAD section macro authored; execution and drawing-overlay validation pending._

## Purpose

Represent the brushed-aluminium cover ring as a component distinct from the horn-incorporating front case, raised horn-mouth rim, three-screw joint and driver assembly. The section is intended to make the visible external bevel inspectable while preserving uncertainty in the unobserved underside and edge treatments.

## User-scaled drawing measurements

| Parameter | Value | Status / interpretation |
|---|---:|---|
| Outside diameter | 65 mm | User-scaled technical drawing measurement |
| Inside diameter | 41.5 mm | User-scaled technical drawing measurement |
| Radial span | 11.75 mm | Derived: (65 − 41.5) / 2 |
| Flat annular land at top of bevel | 0.8 mm | User-confirmed radial width |
| Overall thickness | 7.1 mm | User-scaled measurement; axial interpretation is provisional |

Radii are 32.5 mm OD and 20.75 mm ID. The outer radius at the inner edge of the 0.8 mm top land is 31.7 mm.

The earlier repository placeholder of Ø44 mm ID is superseded for this drawing-scaled cover measurement by Ø41.5 mm. Retain the old value only in historical evidence where needed; do not use it as the current model input.

## Section interpretation and limits

The macro adopts a provisional axial section convention: the 7.1 mm overall thickness is placed along global Z, with the top land at Z=0 and the opposite face at Z=+7.1 mm. This is an explicit modelling assumption pending confirmation of the drawing's two thickness datum faces.

The provisional outer bevel is a straight interpolation from the maximum OD at the opposite face to the outer edge of the top land. The top annular face spans from that land edge to the measured ID. The underside and inner cylindrical boundary close the sketch as simple reference edges. These are not validated manufacturing contours.

No corner radii, undercuts, adhesive layer, fastener seats, hidden recesses or material wall details are inferred. No solid or revolution is created. The raised horn-mouth rim remains a separate feature and must not be merged into this cover section.

## FreeCAD artefact

Macro: [build_ft17h_aluminium_cover_section.FCMacro](freecad/build_ft17h_aluminium_cover_section.FCMacro)

The macro creates:
- an App::Part component container;
- a radial/axial Sketcher half-section using the shared XZ coordinate convention;
- a measurement/evidence spreadsheet;
- sketch metadata recording assumptions and model boundaries.

The sketch geometry is intentionally not fully constrained. It is regenerated from the macro parameter block; the spreadsheet is descriptive and is not expression-linked.

## Validation still required

Run in FreeCAD 1.1.3 and inspect:
1. the 65 mm OD, 41.5 mm ID, 0.8 mm radial land and 7.1 mm axial provisional span;
2. the bevel direction and correspondence to the scaled technical drawing;
3. whether the top land is on the correct axial face;
4. whether the measured 7.1 mm spans the two faces currently assumed;
5. whether the underside closure is merely a placeholder or can be refined from another view.

Do not promote the bevel or axial orientation to drawing-confirmed geometry until the overlay comparison supports it. Do not create a revolved solid until the complete section and component boundaries are sufficiently evidenced.
