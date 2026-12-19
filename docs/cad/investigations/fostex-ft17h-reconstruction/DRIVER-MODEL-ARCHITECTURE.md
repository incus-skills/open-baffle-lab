# FT17H driver model architecture — geometry, physical behaviour and acoustic function

_Status: documentation-first direction adopted for the FT17H reconstruction and subsequent driver adaptations; detailed implementation is incremental._

## Purpose

The FT17H work has three connected objectives:

1. Reconstruct and describe the stock FT17H, including the physical relationships between its diaphragm, voice coil, magnetic circuit, phase plug, horn and mechanical interfaces.
2. Investigate adaptations to the stock horn and phase plug while preserving a traceable stock reference and recording each change as a distinct design projection.
3. Use the reconstructed mechanism and the lessons from its investigation as a basis for a future compression driver intended to operate as a tweeter, coaxially integrated with the Eminence Beta-12LTA, rather than merely as a supertweeter.

These objectives do not make the current FT17H model a new-driver design. The stock reconstruction remains the reference. The current adaptation is deliberately narrower: retain the stock single-piece central phase-plug arrangement and investigate correction of its bullet profile. Do not introduce a multi-element, annular multi-slot or other alternative phase-plug architecture into this adaptation.

## Modelling principle

The model must describe not only relative dimensions and component placement, but also the physical and acoustic relationships through which the driver operates.

Geometry is necessary but insufficient. An acoustically significant geometric feature should have an identified physical/acoustic role or be explicitly marked as unresolved. A geometric parameter is not itself an acoustic validation.

Keep two coupled descriptions visible:

- **Physical/geometric description:** dimensions, profiles, materials where known, clearances, interfaces, component boundaries, assembly datums and manufacturing constraints.
- **Physical/acoustic description:** moving-system properties, electromagnetic coupling, diaphragm loading, compression, passage cross-sectional area, acoustic path, impedance, phase, horn loading, wavefront development, directivity and frequency-dependent performance.

The descriptions are coupled, not interchangeable. Acoustic quantities should be derived from the authoritative geometric and physical inputs where a defensible relationship exists. Where a simplified analytical model is used, state its assumptions and excluded effects.

## Modelling domains

Use the following as interacting areas of investigation, not as a rigid software architecture or a claim that every domain is already implemented:

1. **Construction and interfaces:** diaphragm, surround/suspension if applicable, voice coil, motor/magnetic circuit, phase plug, horn, case, fasteners and mounting.
2. **Electromagnetic and mechanical behaviour:** magnetic flux and gap, force factor, moving mass, compliance, damping, excursion, thermal and power constraints.
3. **Acoustic conversion and propagation:** diaphragm effective radiating area, compression relationship, phase-plug passages, local passage area, path-length distribution, throat transition and horn expansion.
4. **System performance and integration:** frequency response, complex transfer/phase, impedance, sensitivity, distortion, directivity, acoustic centre and integration with the Beta-12LTA.
5. **Evidence and validation:** source observations, physical measurement, calculation, simulation, uncertainty, reproducibility and comparison between predicted and observed behaviour.

These areas are mutually constraining. For example, a phase-plug change can affect passage geometry and acoustic propagation while also being constrained by voice-coil clearance, diaphragm clearance, support geometry, assembly registration and manufacturing.

## Parameter model

Parameters should express relationships and dependencies, not merely provide a flat list of dimensions.

For each parameter, preserve as applicable:

- stable name and definition;
- value and unit;
- evidence/status classification;
- provenance and source identity;
- assumptions and uncertainty;
- authoritative owner;
- dependencies and derived relationships;
- physical or acoustic significance;
- validation method and revision conditions.

Prefer one authoritative input with explicit derived values over duplicated independent values. For example:

`bore_ID = pole_piece_OD + 2 * radial_gap_clearance`

Derived acoustic quantities must identify the geometric inputs and model assumptions. A simple compression-area ratio may be expressed as `effective_diaphragm_area / throat_area`, but the effective diaphragm area must not be silently equated with the full visible dome or nominal coil diameter.

For a phase-plug passage, a local cross-sectional area function `S_i(x)` is more informative than a single slot-width value. It describes how the available passage changes along an acoustic path. It does not, by itself, establish acoustic impedance, propagation phase or performance.

## Evidence and claim boundaries

Continue the repository's evidence distinctions, including:

- direct observation;
- drawing-defined;
- user-confirmed geometric relationship;
- image-derived estimate;
- calculated relationship;
- provisional parameter/model choice;
- physical measurement;
- simulation/model output;
- unresolved.

