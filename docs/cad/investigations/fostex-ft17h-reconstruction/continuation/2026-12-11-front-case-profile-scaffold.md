# Continuation — FT17H front-case axial reference scaffold

_Date: 2026-12-11_  
_Branch: investigation/ft17h-front-case-profile-scaffold_  
_Task: move from the merged flange/drive registration baseline toward a component-oriented front-case model without filling unknown geometry._

## Starting position

PR #61 has been merged to main at 6a78f5720005bcf02210b891b5c81f4d1772b49d. The user accepted the current image-derived drive registration as sufficient for the next modelling stage; further image registration and physical metrology are not merge prerequisites.

The modelling strategy keeps the horn-incorporating front case distinct from the flange, rear housing, cover ring, three-screw joint and driver mechanism. It explicitly rejects filling unknown interiors and does not presume that the stock horn profile is tractrix.

## Work undertaken

Created a new FreeCAD macro, build_ft17h_front_case_profile_scaffold.FCMacro, and a corresponding component record.

The macro defines a reference-only Sketcher construction drawing in the global XZ plane:
- local sketch X represents radial distance from the nominal axis;
- local sketch Y maps to global Z;
- Z=0 is the adopted flange front-face datum;
- positive Z is rearwards.

It includes the drawing-stated Ø87 mm flange outside reference and Ø65 mm front horn/waveguide reference diameter. It also includes the existing raster-derived provisional horn-top station (-7.7 mm) and horn-rim radius (20.5 mm). A straight construction segment connects the Ø65 radial reference to the provisional rim station solely to expose their relationship in the sketch.

## Explicit boundary

The macro creates no solid, shell, internal passage, wall thickness, diaphragm clearance, tractrix flare or manufacturing geometry. The straight interpolation is not the asserted physical contour. It is a reference aid pending more detailed profile interpretation and comparison.

The spreadsheet and sketch metadata annotate the macro inputs; the spreadsheet is not expression-linked. Parameter changes require editing the macro block and rerunning it.

## Validation and limitations

The user ran the front-case reference macro in FreeCAD 1.1.3, saved the document, closed/reloaded it and confirmed that the blue dotted construction geometry persists. This verifies basic macro execution and document persistence, not dimensional conformance. The diagonal is now provisionally assigned to the external aluminium cover bevel based on comparison with the technical drawing; it is not the internal horn flare. The raised horn-mouth rim remains separate.

The user subsequently scaled the technical drawing and supplied cover measurements: Ø65 mm OD, Ø41.5 mm ID, 0.8 mm radial width for the flat annular land at the top of the bevel, and 7.1 mm overall thickness. The 7.1 mm value is provisionally interpreted as axial thickness, pending confirmation of its datum faces.

A separate macro, `build_ft17h_aluminium_cover_section.FCMacro`, and component record, `aluminium-cover-section.md`, have been added. The macro creates a provisional Sketcher half-section only. Its straight bevel interpolation, axial orientation and underside closure remain assumptions; no solid or manufacturing contour is asserted.

## Resume from

Run the aluminium cover section macro in FreeCAD 1.1.3. Compare the sketch directly with the scaled drawing, especially bevel direction, top-land location and the two faces spanning 7.1 mm. Report whether the assumed axial direction and profile orientation match the drawing. Keep the cover separate from the raised horn-mouth rim and front-case/horn passage. Do not create a revolution solid until the section interpretation is validated.
