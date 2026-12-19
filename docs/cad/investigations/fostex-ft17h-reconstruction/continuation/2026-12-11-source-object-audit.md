# FT17H source-code and parameter audit

_Date: 2026-12-11_  
_Branch: `investigation/ft17h-modular-assembly`  
_Scope: committed construction macros, their parameter definitions, source-object ownership and the mapping to component builders._

## Audit boundary and governing decision

The repository's construction macros and their parameter definitions are the authoritative construction sources. A generated `.FCStd` document is a build artefact, not a prerequisite or authority for modularisation. The earlier saved FreeCAD document contained only the mounting flange and bevel; it cannot inventory the subsequent assembly work.

This audit therefore examines source code. It does not claim that every later user-constructed feature is already represented in the audited macro set, nor does it validate generated geometry in FreeCAD. The user's direct clarification of current construction state remains authoritative where it is newer than repository source.

The target architecture is:
- one independently callable component builder per component boundary;
- one assembly macro that calls those builders and owns composition, physical placements and interface validation;
- separate exploded-view definitions containing presentation-only offsets;
- evidence records that preserve source, provenance, uncertainty and validation history.

## Existing source macros

| Source macro | Existing responsibility | Migration treatment |
|---|---|---|
| `build_ft17h_component_assembly.FCMacro` | Integrated reference build containing most current source-level geometry | Retain unchanged as regression reference while extracting; do not extend as the long-term geometry owner. |
| `build_ft17h_mounting_flange.FCMacro` | Earlier standalone flange sketch/Pad construction | Compare with integrated flange definition; preserve both histories as source evidence until the canonical extracted shape is selected. |
| `build_ft17h_phase_plug_placeholders.FCMacro` | Standalone bullet, supports and carrier approximation | Source for the `phase_plug` builder; preserve the three independently identifiable subcomponents. |
| `build_ft17h_drive_unit_registration.FCMacro` | Reference-only registration sketches and evidence sheet | Retain as reference/evidence input to `motor` and `fasteners`; it is not itself a motor-solid builder. |
| `build_ft17h_front_case_profile_scaffold.FCMacro` | Construction-only axial reference sketch | Retain as reference input to `front_case`; it is not itself the later case/horn geometry. |

The integrated macro is 721 lines and creates a document named `FT17H_Component_Assembly`, closing an existing same-named document before recreating it. That destructive whole-document behaviour is acceptable only for this legacy one-shot reference macro. It is expressly excluded from the component-builder and assembly-orchestrator contracts.

## Source-object inventory and target ownership

| Existing source object(s) | Source-level construction | Target builder | Notes |
|---|---|---|---|
| `MountingFlange` | PartDesign body; section sketch, revolution, mounting-hole sketch and Hole feature | `mounting_flange` | Includes flange and bevel. Four flange mounting holes are not the three hidden motor screws. Counterbore depth remains provisional and must be coordinated with actual fastener geometry. |
| `AluminiumCover` | PartDesign body; section sketch and revolution | `aluminium_cover` | Separate annular cover and assembled axial placement. |
| `TractrixHorn`, `HornMouthRimReference` | Revolved horn wall plus reference geometry | `front_case` | User's intended boundary groups horn and front case construction; retain their internal identities/features. Do not conflate horn mouth rim with cover. |
| `FrontCaseOuterEnvelope`, terminal opening | Hollow Part shape with provisional wall and terminal slot | `front_case` | Slot is an interface to the terminal PCB. Preserve provisional wall thickness as an editable parameter. |
| `RearHousingOuterEnvelope` | Hollow/tapered Part shape | `rear_housing` | Preserve current envelope and parameter status. |
| `PhasePlugBullet`, `PhasePlugSupports`, `PhasePlugCarrier` | Separate bullet and carrier bodies; support compound | `phase_plug` | One component macro may build the phase-plug assembly, but bullet, supports and carrier remain separate named outputs and interface participants. |
| `InitialMotorRepresentation`, `CardboardCarrierSurround`, motor references | Fused motor envelope, recess/reliefs and a separate annular surround; registration sketches | `motor` and `carrier_surround` | Do not use the simple integrated motor envelope as a substitute for the user's later motor/pole-piece construction. Select the best available repository source when all construction macros are reconciled. |
| `TerminalBoardPlaceholder` | Plain 29.6 × 5.3 × 1.0 mm visual block | `terminal_pcb` | This is not the actual PCB. The builder must create the board, terminals and lead interface; the placeholder is only a dimensional/source reference. |
| `DriverToHornScrewCentres`, `CentralThreeFeatureReferences` | Construction sketches | `motor` / `fasteners` interface inputs | Preserve distinct registration patterns and provenance; do not infer final screw dimensions from visual bores. |
| `VoiceCoilNominalReference` | Construction reference sketch | `voice_coil` | Reference only; dome and former geometry remain to be constructed. |
| Four flange holes, three hidden motor fixing locations and visual bore cuts | Hole features and reference/boolean geometry in different source contexts | `mounting_flange`, `motor`, `fasteners` | Fastener builder owns screw solids and publishes mating/cutter definitions. Host component builders own their own holes/counterbores; no builder may modify another builder's geometry directly. |
| `AssemblyEvidence` | Spreadsheet and custom string annotations | Evidence records / parameter metadata | Existing annotations are not a live expression-linked parameter system. Preserve their provenance during migration. |

