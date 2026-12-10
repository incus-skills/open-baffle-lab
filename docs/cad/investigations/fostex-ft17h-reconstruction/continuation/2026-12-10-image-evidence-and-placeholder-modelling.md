# Continuation — FT17H image evidence and placeholder-led component reconstruction

_Date: 2026-12-10_  
_Branch: `investigation/ft17h-constrained-mounting-flange`_  
_Task: reconcile the drawing, assembly photograph and isolated phase-plug photograph; update the measurement-led parametric reconstruction.

## Starting position

The constrained flange macro has been executed by the user in FreeCAD 1.1.3. The user supplied console observations establishing that the Body, Sketcher sketch, Pad and evidence spreadsheet exist; the sketch is fully constrained; the Pad is valid, non-null and one solid; and its volume matches the analytical volume for the macro's Ø87 mm plate, four Ø4.5 mm through-holes and 3.0 mm pad. The user saved and closed the document. These are CAD construction observations, not physical dimensional conformance. A bounding-box extrema anomaly was observed in FreeCAD output; repeated REPL introspection was deliberately stopped because it was not providing independent evidence.

The branch remains PR #61, open, draft and mergeable against main at the time of this trace. The repository changes in this continuation remain on that branch; they are not merged.

## New evidence considered

The user identified and supplied the following Library sources:

- `/fostex_FT17H/fostex_FT17H.png`: original 1385 × 583 technical drawing.
- `/fostex_FT17H/fostex_ft17h-ldsound.ru-1.jpg`: close front photograph of the assembled drive/horn unit, with oblique perspective and registration landmarks.
- `/fostex_FT17H/fostex_ft17h-phase-plug.jpg`: isolated photograph of the phase plug.

The images remain in the user's Library and are not committed to the repository. Clean-clone reproducibility therefore still depends on external source availability.

### Assembly and cover

The assembled photograph exposes the flange circumference, four outer mounting locations, aluminium cover boundaries, raised horn-mouth rim, dark internal passage and central phase-plug assembly. The cover is a separate component from the horn mouth: the horn-mouth rim stands proud of the upper surface of the bevelled aluminium cover.

The user supplied cover dimensions of Ø44 mm inner diameter and Ø65 mm outer diameter, and a combined cover-plus-flange axial thickness of 11.5 mm. The drawing's labelled dimensions and the photograph should be used to register the cover; do not mistake the cover's Ø44 mm inner boundary for the acoustic horn mouth.

A rough side-elevation pixel-ratio interpretation suggests a flange thickness near 4 mm when combined with the 11.5 mm physical stack. This remains a drawing-scale-derived provisional estimate, not a dimensioned value or a verified physical measurement. The axial endpoints must be checked against the actual cover contact and upper surfaces before updating the flange Pad.

The user confirms the four outer mounting holes are counterbored, with non-tapered screw heads. The drawing defines the Ø4.5 mm through holes. The photograph can support provisional counterbore geometry, but counterbore diameter and depth have not yet been quantitatively registered. Do not infer a screw standard from the recess.

### Acoustic geometry and tractrix hypothesis

Earlier raster readings of a 16.8 mm phase-plug boundary, 19.2 mm throat boundary and 43.0 mm 'mouth' were preliminary and are not accepted as established dimensions. In particular, the approximately 43 mm circle may correspond to the cover's Ø44 mm inner boundary, not the acoustic mouth. The raised horn-mouth lip must be identified separately.

A circular tractrix calculation using assumed mouth diameter 43.0 mm and throat-envelope diameter 19.2 mm gives a conditional mathematical depth of approximately 11.8 mm. This is not a validated FT17H depth because the selected boundaries are not yet established. The prior area-equivalent-annulus calculation is not a valid substitute for the outer-wall geometry and is withdrawn as a horn-depth estimate.

The phase plug forms the inner boundary of an annular passage, but the outer horn wall and phase-plug contour must be reconstructed independently. The isolated phase-plug photograph additionally reveals the bullet, three supporting arms and an outer carrier/ring. These should be separately identifiable model features; their dimensions may remain estimated or unresolved.

