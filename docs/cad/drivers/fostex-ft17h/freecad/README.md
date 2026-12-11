# FT17H FreeCAD construction

## Preserved workflow experiment

`build_ft17h_envelope.FCMacro` is the source for the initial macro-to-FreeCAD workflow experiment. The user proposed the revolved profile specifically to test macro generation through to a FreeCAD 3D representation. This experiment is not the adopted definitive modelling strategy for the stock FT17H.

The macro creates:

1. A spreadsheet containing drawing-stated dimensions and separate raster-derived placeholders.
2. A revolved external axial-envelope proxy.
3. Four Ø4.5 mm outer mounting holes on the Ø76 mm PCD.
4. A separate sketch containing three construction-only inner fixing-centre markers at 120° spacing.

The inner markers are not drilled holes. Their approximate radius is 7.1 mm, digitised from the drawing raster; no inner hole diameter or slot shape is inferred.

## Execution and observed validity

The user executed the macro in FreeCAD 1.1.3, generated and supplied an FCStd document, and reported the following console checks:

```text
EnvelopeRevolution exists: True valid: True null: False
OuterMountingHolePocket exists: True valid: True null: False
```

This confirms that both named objects existed and exposed non-null shapes reported valid by FreeCAD's `Shape.isValid()` check in the user's document.

This is a limited CAD-validity observation. It does not establish dimensional fidelity, correct through-cut/placement of every outer hole, correspondence of all silhouette stations, or physical reconstruction validity. The supplied FCStd is the generated document instance; the macro remains the construction source for this experiment.

The macro's revolved profile closes to the axis and fills unknown internal regions. It is useful for testing the external-envelope workflow, but it is not a faithful internal solid. Do not use its volume, mass, wall thickness, horn passage, acoustic response or manufacturing geometry as meaningful results.

The supplied FCStd establishes that a document was generated and saved for transfer. A separate close-and-reopen persistence check has not been recorded here. Do not infer that save/reopen validation has been completed.

## Parameter editing

The macro's parameter block is the current source of construction values. Edit the values near the top of the macro and rerun it to regenerate the document. The spreadsheet is an evidence/status ledger for the generated document; its cells are not yet expression-linked back to the sketch geometry. Do not edit the spreadsheet alone and expect the solid to update.

Drawing-stated parameters are grouped separately from raster-derived placeholders. The exact axial dimensions are preserved as inputs:

- 38.5 mm: flange rear face to rear-most face.
- 49.5 mm: raised horn-top reference plane to rear-most face.

The first raster-derived station set currently gives a 0.3 mm closure discrepancy. This is recorded in the spreadsheet and body metadata; it must be investigated against the source drawing rather than hidden by altering a drawing-stated dimension.

## Current modelling direction

The next FT17H reconstruction is to be evidence-led and component-oriented. FreeCAD operations should be selected per feature according to its geometry and source evidence. The external `freecad-scripts` skill made additional affordances visible (including constrained Sketcher geometry, Part curves/surfaces, lofting, BSplines and topology inspection), but its generic examples are not automatically validated project procedures.

The agreed first implementation target is the mounting flange, using constrained native FreeCAD features. The horn-incorporating case/rolled cage, rear housing, cover ring, driver-to-horn joint and driver mechanism should be considered separately where the physical evidence supports distinct representations. The rolled cage method remains open; no tractrix profile is presumed.

See [FT17H modelling strategy](../../investigations/fostex-ft17h-reconstruction/MODELLING-STRATEGY.md) and the [2026-12-10 continuation trace](../../investigations/fostex-ft17h-reconstruction/continuation/2026-12-10-freecad-approach-reassessment.md).

## Remaining validation of this experiment

If this proxy is revisited, the following checks remain useful:

- Confirm the outer Pocket produces four Ø4.5 mm through-holes on the Ø76 mm PCD.
- Confirm the inner reference sketch contains exactly three construction markers at 120° spacing; verify no inner Pocket feature exists.
- Compare front and side orthographic views against the source drawing.
- Close and reopen the FCStd; confirm the feature tree, spreadsheet, labels and geometry persist.
- Record FreeCAD version, macro revision/hash, FCStd artifact identity, validity checks, visual comparison and any corrections in a dated continuation trace.

These checks complete the evaluation of the experiment; they do not determine the definitive component-oriented modelling method.


## First constrained flange implementation

The component-oriented follow-on is now represented by `build_ft17h_mounting_flange.FCMacro`. It creates a flange-only PartDesign Body from a native, dimension-constrained Sketcher profile containing the Ø87 outer boundary, Ø76 construction pitch circle and four Ø4.5 holes at the calculated diagonal positions.

The macro uses 3.0 mm as a **raster-derived provisional Pad length**, not a drawing-stated thickness. The three inner fixing features are deliberately excluded. The macro contains CAD checks and opens an explicit Save As dialog, but it has not yet been executed in FreeCAD. See [the flange reconstruction record](../mounting-flange-reconstruction.md) and [the 2026-12-10 implementation trace](../../investigations/fostex-ft17h-reconstruction/continuation/2026-12-10-constrained-flange-implementation.md).