## Source-level dependency and divergence findings

- The integrated flange and cover are independently owned PartDesign bodies. The flange Hole feature follows its revolved section; the cover has a separate axial body placement.
- The integrated horn is a separate PartDesign body. The case shells are direct Part shapes. The terminal opening is cut into the front shell before assignment to its feature.
- The board placeholder is positioned from shared constants but has no explicit mating constraint or parametric link to the case opening.
- Phase-plug bullet and carrier are PartDesign bodies; supports are a compound. Their individual identities must survive extraction.
- The integrated motor and carrier surround are separate direct Part features. The motor contains three small blind visual bore cuts and three lead-relief cuts; the surround repeats relief geometry. These are not proof of final fastener design.
- The evidence spreadsheet and custom string properties are annotations, not an authoritative, expression-linked parameter store.
- The standalone flange macro uses a different feature history from the integrated macro. Compare shapes and parameter provenance before selecting the extracted canonical definition; do not assume the trees are interchangeable.
- The integrated motor source explicitly omits a pole piece and detailed motor internals. The user has subsequently identified a more developed motor and pole piece with registration relief. A recursive source-tree inventory of this branch finds no separate FT17H motor/pole-piece construction macro or builder: the only motor solid source in the FT17H FreeCAD directory is `InitialMotorRepresentation` inside the integrated macro; `build_ft17h_drive_unit_registration.FCMacro` is reference-sketch-only. Therefore the more-developed motor/pole-piece geometry is not yet represented as a discoverable construction source in this branch. Do not extract or promote the simpler envelope as the definitive motor. Reconcile by locating/committing the actual later source before implementing `motor`.
- The integrated macro's terminal board is a visual block, not the actual terminal carrier PCB.

## Current component status

**Constructed and to preserve:** mounting flange with bevel; aluminium cover; horn/front case; rear housing envelope; free-standing phase-plug approximation; motor and pole piece with registration relief; carrier surround; identified three hidden-screw locations and relevant reference geometry.

**Genuinely outstanding:** dome and voice-coil former; hidden screw solids and final coordinated hole/counterbore definitions; actual terminal carrier PCB with terminals and coil-lead interface.

A preliminary parameter does not make a component absent. Geometry state and parameter certainty remain independent.

## Component-builder contract

Each component macro exposes a reusable builder with the common call shape:

```python
def build(doc, parameters, context):
    ...
    return component_handle
```

The builder:
- creates or updates only its own stable group/Body/features in the supplied document;
- never closes, creates or clears the document as a side effect;
- uses stable internal names and labels;
- reads named, unit-bearing parameters with provenance and evidence status;
- accepts explicitly marked preliminary values;
- returns a handle containing its principal Body/object, interfaces and relevant reference geometry;
- is independently executable through a thin macro entry point, while remaining callable by the assembly orchestrator;
- recomputes its owned features without deleting unrelated objects.

The assembly orchestrator owns document setup when needed, calls component builders, establishes assembled placements and validates declared interfaces. It does not duplicate component geometry. Fastener solids belong to `fasteners`; holes and counterbores in a host part remain owned by that host's builder and are driven by an explicit shared fastener/interface definition.

## Migration sequence

1. **Complete source audit.** Trace every existing component's geometry, named parameters, provenance, source macro and competing definitions. Resolve the motor source divergence and identify the best available motor/pole-piece construction.
2. **Extract existing builders.** Preserve geometry and parameter values; do not redraw flange, cover, front/rear case, phase plug, motor or carrier surround. Start with a component whose source ownership and dependencies are clear, then proceed component by component.
3. **Introduce assembly orchestration.** Replace duplicated geometry definitions in the legacy integrated macro with calls to the extracted builders only after equivalent builders exist. Keep the legacy macro unchanged as regression reference.
4. **Compare outputs.** In FreeCAD 1.1.3, compare component inventory, shape validity, solid count, bounding boxes, placements, interface locations and parameter/evidence records against the legacy reference within declared tolerances.
5. **Construct missing components.** Add voice coil/dome, actual terminal PCB and fastener solids using preliminary parameters where necessary. Coordinate host holes/counterbores through explicit interfaces.
6. **Add exploded presentations.** Use stable component identities and verified assembled placements; store presentation offsets separately from physical placements.

