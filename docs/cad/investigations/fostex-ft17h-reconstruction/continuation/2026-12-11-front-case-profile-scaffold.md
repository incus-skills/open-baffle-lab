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


## Tractrix horn first approximation — 2026-12-11

The user directed that the horn be specified from the mouth ID, throat ID and a 0.8 mm wall-thickness assumption, with a tractrix expansion used to estimate the depth. The overall/rear axial dimensions locate the mouth top.

The orthogonal plan view is provisionally interpreted as:
- mouth ID: 43.0 mm (raster-derived estimate; not a drawing callout);
- throat ID: 19.2 mm (raster-derived estimate; not a drawing callout).

For a circular tractrix with mouth radius R and local radius r, the axial distance rearwards from the mouth plane is:

`z(r) = R ln((R + sqrt(R² - r²))/r) - sqrt(R² - r²)`.

With R=21.5 mm and r=9.6 mm, the first-pass depth is 11.84 mm. The wall is generated as a 0.8 mm normal offset from the inner tractrix meridian. This is an idealised constant-normal-thickness approximation; neither the IDs nor tractrix conformity nor wall thickness is claimed as manufacturer-stated geometry.

The axial mouth datum is derived from the side-view dimensions: `Z_mouth = flange_thickness + 38.5 - 49.5`. With the current provisional 3.0 mm flange thickness, `Z_mouth=-8.0 mm`, and the tractrix throat plane is approximately `Z=+3.84 mm`. The mouth station therefore inherits the provisional flange-thickness status.

Updated `build_ft17h_component_assembly.FCMacro` to add a separate revolved tractrix horn-wall body and include it in the one-solid validity checks. Updated `component-assembly-reconstruction.md` with the geometric assumptions and calculation. The horn-to-case interface, throat termination, phase-plug clearance, and correspondence of the actual manufactured horn to a tractrix remain unresolved.

FreeCAD execution and visual overlay validation are still pending. Do not claim the macro recomputed successfully until the user runs it in FreeCAD 1.1.3. The next check is to inspect the new horn in side and plan views against the source drawing, especially the mouth lip, throat transition and relationship to the aluminium cover/front case.

## Throat boundary correction — 2026-12-11

The user clarified that the first concentric circle outside the phase plug in the plan view is the throat, approximately Ø16.9 mm. The previous Ø19.2 mm interpretation is superseded and must not be carried forward as a throat dimension. The phase-plug support ring is a separate structure below/behind the throat; it is not the throat boundary.

The assembly macro is updated to use throat ID 16.9 mm. With the retained provisional mouth ID Ø43.0 mm (R=21.5 mm), the circular tractrix equation gives a revised axial mouth-to-throat depth of approximately 14.33 mm. With the current derived mouth datum Z=-8.0 mm, the provisional throat plane is Z=+6.33 mm.

The mouth ID remains provisional. The support ring's exact axial position, dimensions and interface with the phase plug/horn remain unresolved. FreeCAD execution and visual overlay validation are pending.

## Flange-to-cover bevel relocation — 2026-12-11

The user clarified the bevel endpoints: it **starts at the outside diameter of the mounting flange and connects to the outside diameter of the aluminium cover, Ø65 mm**. The 0.8 mm value is the axial height of this transition. The feature belongs on the top of the flange, not on the aluminium cover.

Updated `build_ft17h_component_assembly.FCMacro` accordingly:
- Replaced the simple flange Pad with a revolved XZ section.
- The flange bevel starts at radius 43.5 mm (Ø87 flange OD) and terminates at radius 32.5 mm (Ø65 cover OD).
- The radial run is therefore 11.0 mm, derived from the two diameters; it supersedes the earlier provisional 1.3 mm radial-run estimate for this feature.
- The bevel axial height remains 0.8 mm, user-confirmed.
- Preserved the four drawing-stated Ø4.5 mm flange through-holes on the Ø76 mm PCD as a separate PartDesign Pocket.
- Removed the additional 0.8 mm bevel from the aluminium-cover section. The cover retains its distinct main external bevel; its top-land width remains raster-derived and provisional.

