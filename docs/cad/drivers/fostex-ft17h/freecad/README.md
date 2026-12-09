# FT17H FreeCAD construction

## First construction macro

Run `build_ft17h_envelope.FCMacro` in the local FreeCAD GUI. It creates a document named `FT17H_External_Envelope_Proxy` and prompts for an output `.FCStd` path.

The macro currently creates:

1. A spreadsheet containing drawing-stated dimensions and separate raster-derived placeholders.
2. A revolved external axial-envelope proxy.
3. Four Ø4.5 mm outer mounting holes on the Ø76 mm PCD.
4. A separate sketch containing three construction-only inner fixing-centre markers at 120° spacing.

The inner markers are not drilled holes. Their approximate radius is 7.1 mm, digitised from the drawing raster; no inner hole diameter or slot shape is inferred.

## Important model boundary

The revolved profile is deliberately a **closed external-envelope proxy**. It closes to the axis at the front and rear and therefore fills unknown internal regions. It is useful for checking the external silhouette, flange proportions and outer mounting-hole placement, but it is not a faithful internal solid. Do not use its volume, mass, wall thickness, horn passage, acoustic response or manufacturing geometry as meaningful results.

Initial local execution has been reported by the user: the corrected macro runs and produces a closed shape reflecting the drawing's outer-case dimensions. The user then checked both `EnvelopeRevolution` and `OuterMountingHolePocket`: each object exists, has a non-null shape, and returns `True` from `Shape.isValid()`. This confirms valid shape representations for those two features. Outer-hole placement and through-cut, inner-marker display, orthographic comparison, and save/reopen persistence still require explicit local inspection. Treat the FCStd as an unvalidated construction artifact until those remaining checks pass.

## Parameter editing

The macro's parameter block is the current source of construction values. Edit the values near the top of the macro and rerun it to regenerate the document. The spreadsheet is an evidence/status ledger for the generated document; its cells are not yet expression-linked back to the sketch geometry. Do not edit the spreadsheet alone and expect the solid to update.

Drawing-stated parameters are grouped separately from raster-derived placeholders. The exact axial dimensions are preserved as inputs:

- 38.5 mm: flange rear face to rear-most face.
- 49.5 mm: raised horn-top reference plane to rear-most face.

The first raster-derived station set currently gives a 0.3 mm closure discrepancy. This is recorded in the spreadsheet and body metadata; it must be investigated against the source drawing rather than hidden by altering a drawing-stated dimension.

## First local validation checklist

- Open the macro in the intended FreeCAD version and run it.
- Confirm the Revolution feature is valid and produces the expected external silhouette.
- Confirm the outer Pocket is valid and all four holes pass through the flange.
- Confirm the outer holes lie on the Ø76 mm PCD and are Ø4.5 mm.
- Confirm the inner reference sketch contains exactly three construction markers at 120° spacing; verify no inner Pocket feature exists.
- Compare front and side orthographic views against the source drawing.
- Save, close and reopen the FCStd file; confirm feature tree, spreadsheet, labels and geometry persist.
- Record FreeCAD version, macro revision, FCStd artifact location, validity checks, visual comparison and any corrections in a dated continuation trace.

Do not mark CAD construction complete until the local validation checklist has been performed and recorded.