## First extraction result

The first component builder has been extracted: `python/ft17h/components/mounting_flange.py`, with standalone entry point `build_ft17h_mounting_flange_component.FCMacro`. It preserves the integrated macro's `MountingFlange` section sketch, Revolution, bevel-side mounting-hole sketch and PartDesign Hole configuration. The older `build_ft17h_mounting_flange.FCMacro` is a distinct plan-only Pad experiment with a different feature history; it is not used as the geometry source for this builder. The builder records per-parameter value, unit, status and provenance on its Body and exposes the M4 counterbore candidate as an input.

The builder reuses a supplied document, preserves the stable Body identity and removes/recreates only its own child feature history on rerun. It does not close/create documents or remove sibling objects. This update strategy is implemented but has not yet been exercised in FreeCAD 1.1.3. Its standalone macro entry point reuses the active document when present.

The source-tree inventory also establishes a current motor-source gap: no separate motor/pole-piece construction macro exists in this branch. The motor builder remains blocked until the more-developed source is located or added. The next available extraction candidates are components whose geometry is actually present in the integrated or standalone macros, such as the phase-plug assembly.

## Validation boundary

This is a source-code and parameter audit, not a FreeCAD execution report. It does not establish that every macro recomputes successfully, that generated solids are valid, or that all later user-constructed geometry is present in the currently audited source files. No saved `.FCStd` document or live FreeCAD session is required to begin source-level modularisation. FreeCAD 1.1.3 execution, recompute, save/reopen and regression comparison are validation stages after builders are implemented.


## Additional motor/pole-piece visual evidence — 2026-12-11

The Library photograph `fostex_ft17h-bare-drive-without-phase-plug.jpg` is now identified by the user as the best available close-up reference for the pole piece. It should be added to the motor evidence set and used to improve the current motor-front outline as a work-in-progress reconstruction.

Visible topology to preserve as observations, not dimensioned facts:
- a central circular pole-piece face/opening;
- a narrow, darker concentric boundary immediately around that central feature;
- a broader concentric annular land/step surrounding it;
- a further outer plate region, which provides context for the relative placement of the central feature;
- the lower purple carrier and terminal board are separate from the pole-piece geometry and must not be absorbed into its outline.

The image supports adding a distinct concentric pole-piece feature and its surrounding stepped interface to the motor-front outline. It does not establish the feature's exact section, whether the central visible region is a bore or a face at every depth, axial heights, diameters, gap clearance, material boundaries or magnetic-circuit construction. Do not infer winding, magnet-stack or voice-coil-gap geometry from this photograph alone. Pixel ratios may be retained as image observations, but must not be converted into millimetres until the image is registered against a dimensioned reference in the same view.

This evidence improves the observable topology of the work-in-progress outline, but it does not resolve the source divergence: the current integrated macro still contains only the simpler `InitialMotorRepresentation`, explicitly without pole-piece detail. Keep that legacy macro unchanged as the regression reference. Add the new feature to the in-progress motor reconstruction/builder only, with observed topology separated from provisional dimensions and with a source link to this photograph.


### Construction-parameter interpretation (clarification)

The absence of calibrated dimensions in the photograph is **not** a reason to defer modelling or to leave the pole-piece outline dimensionless. The visible features are accepted as existing topology. Assign provisional, editable millimetre parameters to construct them now, using the photograph's relative proportions as the initial guide and the known motor-front/case envelope and adjacent interfaces as active geometric constraints. These values are construction parameters, not claims of measurement. Record their status as `preliminary` (or `derived` where a value follows from an explicit envelope/interface constraint), and preserve the evidence link and constraint rationale. Refine them as further views, fit information or measurements become available. The case envelope therefore constrains the parameter choices during construction; it is not merely a later pass/fail check.

The modelling objective is a coherent, editable work-in-progress motor-front geometry. Do not confuse provisional dimensions with false dimensional certainty, and do not use uncertainty as a reason to omit visible features.


### Coupled voice-coil / magnetic-gap interface

The voice-coil former and the motor's magnetic gap are a **paired fit**, in the same sense that the terminal carrier PCB and its case cutout are a paired interface. Do not dimension either side in isolation and defer fit until assembly.

Ownership is split across the two physical components:
- `voice_coil` owns the former, former wall, winding build and the resulting moving-coil envelope.
- `motor` owns the pole-piece surface, top-plate/gap boundary and magnetic-gap geometry.
- The assembly/interface definition owns their relative radial and axial registration and evaluates the combined fit. It must not duplicate either component's geometry.

