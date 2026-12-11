# FT17H FreeCAD assembly architecture

## Purpose

Separate component construction, parameter/evidence records, assembly relationships and presentation from the current integrated reconstruction macro. The architecture must preserve the existing assembly while allowing every component to be built and revised independently.

The existing `build_ft17h_component_assembly.FCMacro` remains the integrated reference implementation during the transition. Do not replace it with wrappers or delete it until extracted builders have equivalent coverage and have been exercised in FreeCAD 1.1.3.

## Governing modelling rule

**Construct parameterized components; do not wait for every parameter to be final.**

Each component is defined by a builder that consumes named, unit-bearing parameters. Parameter values may be drawing-specified, measured, derived, preliminary or unknown. Preliminary values are legitimate inputs when they are explicitly labelled, sourced or explained, and straightforward to revise later.

A preliminary parameter must not be confused with missing geometry. For example:
- the front case is constructed although its wall thickness is provisional;
- the phase plug is constructed as a free-standing approximation;
- the motor/pole-piece representation and registration relief are constructed even though this is not a fully measured magnetic-circuit model;
- the dome/former and terminal carrier PCB are genuinely not yet modelled.

Geometry state and parameter evidence state are independent. Do not mark a constructed component as absent merely because one or more dimensions are uncertain.

## Responsibility boundaries

- **Component builders** own one component or explicitly bounded subassembly. They generate/update geometry from that component's parameter set and modify only objects they own.
- **Parameters and evidence** preserve names, values, units, provenance, epistemic status and dependencies. Unknown is not zero; preliminary is not measured.
- **Component registry** identifies stable component identities, geometry state, hierarchy and builder ownership. It is not a source of dimensions.
- **Assembly composition** creates/updates the parent structure and places component instances. It must not duplicate component geometry definitions.
- **Interfaces** describe relationships and mating contracts without silently inventing dimensions or fastening details.
- **Physical placements** describe the assembled configuration.
- **Exploded views** describe presentation-only displacement from the assembled configuration. They must never overwrite physical placements.

## Parameter revision contract

1. A builder reads named parameters rather than embedding dimensions throughout its feature-creation code.
2. Every parameter has a value (or explicit unknown), unit, evidence status and provenance/note.
3. Preliminary parameters are allowed to support construction and assembly. They remain identifiable as preliminary in source records and, where practical, in the FreeCAD document.
4. Replacing a parameter must update dependent features through recompute without requiring a new builder or destructive document rebuild.
5. Derived parameters retain dependency links and cannot be represented as more certain than their inputs.
6. A change to one component must not silently modify unrelated components. Cross-component changes occur through explicit interface/assembly dependencies.

The first parameter model is intentionally small and FreeCAD-independent. It should be extended only when real component needs demonstrate additional semantics.

## Transition strategy

1. Preserve the integrated macro as a source snapshot and inspect its complete object inventory.
2. Introduce the pure-Python registry, parameter/evidence records, interface vocabulary and placement/explosion data model.
3. Extract existing geometry into parameterized component builders, retaining stable object names and feature histories where practical.
4. Add individually executable entry points only when they invoke a real builder with a defined ownership boundary.
5. Make the assembly entry point orchestrate builders and composition; it must not become a second copy of their geometry.
6. Compare generated object inventory, shape validity, placements and evidence properties against the integrated reference in FreeCAD 1.1.3.
7. Retire or reduce the integrated macro only after coverage and regression checks show that no component or evidence record has been lost.

## Non-destructive update contract

The current integrated macro begins by closing an existing document named `FT17H_Component_Assembly` and creating a new document. That is acceptable only for the legacy full-build reference. It is explicitly unsuitable as the update contract for component builders.

A component update must not close/recreate the document, clear the assembly, or delete objects owned by another builder. Builders locate their own stable group/body by identity, update owned features in place where practical, and fail explicitly if an unsafe migration is required.

The document distinguishes component definition/source geometry, component instance/assembled placement, interfaces and exploded presentation displacement.

A generated `.FCStd` file is a build artefact. Macro/Python source, parameters and evidence records remain the reproducible construction inputs.

## Exploded-view contract

An exploded view is a named presentation projection of assembled component instances. It consists of ordered steps identifying stable component IDs and presentation translations (and, only if needed, presentation rotations).

- A step may move a component or group/subassembly.
- Multiple steps may accumulate for a component in a detailed view.
- Assembled placement remains unchanged by the explosion definition.
- Explosion offsets are not physical dimensions, clearances, tolerances or evidence about real disassembly.
- A complete-driver view and motor/phase-plug detail view are intended. Offsets and exact ordering follow component and placement verification.

The initial explosion data model is independent of FreeCAD's native Assembly workbench API. Native 1.1.3 objects, persistence and TechDraw behaviour must be inspected in a live instance before an adapter is authored.

## Current state

The architecture and data-model scaffolding are in the follow-on branch. No component geometry has yet been extracted into independent builders, and no native FreeCAD exploded-view object/API is claimed as implemented. The next productive step is the object/feature ownership audit, followed by extraction of existing geometry—not repeated reconstruction of the mounting flange.
