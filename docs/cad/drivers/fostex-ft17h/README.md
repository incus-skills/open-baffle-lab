# Fostex FT17H CAD driver record

_Status: constrained flange macro executed by user in FreeCAD 1.1.3; image-led component reconstruction and placeholder-driven measurement planning in progress._

## Purpose

This record collects the geometric inputs and CAD artefacts for a provisional FT17H reconstruction. It is distinct from the published acoustic/electrical chart records, which remain under `docs/measurements/published-driver-charts/fostex-ft17h/`.

## Model boundary

Do not treat the complete original FT17H assembly as the only possible target. Keep three linked concerns distinct:

1. **As-manufactured reconstruction** — original horn/flange, external housing, fasteners, retaining parts and their interfaces.
2. **Electroacoustic mechanism characterisation** — a reusable representation of the driver mechanism, separate from the external housing and original horn wherever the physical interfaces permit.
3. **Alternative acoustic integration** — candidate use of the mechanism with a custom horn, or investigation of its integration into the open-baffle design.

The alternatives remain open. Their feasibility depends on mechanical understanding and acoustic simulation/measurement. The original horn and housing must not become implicit constraints on the eventual architecture.

The case incorporates the horn and is distinct from the driver assembly. A brushed-aluminium ring is adhesively attached as a cover over three screws; those screws secure the driver assembly to the horn. Model the cover ring, three-screw joint, horn-incorporating case and driver assembly as separate entities. The described driver internals are a magnet/motor, an aluminium dome diaphragm and a bullet-shaped aluminium phase plug. Do not treat the cover ring as the fastening mechanism or invent undocumented dimensions and interfaces.

## Measurement-planning role

The parameterised CAD model is also intended to expose missing information and plan physical measurements before any disassembly. The user has physical FT17H units and prefers to have an advance list of required dimensions and observations before opening one.

See the reconstruction investigation's [measurement and access plan](../../investigations/fostex-ft17h-reconstruction/measurement-plan.md). It distinguishes non-invasive observations, model-led unknowns and measurements that may require disassembly. No physical measurement or disassembly is claimed by the current records.

## Current modelling direction

The agreed next approach is evidence-led and component-oriented. Select FreeCAD operations per feature according to its geometry and source evidence; preserve observed, drawing-stated, derived, image-estimated and unknown information distinctly; and separate CAD validity from reconstruction validity.

The mounting flange is the first proposed implementation target because the drawing provides its principal mounting dimensions. The horn-incorporating case/rolled cage, rear housing, cover ring, three-screw joint and driver mechanism should be represented separately where physical evidence supports those boundaries. The rolled cage construction method remains open; no tractrix profile is presumed.

See [FT17H modelling strategy](../../investigations/fostex-ft17h-reconstruction/MODELLING-STRATEGY.md) and the [2026-12-10 continuation trace](../../investigations/fostex-ft17h-reconstruction/continuation/2026-12-10-freecad-approach-reassessment.md).

## Current records

- [2026-12-10 image-evidence and placeholder-led continuation](../../investigations/fostex-ft17h-reconstruction/continuation/2026-12-10-image-evidence-and-placeholder-modelling.md)

- [Phase-plug placeholder model](phase-plug-placeholder-model.md): separate bullet, support and carrier parametric scaffold with explicit placeholder status.
- Model-input inventory: model-input-inventory.md
- [Axial profile and mounting-pattern specification](axial-profile-and-mounting-pattern.md): interpreted drawing datums, provisional revolved silhouette, and separate outer/inner fixing-pattern parameters.
- [FreeCAD construction experiment](freecad/README.md): macro source, generated-model observations, limitations and remaining validation.
- Calculations: calculations/README.md
- Mounting-pattern calculation: calculations/mounting-pattern.md
- Reconstruction investigation: ../../investigations/fostex-ft17h-reconstruction/INVESTIGATION-STATE.md
- [Modelling strategy](../../investigations/fostex-ft17h-reconstruction/MODELLING-STRATEGY.md)
- Measurement and access plan: ../../investigations/fostex-ft17h-reconstruction/measurement-plan.md
- Published chart records: docs/measurements/published-driver-charts/fostex-ft17h/