The flange's 3.0 mm axial thickness remains raster-derived. The section orientation and resulting mating relationship must be checked in FreeCAD against the source side elevation and component photographs. No FreeCAD execution or shape-validity result is claimed.

Also corrected the component reconstruction record's tractrix throat station: with Ø43.0 mm mouth ID and Ø16.9 mm throat ID, calculated depth is approximately 14.33 mm and the derived throat plane is Z=+6.33 mm when the mouth top is Z=-8.0 mm. Earlier 11.84 mm / Z=+3.84 mm values are superseded.


## Correction of flange shoulder geometry — 2026-12-11

The user identified that the previous bevel implementation was inverted and had unnecessarily reduced the flange's main OD. Inspection of the original orthogonal drawing confirmed the distinction: the Ø87 flange plate remains full diameter; the bevel is an annular sloping shoulder on the front face connecting the flange perimeter to the Ø65 aluminium-cover perimeter.

The previous flange section is superseded. The macro now:
- Retains the full Ø87 flange OD throughout the 3.0 mm provisional base-plate thickness.
- Forms the integral front-face shoulder from radius 43.5 mm at the flange perimeter to radius 32.5 mm at the cover perimeter.
- Uses the user-confirmed 0.8 mm axial height, with the shoulder's inner end forward of the flange face.
- Derives the 11.0 mm radial run from the two diameters.
- Shifts the aluminium cover forward by 0.8 mm so its Ø65 outer edge meets the inner end of the shoulder.
- Retains the four Ø4.5 mm through-holes on the Ø76 mm PCD.

The former tapered-flange interpretation must not be reused. The revised revolved section has been authored but not run in FreeCAD; shape validity, recompute, and visual alignment against the drawing remain pending.


## Restore throat diameter and phase-plug axial ordering — 2026-12-11

The user identified a regression in the current modelling result: the throat must remain **Ø16.9 mm**, and the phase plug must sit below/behind the throat. The older Ø19.2 mm / 11.84 mm passage above is historical only and is superseded by the Ø16.9 mm correction.

Inspection of the current assembly macro confirmed that `HORN_THROAT_ID` was already set to 16.9 mm; the regression was in the phase-plug axial placement. The bullet was being positioned from the horn-mouth datum, while the supports and carrier retained fixed Z positions that did not follow the calculated throat plane.

Updated `build_ft17h_component_assembly.FCMacro` to establish one calculated throat station and register the phase-plug components relative to it:

- Throat ID remains **Ø16.9 mm**; it is the first concentric boundary outside the phase plug in the front view.
- With the provisional Ø43.0 mm mouth ID and mouth datum Z=-8.0 mm, the circular-tractrix depth is approximately 14.33 mm and the throat plane is approximately Z=+6.33 mm.
- The bullet base is now placed 0.8 mm behind the throat plane (approximately Z=+7.13 mm) and its provisional profile extends further rearwards (+Z).
- The three supports and carrier are also placed behind the throat plane, using separate provisional offsets of 0.8 mm and 0.4 mm. These are generic scaffold placeholders, not measured seating dimensions.
- The macro evidence properties and spreadsheet now expose the throat station and phase-plug axial relationship.

The component reconstruction record now states the Ø16.9 mm throat and explicitly records the phase-plug ordering. The flange shoulder and aluminium-cover mating geometry were left unchanged.

FreeCAD execution and visual validation are still pending. In FreeCAD 1.1.3, inspect the assembly in side elevation first: verify that the bullet begins 0.8 mm behind the throat plane and extends rearwards, with the supports and carrier also behind that plane. Then inspect the plan view to confirm the throat remains the first concentric boundary outside the phase plug. No shape-validity or physical-conformance result is claimed by this edit.


## Bevel-side flange mounting counterbores — 2026-12-11

The user specified that all four flange mounting holes must pass through both the flange plate and its front-face bevel, with a counterbore entered from the bevel side. The counterbore must be driven by the screw-type definition, following the previously agreed fastener-first hole-definition policy.

