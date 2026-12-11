# Continuation — FT17H modular assembly and exploded-view foundation

_Date: 2026-12-11_  
_Branch: `investigation/ft17h-modular-assembly`  
_Base: `investigation/ft17h-front-case-profile-scaffold` (component-assembly work)  
_Task: establish a non-destructive component architecture and a presentation-only exploded-view model before extracting the integrated macro.

## Starting position

PR #62 contains the current integrated FT17H assembly macro, `build_ft17h_component_assembly.FCMacro`. Its scope includes the flange, aluminium cover, first-pass horn wall, front and rear case geometry, phase-plug bullet/supports/carrier, carrier surround, initial motor-front/rear-envelope representation, terminal-board placeholder and reference features. The PR description records FreeCAD 1.1.3 execution, recompute, shape validity, fit, save/reopen and drawing/photo comparison as pending.

The integrated macro is therefore a useful source and regression reference, but it is not yet a modular builder architecture. Inspection of its opening document setup also confirms that it closes an existing document with the same name before creating a new one; that full-document replacement behaviour must not be carried into component-level builders. The previous proposed directory tree was illustrative; this continuation records the first repository implementation of the architecture.

## User direction

The user asked to integrate an exploded view for the assembly, then directed that the repository and continuation trace be updated and the restructure begun.

The selected design distinction is:

- assembled placements describe the physical model configuration;
- exploded offsets describe presentation-only displacement;
- component geometry and feature histories belong to component builders;
- assembly composition owns component instances and relationships, not duplicate geometry definitions.

A primary complete-driver exploded view and a secondary motor/phase-plug detail view are planned. The movement sequence and numeric offsets are not yet assigned.

## Repository inspection

Inspected PR #62 and its changed-file inventory, including the current integrated macro, component assembly reconstruction record, FreeCAD README and 2026-12-11 component-assembly continuation.

The current PR description identifies the initial motor representation and terminal-board breakout. It also records the distinction between the 24.7 mm image-registered motor fixing pattern, the separate ~7.1 mm central drawing feature and the four flange mounting holes. Those distinctions must survive extraction.

The existing FreeCAD README describes the macro as a single document generator. The component assembly record contains the wider component coverage audit and interface relationships; it remains the source for geometry/evidence interpretation during extraction.

## Branch and files added

Created `investigation/ft17h-modular-assembly` from the component-assembly branch. PR #62's existing branch and integrated macro are left unchanged.

Added:

- `freecad/assembly/README.md`: component-builder, composition, placement, evidence and exploded-view responsibility boundaries; staged non-destructive migration contract.
- `freecad/assembly/component-inventory.md`: stable intended component IDs mapped to the current integrated macro's representations and extraction boundaries.
- `freecad/python/ft17h/__init__.py`
- `freecad/python/ft17h/component_registry.py`: stable component identities and parent relationships; no geometry or dimensions.
- `freecad/python/ft17h/interfaces.py`: named flange/cover, horn/case, phase-plug clamp-stack, motor fixing, lead/terminal and case-joint relationships.
- `freecad/python/ft17h/placements.py`: pure translation helpers that keep assembled and presentation transforms distinct.
- `freecad/python/ft17h/exploded_views.py`: FreeCAD-independent data model for named views and ordered movement steps, with validation and accumulated per-component presentation offsets.
- `freecad/tests/test_assembly_architecture.py`: standard-library tests for registry consistency, interface participants, exploded-step accumulation and unknown-component rejection.

The two named view definitions currently have empty step lists. This is intentional: component identity and assembled placement need to be verified before presentation vectors are assigned. No arbitrary offsets are being represented as physical dimensions.

## API boundary

The exploded-view data model deliberately does not instantiate FreeCAD Assembly workbench objects. No live Neko/FreeCAD MCP instance is exposed to this session, so the native 1.1.3 object/property and Python creation APIs have not been inspected or exercised here.

The next live-instance investigation must inspect native exploded-view creation, step/group semantics, persistence, and TechDraw projection behaviour before a FreeCAD adapter is written. The pure-Python representation remains useful independently and can later be mapped to the native feature if its API supports the required semantics.

## What has not yet changed

- The integrated assembly macro has not been edited or deleted.
- No component geometry has yet been extracted into independent builder modules.
- No component-specific macro launchers have been added; an entry point will be added only when it invokes a real builder with a defined object-ownership boundary.
- No FreeCAD document or native exploded view has been generated in this session.
- No FreeCAD execution, recompute, topology, fit, persistence or visual validation is claimed.
- The current registry and interface records are architectural scaffolding, not a declaration that every listed interface is dimensionally resolved.

## Review handoff

Opened draft follow-on [PR #64 — Establish modular FT17H assembly and exploded-view architecture](https://github.com/incus-skills/open-baffle-lab/pull/64), based on the component-assembly branch. PR #62's integrated assembly work remains the parent contribution; this branch does not modify its macro.

## Resume from

1. Run `python tests/test_assembly_architecture.py` from the FreeCAD source directory using the Python version bundled with FreeCAD 1.1.3. The test script is authored but has not yet been executed in this session.
2. Inspect the full integrated macro and record its exact FreeCAD object names, ownership boundaries and dependency graph before extraction.
3. Choose a bounded pilot builder (flange or phase-plug subcomponents are candidates because they already have independent construction experiments). Preserve stable document object names and prove that rerunning the builder leaves unrelated siblings intact.
4. Obtain live FreeCAD 1.1.3/Neko access and inspect the native Assembly exploded-view API. Compare the native behaviour with the presentation-only data model before implementing an adapter.
5. Only after assembled placements and component identities are stable, author the primary and detail exploded sequences and verify that switching views never alters the assembled state.


## User clarification — actual modelling status

The user clarified that most of the parts listed above have already been constructed. The work is not at the stage of creating the flange, cover, phase plug, motor/pole piece or outer case from scratch.

Already constructed:
- the phase plug as a free-standing approximation;
- the aluminium cover;
- the mounting flange, including its bevel;
- the locations of the three hidden screws;
- the motor and pole piece, including the registration relief;
- the outer case with provisional wall thickness;
- the associated reference/registration geometry and other assembly details already present in the integrated macro.

Not yet drawn:
- the dome and voice-coil former;
- the screws themselves, together with the coordinated hole/counterbore geometry they define;
- the terminal carrier PCB, to which the coil is wired and which extends through the slot in the case.

The screw status must be represented carefully: the three hidden screw locations are already identified, but the fastener solids and final coordinated hole/counterbore definition are outstanding. Do not conflate these with the four flange mounting holes.

The terminal PCB is not merely a loose board placeholder to add at the end. It is an interface component: it receives the coil wiring and passes through the slot in the case. Its seating, board geometry and lead routing must be represented together.

This clarification supersedes the earlier extraction suggestion that the flange or phase plug should be treated as initial new construction. They are existing geometry to preserve and modularise. The phase plug is an approximation, but it is already free-standing.

## Corrected next implementation step

Begin with a source-to-component ownership audit of the existing integrated macro and saved FreeCAD document. Capture exact object names, types, feature dependencies, placements and current state. Then extract the already constructed geometry into independent builders without changing shape or placement. The missing dome/former, screw geometry and PCB should be explicit incomplete registry entries; they do not block extraction of the existing components.

The immediate pilot should be chosen from the actual dependency/object tree. Do not assume the flange is the first builder merely because it is geometrically simple: choose a component whose existing feature history can be isolated without rebuilding or perturbing sibling geometry.

The acceptance criterion for the first extraction is preservation: the modular builder must reproduce the existing component's geometry and placement, and repeated execution must leave every non-owned object unchanged.