The interface parameter set must keep distinct, as applicable:
- former inner and outer diameters and wall thickness;
- winding radial build and its inner/outer envelope (do not substitute former OD for the winding envelope);
- magnetic-gap inner and outer boundaries and radial width;
- clearance from the moving winding envelope to each opposing magnetic boundary, including the inner and outer radial clearances;
- concentricity/eccentricity allowance and the axial overlap/registration of winding within the gap.

These are construction parameters and constraints, not assertions that the photograph or nominal reference supplies their measured values. Use editable `preliminary` values where needed to construct a coherent model; mark explicitly constrained values `derived` with their dependencies. The nominal Ø16 mm voice-coil reference is not, by itself, a former diameter, winding envelope, gap diameter or clearance specification. Do not infer those equivalences.

The motor-front topology and case envelope constrain the available space, while the former/winding-to-gap fit constrains the pole-piece and gap dimensions in return. Preserve this as a coupled dependency/interface relationship so changing a former or winding parameter updates the required gap/clearance checks, and changing the motor gap updates the fit assessment. A preliminary fit is acceptable; an unrecorded or silently assumed fit is not.


## Voice-coil / magnetic-gap construction update

The former and magnetic gap are now represented as a coupled mechanical fit rather than unrelated component dimensions.

A new FreeCAD-independent interface contract is provided at `python/ft17h/interfaces/voice_coil_gap.py`. It evaluates:
- inner radial clearance between the pole-piece OD and former ID;
- outer radial clearance between winding OD and the outer gap boundary;
- axial overlap between the winding envelope and the gap.

The initial editable construction seed is explicitly preliminary: pole-piece OD 15.0 mm, former ID/OD 15.4/15.8 mm, winding OD 16.6 mm and outer gap ID 17.2 mm. This yields 0.2 mm inner and 0.3 mm outer radial clearances. The axial seed provides 2.5 mm winding/gap overlap. These numbers are not measurements or manufacturing tolerances; they are a coherent starting geometry for iteration. The nominal Ø16 mm reference is not treated as the former or winding diameter.

A new `voice_coil` builder creates three distinct outputs: hollow former, dome cap and winding-clearance envelope. The winding envelope is a reference solid, not a representation of individual wire turns. Its standalone entry point is `build_ft17h_voice_coil_component.FCMacro`. The builder exports the fit report and rejects inverted radial nesting, non-positive clearances and absent axial overlap.

The motor builder/source still needs reconciliation before these interface dimensions can be connected to verified physical pole-piece and top-plate solids. Until then the motor-side diameters and axial gap stations are explicit provisional interface inputs, not geometry silently inferred from the simplified integrated motor envelope. This preserves progress on the former while keeping the motor-source discrepancy visible.


## Motor-front / voice-coil interface implementation

The earlier source audit's statement that the developed motor geometry was absent is refined by the merged PR #61 registration records. Those records contain a useful image-derived annular radial profile, although the drive-unit registration macro itself is reference-sketch-only and does not contain a motor solid or axial section.

The radial-profile record gives median diameters of approximately 13.3 mm (inner transition) and 16.2 mm (outer transition), derived from a preliminary ~7.16 px/mm screw-pattern registration. Their angular edge-pick spread is recorded in the source investigation. These boundaries are now used as provisional construction parameters, not promoted to measured or machined dimensions. The broad concentric land/step is represented separately; its axial section remains a placeholder.

A new `motor` builder creates distinct objects for:
- front-plate envelope, constrained by the front-case envelope;
- broader central annular land/step;
- central pole-piece envelope;
- outer magnetic-gap boundary reference;
- three drawing-visible central registration features, whose physical role remains unresolved.

The three central drawing features are not the three motor fixing screws. No thread or fastening function is inferred for them. The builder does not claim to reconstruct the rear magnet stack or a complete magnetic circuit.

The voice-coil fit seed has been revised to align with the registered annular boundaries: pole-piece OD 13.3 mm; former ID/OD 13.7/14.1 mm; winding OD 15.8 mm; outer gap ID 16.2 mm. The resulting preliminary radial clearances are 0.2 mm on both sides. The fit contract also checks axial overlap. These values are a coherent construction hypothesis derived from the registered visible transitions, not a confirmed identification of the former/winding edges or a manufacturing tolerance.

The motor builder and voice-coil builder remain independently callable. Their shared interface is the source of fit assessment; neither builder silently resizes the other. Physical assembly placement and final interface reconciliation remain the assembly orchestrator's responsibility.