Updated `build_ft17h_component_assembly.FCMacro`:
- Retained four drawing-defined Ø4.5 mm through-holes on the Ø76 mm PCD.
- Replaced the generic Pocket with a PartDesign Hole feature.
- Selected ISO metric M4 with a Counterbore head cut, allowing FreeCAD's ISO 4762 socket-head-cap-screw definition to supply the counterbore diameter and depth.
- Kept M4 as a provisional candidate only; it is not asserted to be the original FT17H fastener.
- Located the hole sketch on the bevel surface at the PCD radius (Z=-0.4 mm in the current shoulder profile), with the hole axes parallel to global Z. This makes the counterbores enter from the bevel/front side while the through-holes continue through the flange.

A dimensional conflict is explicitly exposed rather than hidden: the current 3.0 mm flange thickness is raster-derived and may be less than the ISO 4762 M4 counterbore depth. If so, the recess will break through the rear face and will not leave a counterbore seating floor. Inspect the computed HoleCutDepth and resulting shape in FreeCAD; do not truncate the standard depth or treat the provisional flange thickness as confirmed.

Documentation was updated to record the fastener definition, bevel-side entry, and thickness/seat validation requirement. The macro has not been run in FreeCAD; recompute and visual validation remain pending.

## Development workflow and assembly coverage audit — 2026-12-11

The development approach is corrected to support two complementary modes: agent-driven iteration against the live FreeCAD document through RPC/NEKA MCP, and macro-driven reproducible reconstruction. Live-document iteration is preferred for exploratory feature work and diagnosis; the macro becomes the reproducible build/regression artefact after the live change has been understood and validated. The workflow is recorded in docs/cad/investigations/fostex-ft17h-reconstruction/freecad-development-workflow.md.

The current macro was audited against the previously established component inventory. It does not yet represent the drive-unit body/envelope, nominal Ø16 voice-coil-gap reference, Ø22 dome/carrier registration indentation, dome/diaphragm component, or raised horn-mouth rim as a physical component. It does contain the phase-plug bullet, three supports and carrier, but these remain generic placeholders. The three driver-to-horn screw-centre markers are references only, not physical screw geometry or the four flange mounting holes. The front and rear cases remain external surfaces rather than complete components. The full coverage table is in component-assembly-reconstruction.md.

These omissions are not to be silently filled with guessed dimensions. Restore the missing registration references and component boundaries first; retain unresolved physical geometry as explicit placeholders or unmodelled inventory entries.

## Horn flare curvature question — 2026-12-11

The macro's current circular-tractrix implementation is not accepted as the final horn profile. The user has raised a specific concern that the generated expansion appears concave where a convex expansion may be required. This is a geometry-interpretation issue, not something to settle by retaining the label tractrix.

The current implementation samples the meridian from the mouth radius toward the throat radius using the tractrix axial-distance equation, then revolves a 0.8 mm normal-offset wall. The next iteration must compare the actual section curve against both orthogonal drawing views and relevant photographs, with the mouth and throat endpoints held fixed. Record which side of the meridian the curvature bows toward in the adopted XZ view, and distinguish this visual concavity/convexity from the direction of acoustic expansion (throat-to-mouth). If the source supports a convex flare instead, replace the curve with the appropriate profile rather than merely reversing the point order or the wall offset.

No change to the horn profile is made in this documentation update. The current profile remains a provisional candidate pending live-document section inspection and source comparison.


## Tractrix expansion and convexity regression checks — 2026-12-11

The user asked to ground the previously asserted acoustic-expansion requirement rather than treating the assertion as its own evidence. The acoustic basis is more specific than a generic claim that convexity makes a horn expand. In the classical tractrix-horn construction, the assumed wavefronts are spherical, have a constant radius equal to the tractrix mouth radius, and remain tangent to the horn wall. The tractrix is the contour generated by that construction. See Bjørn Kolbrek, “Horn Theory: An Introduction, Part 1,” sections “Curved Wave-Fronts” and “Tractrix Horn,” especially the tractrix equation and stated wavefront assumption: https://www.grc.com/acoustics/an-introduction-to-horn-theory.pdf (pp. 7–9; lines 355–381 and 408–415 in the accessible text).