## Modelling principle reaffirmed

An identifiable feature with estimated values is still valuable in a parametric model. Do not omit a feature merely because its dimensions are not yet measured. Represent it with editable provisional parameters, preserve provenance/status/uncertainty and dependencies, and use it to expose the next measurement requirements.

A provisional feature is not a claim that its geometry is correct. Dependent geometry inherits the uncertainty of its inputs. The model and its measurement register should evolve together.

Minimum parameter statuses for this work:
- drawing-stated;
- physically observed or user-measured;
- image-estimated / registered;
- calculated / derived;
- provisional model placeholder;
- unresolved.

## Current component decomposition

Keep these entities distinct where the evidence supports them:

1. Mounting flange, including four Ø4.5 mm through-holes and provisional cylindrical counterbores.
2. Bevelled aluminium cover, Ø65 mm OD and Ø44 mm ID, with its axial profile estimated independently.
3. Horn-incorporating case and raised horn-mouth rim.
4. Horn internal wall and annular acoustic passage.
5. Phase-plug bullet.
6. Three phase-plug supporting arms.
7. Phase-plug carrier/ring.
8. Three-screw driver-to-horn joint.
9. Driver mechanism and diaphragm.

The outer cover is not the acoustic mouth, and the cover is not the fastening mechanism. The phase-plug supports are not to be collapsed into the bullet.

## Registration approach

Use the flange plane as the primary reference plane for the oblique assembly photograph. Candidate landmarks include the Ø87 flange perimeter and four outer hole centres. Register the cover's Ø65/Ø44 circular boundaries separately. Because the cover, raised mouth, recessed throat and phase plug occupy different axial planes, a single planar homography cannot remove parallax from all of them. Use the drawing for orthographic/axial constraints and the photograph for feature correspondence; report residuals and uncertainty for each registered feature.

The isolated phase-plug photograph is a second visual source, not an independently dimensioned source. Use its carrier and support landmarks to identify topology and relative relationships; do not assign physical dimensions until scale and perspective are defensible.

## FreeCAD direction

Continue with a component-oriented parametric model. First create a separate phase-plug assembly with editable placeholder parameters for the bullet profile, support count/phase/spacing/cross-section and carrier dimensions. Keep the bullet, supports and carrier independently identifiable. Position the assembly provisionally relative to the throat. Create the annular passage as derived geometry from the phase-plug boundary and horn-wall boundary.

Keep the tractrix as a separate alternative/hypothesis, not as the stock horn's asserted manufacturing profile. Do not modify the flange thickness Pad from 3.0 mm until the cover/bevel axial surfaces and the 11.5 mm stack datum are reconciled.

## Measurement-list consequences

The model should now expose, at minimum:
- flange physical thickness and its exact measurement datums;
- cover axial thickness/profile, bevel radial run and bevel rise;
- counterbore diameter and depth (four locations, with repeatability/perspective uncertainty);
- acoustic mouth inner/outer boundaries and axial plane;
- horn throat outer boundary and axial plane;
- phase-plug bullet maximum diameter, axial length and contour;
- support count, angular phase, spacing, cross-section and axial placement;
- carrier inner/outer diameters and axial position;
- annular throat clearance and its variation along the passage.

Prioritise non-invasive measurements and image registration. Do not disassemble the physical unit until the model-led gap analysis shows which decision-relevant parameters cannot be obtained otherwise.

## Parametric scaffold authored

A new macro, [`build_ft17h_phase_plug_placeholders.FCMacro`](../../drivers/fostex-ft17h/freecad/build_ft17h_phase_plug_placeholders.FCMacro), has been added. It creates separate PartDesign Bodies for the bullet, three-support spider and carrier/ring, using generic scaffold-only dimensions. It adds evidence properties and a parameter spreadsheet. The macro constants drive the generated features; the spreadsheet is annotation only, not a live expression system. The geometry is not a physical estimate and has not yet been executed in FreeCAD 1.1.3. See [the phase-plug placeholder model record](../../drivers/fostex-ft17h/phase-plug-placeholder-model.md).