## Artefact status

The repository contains the initial `build_ft17h_envelope.FCMacro` workflow experiment, but not the user's generated FCStd document. The user executed the macro in FreeCAD 1.1.3 and reported valid, non-null shapes for `EnvelopeRevolution` and `OuterMountingHolePocket`. This is limited CAD-shape validity evidence, not complete reconstruction validation.

The macro and generated document are preserved as a workflow experiment, not the adopted component-oriented model. The new strategy has not yet been implemented in FreeCAD. Save/reopen persistence and complete geometric correspondence checks remain to be recorded for the experiment.


## Current image-led reconstruction

The assembled photograph and isolated phase-plug photograph are now included in the evidence inventory by Library identity. The cover, raised horn-mouth rim, recessed passage and phase-plug assembly remain separate geometric entities. The latest user-scaled cover measurements are Ø65 mm OD, Ø41.5 mm ID, 0.8 mm radial top-land width and 7.1 mm overall thickness (axial interpretation provisional); see [aluminium cover section](aluminium-cover-section.md). The phase-plug bullet, three supports and carrier/ring should be separately identifiable parametric features.

Estimated or unresolved features should still be represented as editable placeholders where their existence/topology is supported. Their status and provenance must remain explicit, and dependent geometry inherits provisional status. The unresolved parameters form a model-led measurement list.

The earlier ~43 mm acoustic mouth and ~19.2 mm throat raster readings are not accepted dimensions; the ~43 mm circle may be the cover's Ø44 mm inner boundary. The ~11.8 mm tractrix depth is conditional on those unconfirmed inputs only. No stock tractrix profile is established.

The user has executed the constrained flange macro in FreeCAD 1.1.3 and reported CAD-valid one-solid geometry with a fully constrained sketch and analytical volume agreement. This does not establish physical flange thickness or dimensional conformance. The approximately 4 mm flange estimate is provisional; do not change the macro Pad until the cover/bevel/stack datums are reconciled.


## Drive-unit registration

The three fixing holes visible in the bare-drive photograph with phase plug are user-identified as corresponding to the three hidden front-case fixing locations. The corrected first-order registration gives a provisional photographed fixing-pattern radius of ~24.7 mm and rear-drive image scale of ~7.16 px/mm. The separate ~7.1 mm drawing feature is not that screw pattern. Annular edge estimates and the ~0.8 mm cross-view centre residual remain provisional; neither the 16 mm product description nor the 25 mm retailer claim is accepted as a validated voice-coil diameter.

See [drive-unit registration](drive-unit-registration.md), the [reference-only FreeCAD macro](freecad/build_ft17h_drive_unit_registration.FCMacro) and the [2026-12-11 registration trace](../../investigations/fostex-ft17h-reconstruction/continuation/2026-12-11-screw-pattern-registration-and-coil-diameter-test.md). The corrected macro is authored but its latest revision has not yet been re-run by the user. Generic reference circles remain scaffold-only.

## Front-case axial reference scaffold

The [front-case profile scaffold](front-case-profile-scaffold.md) and [FreeCAD macro](freecad/build_ft17h_front_case_profile_scaffold.FCMacro) place the drawing-stated Ø87 flange and Ø65 horn/waveguide references, plus provisional horn-top/rim stations, in a reference-only axial Sketcher drawing. The user executed it in FreeCAD 1.1.3 and confirmed save/reload persistence. Its diagonal is provisionally assigned to the external aluminium cover bevel, not the internal horn passage. A separate [aluminium cover section record](aluminium-cover-section.md) and [FreeCAD macro](freecad/build_ft17h_aluminium_cover_section.FCMacro) now use the user's scaled drawing measurements (Ø65 OD, Ø41.5 ID, 0.8 mm radial top land, 7.1 mm overall thickness). The 7.1 mm axial interpretation and bevel/underside profile remain provisional pending user overlay validation. No solid is created.