The distinction is now explicit:

- **Acoustic/geometric expansion condition:** for an axisymmetric passage, the physical cross-sectional area is A(s)=πr(s)². It must increase from throat toward mouth for the passage to expand. This condition is independent of profile convexity; other horn profiles can expand without being tractrix.
- **Selected tractrix profile condition:** for the circular-tractrix branch used here, the meridian must have the correct convex orientation when represented as radius r versus axial distance s measured forward from throat toward mouth. In this coordinate convention, convexity means the sampled secant slopes Δr/Δs increase successively.
- **Tractrix wavefront construction:** a tangent drawn from a meridian point to the axis has constant length equal to the mouth radius. This is the geometric relation that corresponds to the classical constant-radius spherical-wavefront construction. The numerical tangent-length check is therefore more specific to tractrix identity than convexity alone.

For the current provisional dimensions (mouth ID Ø43.0 mm, throat ID Ø16.9 mm), the radii are 21.5 mm and 8.45 mm. The circular cross-sectional area ratio is approximately **6.474:1** (mouth/throat), and the calculated tractrix depth remains approximately **14.33 mm**. The 41-point meridian samples have increasing radius and area throat-to-mouth, increasing Δr/Δs secant slopes, and a numerically estimated tangent length within 0.035 mm of the 21.5 mm mouth radius (the macro tolerance is the greater of 0.05 mm or 0.5% of mouth radius).

Updated build_ft17h_component_assembly.FCMacro to fail if sampled axial stations reverse, radius or circular area fails to increase, the throat-to-mouth meridian ceases to be convex, or the numerically estimated tangent length departs from the mouth radius beyond tolerance. The macro records all three checks and the area ratio as horn properties, spreadsheet evidence and console diagnostics.

These are geometric regression checks on the generated inner meridian, not a full acoustic simulation. The constant-radius spherical wavefronts are a classical tractrix design assumption, not a guarantee of actual wavefront shape at all frequencies; Kolbrek notes that measured/theoretical behavior departs from the ideal at the mouth. The checks do not prove that the manufactured FT17H horn is a circular tractrix. The provisional IDs, wall thickness, mouth datum and correspondence to the physical unit remain unresolved. FreeCAD execution is still pending; the new checks have been added to the macro but have not yet been run in the user's live document.


## Motor interface clarification and accepted coil nominal — 2026-12-11

The user confirmed that the **Ø16 mm voice-coil nominal, with clearance, is the accepted interpretation**. The 25 mm retailer voice-coil value is incorrect for this unit/reconstruction and is rejected as a modelling input. This supersedes the earlier “16 mm candidate / 25 mm conflict” status in the initial registration work. The Ø16 mm nominal is now a construction reference; radial clearance remains a separate unresolved value. Do not infer the pole-piece OD, magnetic-gap boundary or winding/former envelope from the nominal alone.

The user also clarified the physical clamp and lead-out arrangement:

1. The circular phase-plug support ring provides the clamping force on the cardboard dome/voice-coil carrier surround when the three mounting screws are tightened.
2. The carrier surround sits in a locating recess in the front of the motor. The axial stack is horn throat/phase-plug support ring → cardboard carrier surround → motor-front recess.
3. The motor-front recess has non-annular relief sectors to permit the coil leads to exit toward the PCB/terminal board.
4. The case has a corresponding terminal-board cutout.

User-specified terminal interface dimensions:
- Cutout: **29.6 × 5.3 mm**.
- Horizontally centred.
- Cutout centreline: **22 mm from the rear datum**. This corrects and supersedes the earlier 19.3 mm value.