## User execution feedback

The phase-plug placeholder macro has been run by the user. It generates a good first approximation of the phase plug, supporting ring and arms. The feature decomposition is therefore useful as the first editable geometry. This does not validate the scaffold dimensions against the physical unit. The next work should compare the generated view with the isolated phase-plug photograph and the installed-unit photograph, identify specific profile/placement discrepancies and update only the affected parameters while retaining their evidence status.

## Actions performed in this continuation

- Reconciled the current interpretation of the technical drawing, assembled photograph and isolated phase-plug photograph.
- Corrected the earlier mistaken identification of the approximately 43 mm circle as the acoustic horn mouth; it may be the cover's Ø44 mm inner boundary.
- Preserved the tractrix calculation only as a conditional result based on unconfirmed input boundaries.
- Formalised the user's placeholder-first modelling principle and its link to a generated measurement list.
- Updated the investigation state, model-input inventory, measurement plan, continuation index, driver record, PROJECT-STATE and PROGRESS.

## Next useful action

Compare the executed phase-plug assembly against the isolated and installed photographs. Record a front/axonometric view and identify which visible profile and placement differences can be resolved by image registration. Refine the bullet, support and carrier parameters individually; keep generic defaults scaffold-only until evidence supports upgrades. Then position the assembly relative to the independently reconstructed throat and derive the annular passage.


## Drive-unit registration evidence and scaffold

The user identified a further correspondence across the bare-drive and front-case photographs:

- `fostex_ft17h-bare-drive-with-phase-plug.jpg` shows the phase-plug centre relative to three drive-unit fixing holes. The user identifies those holes as corresponding to the three hidden front-case fixing locations previously derived from the drawing and exposed-case photograph.
- `fostex_ft17h-bare-drive-without-phase-plug.jpg` exposes the dome/carrier registration indentation and the nominal 16 mm voice-coil gap.

This gives two independent constraints: the three-hole pattern transfers the drive-unit coordinate frame into the front-case frame; the nominal 16 mm voice-coil feature can provide a local image scale for the central indentation and drive-unit envelope. The exact two pixel boundaries represented by the 16 mm nominal dimension have not yet been selected. Consequently, no numerical indentation or drive-unit outer diameter is claimed yet.

Added:
- [Drive-unit registration specification](../../drivers/fostex-ft17h/drive-unit-registration.md).
- [Reference-only FreeCAD macro](../../drivers/fostex-ft17h/freecad/build_ft17h_drive_unit_registration.FCMacro).
- Updated the phase-plug model record and measurement plan with the registration dependency.

The macro provides construction geometry for three landmarks, the provisional drawing-derived 7.1 mm pattern radius and 120° phase, independent centre offsets, a nominal Ø16 mm reference, and scaffold-only indentation/envelope circles. It is a reference sketch, not a solid model. Its spreadsheet documents evidence status and unresolved pixel measurements. Macro execution and image-coordinate digitisation remain pending.

### Resume from

Run the registration macro in FreeCAD 1.1.3 and inspect the reference sketch/spreadsheet. Then digitise the three corresponding hole centres in the bare-drive and exposed-front-case images; select and record the exact voice-coil gap edges that correspond to the nominal 16 mm; separately mark the dome/carrier indentation and drive-unit outer envelope. Calculate local scale and derived diameters with uncertainty, fit the three-hole transform and retain landmark residuals. Transfer the phase-plug centre into the front-case frame only after that comparison. Keep axial placement separate.


## FreeCAD registration macro run

The user reports successful execution of the drive-unit registration macro: FreeCAD displays two concentric dotted circles and three equally spaced screw-hole locations. The macro defines three concentric construction circles (Ø16 mm nominal voice-coil reference, Ø22 mm generic indentation scaffold, Ø50 mm generic envelope scaffold). The report of two visible circles is preserved without guessing which is not visible. Investigate this small display discrepancy before relying on the sketch as a complete visual register. Next work remains image-coordinate digitisation and registration, not further geometry refinement.
