# FT17H FreeCAD assembly architecture

## Purpose

Separate component construction, assembly relationships and presentation from the current integrated reconstruction macro. The architecture must preserve the ability to regenerate the complete assembly while allowing an individual component to be built, inspected and revised without deleting or recreating its siblings.

The existing `build_ft17h_component_assembly.FCMacro` remains the current integrated reference implementation during the transition. Do not replace it with wrappers or delete it until extracted builders have equivalent coverage and have been exercised in FreeCAD 1.1.3.

## Responsibility boundaries

- **Component builders** own the geometry and feature history of one component or explicitly bounded subassembly. They must update only the objects they own.
- **Parameters and evidence** preserve values, units, provenance, epistemic status and unresolved dependencies. A placeholder remains editable and visibly provisional.
- **Component registry** identifies stable component identities and their builder ownership. It is not a source of dimensions.
- **Assembly composition** creates or updates the parent structure and places component instances. It must not duplicate component geometry definitions.
- **Interfaces** describe relationships and mating contracts between components without silently inventing dimensions or fastening details.
- **Physical placements** describe the assembled configuration.
- **Exploded views** describe presentation-only displacement from the assembled configuration. They must never overwrite physical placements.

## Transition strategy

1. Preserve the integrated macro as a known source snapshot and inspect its complete object inventory.
2. Introduce the pure-Python registry, evidence/parameter records, interface vocabulary and placement/explosion data model. These modules must not require a live FreeCAD instance to import or test.
3. Extract one component builder at a time, retaining stable object names and documenting ownership. Start with a bounded component whose geometry is already independently represented.
4. Add individually executable component entry points only when they call a real builder and have a defined update/ownership boundary.
5. Make the assembly entry point orchestrate builders and composition; it must not become a second copy of their geometry.
6. Compare generated object inventory, shape validity, placements and evidence properties against the integrated reference in FreeCAD 1.1.3.
7. Retire or reduce the integrated macro only after coverage and regression checks show that no component or evidence record has been lost.

## Non-destructive update contract

The current integrated macro begins by closing an existing document named `FT17H_Component_Assembly` and creating a new document. That is acceptable only as the behaviour of this legacy full-build reference. It is explicitly unsuitable as the update contract for extracted component builders: the modular assembly path must attach to/update a controlled document and must not destroy unrelated work or sibling components.


A component update must not close/recreate the document, clear the assembly, or delete objects owned by another builder. Builders should locate their own stable group/body by identity, update owned features in place where practical, and fail explicitly if an unsafe migration would be required.

The document should distinguish:
- component definition / source geometry;
- component instance and assembled placement;
- mating/interface relationships;
- exploded presentation displacement.

A generated `.FCStd` file is a build artefact. The macro and Python source, parameters and evidence records remain the reproducible construction inputs.

## Exploded-view contract

An exploded view is a named presentation projection of the assembled component instances. It is composed of ordered steps, each identifying one or more stable component IDs and a presentation translation (and, only if needed later, a presentation rotation).

- A step may move a component or a group/subassembly.
- Multiple steps may accumulate for a component in a detailed view.
- The assembled placement is immutable from the perspective of the explosion definition.
- Explosion offsets are not physical dimensions, clearances, assembly tolerances or evidence about the real disassembly sequence.
- A primary complete-driver view and a more detailed motor/phase-plug view are intended, but numerical offsets and exact step ordering remain to be authored after the component registry and assembled placements are verified.

The first implementation will keep the explosion data model independent of FreeCAD's native Assembly workbench API. Once a live FreeCAD 1.1.3 instance is available, inspect and test the native exploded-view objects before writing any adapter that creates them.

## Current state

The initial pure-Python architecture is being introduced on a follow-on branch from the component-assembly branch. No component geometry has yet been extracted from the integrated macro in this increment, and no FreeCAD Assembly workbench object/API is claimed as implemented.


## Corrected modelling premise

The restructure starts from an existing, substantially constructed FreeCAD model. The flange (including bevel), aluminium cover, free-standing phase-plug approximation, motor/pole-piece representation with registration relief, three hidden-screw locations and outer case with provisional wall thickness already exist. These are preservation/extraction targets, not new component-building tasks.

The currently identified missing geometry is the dome/voice-coil former, the hidden screw solids and their coordinated hole/counterbore definition, and the terminal carrier PCB that receives the coil wiring and extends through the case slot.

Accordingly, the first migration activity is an object/feature ownership audit against the existing document and integrated macro. The first builder is selected from actual dependency structure and repeatable update safety, not from an assumption that the flange or phase plug must be drawn first. Existing geometry and assembled placements must be preserved through extraction.