The assembly macro now records Ø16 mm as the accepted nominal voice-coil construction reference, the clearance as unresolved, and the terminal cutout dimensions/location in the evidence ledger. It does not treat the nominal circle as the pole-piece/gap boundary, and does not fabricate motor internal solids, recess dimensions, wire-relief angular positions, terminal-board thickness, or the cutout's face/orientation. The cutout location's conversion into the current Z frame is conditional on the drawing rear-face datum matching the user's “back” datum. FreeCAD execution, sketch/feature inspection, save/reopen and drawing/photo conformance checks remain pending; no live FreeCAD document was available in this session.

### Next modelling unit

Proceed with a distinct motor-front interface model containing:
- Ø16 mm nominal coil reference plus a separately parameterised radial clearance;
- the carrier locating recess and non-annular wire-breakout reliefs as provisional features with explicit unknown dimensions;
- the three-screw clamping interface, keeping the carrier and phase-plug support ring separate;
- a separate terminal board and a case cutout driven by 29.6 × 5.3 mm and the 22 mm rear-datum centreline;
- motor external envelope and axial depth constrained by the case, without conflating the Ø62.5 mm rear external feature with pole-piece diameter.

Before converting the terminal cutout reference into a case solid cut, confirm its plane/orientation and the exact rear datum correspondence. Before finalising motor geometry, resolve the motor external diameter, pole-piece diameter, recess seat dimensions and axial depth from the existing drawing/photos or direct measurement.


### Macro interface-ledger completion — 2026-12-11

The assembly macro's top-level assembly object and evidence spreadsheet now carry explicit properties for the user-confirmed carrier clamp stack and voice-coil lead breakout, in addition to the Ø16 mm nominal coil reference and terminal cutout parameters. These are interface/status records, not fabricated solids. The motor-front recess, local lead reliefs, PCB and terminal board remain distinct but not dimensionally modelled until their geometry is known.

Latest macro update: `dc8a1a7d341948edf58d65c2e8f4b809c73cc3ac`. Earlier macro/reference and documentation updates are on the same PR branch. This work has not been executed in FreeCAD; the only verified result here is that the repository files were updated and the expected parameter/status records are present.

## Integrated visual assembly correction — 2026-12-11

The user clarified the intended modelling strategy: preserve the already-developed horn, aluminium screw cover, phase plug and case together in one repeatable macro. The immediate deliverable is a close visual reconstruction of the photographed/drawn assembly, not a reference-only collection and not a dimensionally complete manufacturing model. Use explicit, editable placeholder dimensions for features that are visible but not yet dimensioned.

The 1.0 mm case-wall thickness was already established as the parameterisation placeholder. It is restored as the macro-level `CASE_WALL_THICKNESS` parameter and applied to both front and rear case shells. It is not represented as a measured manufactured thickness.

The assembly macro now builds:
- the mounting flange and its cover-mating shoulder;
- the separate aluminium screw cover with its own external bevel;
- the first-pass tractrix horn wall;
- the front case as a hollow cylindrical shell with the terminal-board opening;
- the rear housing as a hollow cylindrical/tapered shell;
- the phase-plug bullet, three radial supports and carrier ring;
- the separate terminal-board visual placeholder;
- construction references and the evidence spreadsheet.

The terminal opening is 29.6 × 5.3 mm, centred horizontally, with its centreline 22 mm from the rear datum. The lower-side (-Y) placement is a photo-based visual orientation placeholder. The terminal board is represented separately at the opening; its 1.0 mm thickness is only a visual placeholder. Both are intended to be inspectable and adjustable in FreeCAD, not treated as confirmed manufacturing dimensions.

The case shells and terminal board are now included in the macro's one-solid validity checks. This is a source-level macro update only: FreeCAD 1.1.3 execution, recompute, shape validity, visual alignment, cutout placement and save/reopen remain unverified. The macro must be run and inspected before calling the assembly geometrically valid.

Next modelling focus: improve the visible motor-front/carrier interface and the photographed lead-wire breakout as separate visual features, using provisional dimensions and retaining the Ø16 mm accepted voice-coil nominal with clearance represented independently. Do not block this visual work on unresolved motor internals; do not conflate the Ø62.5 mm rear external housing feature with pole-piece diameter.
