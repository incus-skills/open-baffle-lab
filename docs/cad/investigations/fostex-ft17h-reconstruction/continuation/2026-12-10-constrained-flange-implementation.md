# Continuation — FT17H constrained mounting-flange implementation

_Date: 2026-12-10_  
_Branch: `investigation/ft17h-constrained-mounting-flange`  
_Task: first evidence-led, component-oriented native FreeCAD model._

## Starting point

The agreed FT17H strategy selects FreeCAD operations per physical feature and source evidence. The first implementation target is the mounting flange; the horn/cage and internal geometry remain deferred.

The original technical drawing was recovered from the user's Library and inspected directly:

- `/fostex_FT17H/fostex_FT17H.png`
- 1385 × 583 px
- Front view and side elevation.

The image remains in the user's Library and has not been copied into the repository.

## Drawing interpretation

Drawing-stated flange plan inputs:

- outside diameter: 87 mm;
- four outer holes: Ø4.5 mm;
- outer pitch-circle diameter: 76 mm.

The four holes are diagonally arranged. With the drawing centre as origin, the angular positions are 45°, 135°, 225° and 315°. Their calculated coordinates are (±26.8700577, ±26.8700577) mm.

The three inner fixing features remain separate. Their count and nominal 120° relationship are visible, but their actual shape and dimensions are not called out. They are excluded from the flange sketch.

Coordinate convention retained from the drawing interpretation:

- flange front face is the sketch plane and Z=0;
- positive Z points rearwards;
- origin is the central axis;
- +X right and +Y up in the front view.

The flange thickness is not drawing-stated. The prior raster interpretation gives approximately 3.0 mm; this is retained only as a provisional Pad length, not promoted to a dimensioned fact.

## Implementation authored

Added `build_ft17h_mounting_flange.FCMacro` as a separate macro. It does not modify the earlier `build_ft17h_envelope.FCMacro` workflow experiment.

The new macro uses:

- a PartDesign Body;
- a native Sketcher sketch;
- the Ø87 outer circle;
- a Ø76 construction pitch circle;
- four Ø4.5 circles at calculated coordinates;
- dimensional constraints for each circle's centre and radius;
- a PartDesign Pad with a 3.0 mm raster-derived provisional length.

The macro includes checks for full constraint state, non-null/valid shape, one-solid topology, bounding-box dimensions and analytical volume correspondence. It creates an evidence ledger and requests an explicit FCStd save path when run in the FreeCAD GUI.

No inner fixing features or other FT17H components are modelled.

## Repository integration correction

During this continuation, the merged PR #58 was checked against the live `main` tree. Although PR #58 is recorded as merged, its CAD workspace files were absent from the current `main` tree; the root README's CAD navigation target was consequently missing.

This branch restores the 21 CAD methodology, FT17H reconstruction, FreeCAD experiment and image-registration skill files from the exact PR #58 merge commit tree, while retaining the later `main` state as its base. This is a repository integration repair, not a change to the earlier modelling decision.

## Current validation state

The macro has been authored but has **not** been executed in FreeCAD in this continuation. Static source review is not FreeCAD execution validation.

No claims are made yet about:

- Sketcher solver success in FreeCAD 1.1.3;
- Pad recompute or shape validity;
- actual hole topology;
- save/reopen persistence;
- dimensional correspondence beyond the source-driven inputs;
- physical flange thickness or conformance.

## Next action

Run the new macro in FreeCAD 1.1.3. Inspect the Sketcher constraint state, Pad result, four through-holes, bounding box and volume check. Save the FCStd to an explicit path and perform a separate close/reopen check. Then compare the front orthographic projection with the source drawing and record CAD validity separately from reconstruction correspondence.

Do not add the inner fixing features, horn/cage, rear housing or internal geometry until their source evidence has been reviewed.