Do not promote a plausible profile, a successful CAD recompute or a mathematically convenient approximation into a measured stock feature. A calculated result inherits the uncertainty and limitations of its inputs. Simulation results must identify the model, boundary conditions, mesh/resolution where applicable and limitations.

Keep these validation claims separate:

1. source and parameter consistency;
2. geometric construction validity;
3. CAD topology and persistence;
4. mechanical/interface fit;
5. acoustic analytical or numerical prediction;
6. physical acoustic/electrical measurement;
7. system-level integration.

Passing one does not imply passing another.

## Stock, adaptation and future design configurations

Maintain explicit configuration boundaries:

### A. Stock FT17H reference

Describe the stock arrangement as supported by evidence. Preserve its component relationships, current best reconstruction, provisional inputs and unresolved features. The stock model is not rewritten to accommodate an adaptation.

### B. FT17H adaptation investigations

An adaptation records the exact change relative to the stock reference, its motivation, affected parameters and interfaces, expected physical/acoustic consequences, evidence basis, validation requirements and unresolved risks.

The current phase-plug adaptation is limited to the bullet profile of the existing single-piece central phase plug. Preserve the observed single-piece topology, three radial supports, carrier/support relationship and registered angular datum. The current CAD bullet is a provisional pointed taper plus full-radius cylindrical barrel; its numeric dimensions are not established stock measurements. A profile correction must not silently change the support/ring topology, throat, horn profile, diaphragm, motor or assembly placement.

### C. Future compression-driver design

A new coaxial tweeter is a separate design projection, not an FT17H adaptation. It may reuse validated relationships, calculation methods and component interfaces, but its diaphragm, coil, motor, phase plug and horn must be selected against its own operating range, loading, dispersion, thermal/mechanical limits and Beta-12LTA integration requirements. Do not inherit FT17H dimensions or supertweeter crossover assumptions by default.

## Alternative architectures and the patent investigation

WO2003084288A1 is retained as an example of an alternative annular multi-slot phase-plug architecture. It is useful for investigating multiple acoustic paths, passage-area distributions, path-length relationships and a common annular collection chamber.

It is **not** the current FT17H phase-plug adaptation and must not be conflated with the stock single-bullet arrangement. Any future reconstruction of the patent should be a separate comparative architecture with its own evidence and model boundary. Patent drawings are schematic and not dimensioned manufacturing geometry.

## Workflow changes

For a substantive component adaptation:

1. Re-enter the stock component source, evidence, interfaces, tests and current branch/head.
2. State the stock behaviour/geometry being represented and distinguish known facts from unresolved features.
3. State the proposed change and why it is being considered.
4. Identify affected geometric parameters and physical/acoustic relationships before editing geometry.
5. Preserve the stock configuration and implement the adaptation as an explicit parameter/profile/configuration choice where practical.
6. Add analytical relationships and tests for the consequences that can be calculated reliably.
7. Validate CAD construction separately from interface fit and acoustic performance.
8. Record what was actually executed, at which exact source head and runtime; do not infer local GUI or physical validation from hosted CI.
9. Update the component record and continuation trace with the changed parameters, evidence, expected consequences, tests and remaining questions.

Documentation establishes the direction and workflow first. Apply these changes incrementally to existing component builders; do not undertake a wholesale rewrite of the CAD architecture merely to make the new documentation appear implemented.

## Current phase-plug work boundary

The present task is a profile-level correction to the single-piece bullet. Keep the three radial supports and annular carrier as one physically connected phase-plug assembly in the final representation. The support phase remains registered to the shared +Y / 12-o'clock datum. The wider cylindrical portion must remain present through the support engagement region; the forward bullet profile then reduces towards its tip. Do not taper the plug down to the support plane or turn the support/ring into separate physical parts.

The exact stock meridian remains subject to the available photographic evidence and eventual physical measurement. Numeric station values remain provisional until registered or measured. Acoustic consequences to examine include the radial clearance around the bullet, passage area as a function of axial position, the relationship to the dome and coil, and the transition into the stock horn throat. Do not claim equal acoustic phase or improved response from geometric appearance alone.

## Related records

- [FT17H modelling strategy](MODELLING-STRATEGY.md)
- [FT17H investigation state](INVESTIGATION-STATE.md)
- [FT17H phase-plug component record](../../drivers/fostex-ft17h/phase-plug-placeholder-model.md)
- [Parameterised phase-plug acoustic model](../../drivers/fostex-ft17h/freecad/python/ft17h/acoustics/phase_plug_model.py)
- [FreeCAD skill reference](../../FREECAD-SKILL-REFERENCE.md)
