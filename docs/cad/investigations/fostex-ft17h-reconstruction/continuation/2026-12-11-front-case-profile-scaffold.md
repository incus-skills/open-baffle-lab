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

The macro is authored but has not been executed in FreeCAD 1.1.3. No recompute, visual overlay, save/reopen or dimensional-conformance result is claimed.

## Resume from

Run the macro in FreeCAD 1.1.3 and inspect its front/side view orientation, construction geometry, evidence spreadsheet and saved document persistence. Compare the radial datum stations with the source drawing, but do not tune the interpolation to imply a conical or tractrix stock profile. The next step after this scaffold is to identify which external contour stations can be promoted from provisional raster reads and which component boundaries need a separate view or physical observation.
