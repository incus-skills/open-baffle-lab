# Continuation — FT17H modular assembly and parameterized component architecture

_Date: 2026-12-11_  
_Branch: `investigation/ft17h-modular-assembly`  
_Base: `investigation/ft17h-front-case-profile-scaffold`  
_Task: establish a non-destructive component architecture, parameter/evidence model and presentation-only exploded-view foundation.

## Governing user direction

The previous session became stuck repeatedly representing the mounting flange rather than progressing to a complete assembly. The new project context must prevent that collapse.

The user confirmed the key modelling principle to carry forward:

> We are constructing a parameterized model for each component. Some parameters are preliminary placeholders so the model can be constructed and revised with accurate measurements later.

This is the governing rule for the restructure. A preliminary parameter is a legitimate, explicitly identified model input. It is not a reason to defer the component or classify its geometry as absent. Each component should be constructed from named parameters with units, provenance, evidence status and dependency information. Later measurement should revise parameter values and recompute dependent geometry, not require rewriting the builder.

Geometry state and parameter certainty are independent:
- a constructed component can contain preliminary dimensions;
- an approximation can be a real, separately represented assembly component;
- an unknown parameter must not be silently treated as zero;
- derived values must not appear more certain than their inputs;
- missing geometry remains distinguishable from constructed geometry with uncertain dimensions.

## Actual modelling status clarified by the user

Already constructed:
- free-standing phase-plug approximation;
- aluminium cover;
- mounting flange including bevel;
- locations of the three hidden screws;
- motor and pole piece with registration relief;
- outer case with provisional wall thickness;
- associated reference/registration geometry and other details present in the integrated macro.

Not yet drawn:
- dome and voice-coil former;
- hidden screw solids and their coordinated hole/counterbore geometry;
- terminal carrier PCB, which receives coil wiring and extends through the slot in the case.

The three hidden screw locations are distinct from the four flange mounting holes. The PCB is an interface component: board, seating, case slot and coil-lead route must be treated as a coordinated relationship.

The existing geometry is to be preserved and modularised, not redrawn as a new exercise. In particular, the flange and phase plug are extraction targets, not a repeated first modelling task.

## Architecture decisions

- Component builders own parameterized geometry and update only their own objects.
- Parameter records separate value, unit, provenance, epistemic status and dependencies.
- The registry identifies components and their geometry state; it does not embed dimensions.
- Assembly composition places component instances and records interfaces without duplicating geometry definitions.
- Assembled placements remain separate from presentation-only exploded offsets.
- The integrated macro remains a regression/reference implementation until extracted builders reproduce its assembly.
- Preliminary parameter values are allowed throughout the construction process and should be revised in place as evidence improves.

## Repository work

PR #64, [Establish modular FT17H assembly and exploded-view architecture](https://github.com/incus-skills/open-baffle-lab/pull/64), establishes the follow-on branch and initial architecture. This continuation records the intended parameterized construction contract and corrects the previous risk of treating uncertainty as a construction blocker.

The component inventory distinguishes constructed, approximate, provisional and absent geometry. The assembly README now states the parameter revision contract. A FreeCAD-independent parameter record is introduced separately from component identity and geometry.

## Current implementation boundary

The branch contains architecture/data-model scaffolding, not extracted component builders. No live FreeCAD document audit, native exploded-view object creation, FreeCAD recompute, shape validation, save/reopen test or physical verification is claimed.

The prior integrated macro remains unchanged. Its destructive full-document replacement behaviour is not an acceptable component-builder update strategy.

## Next work

1. Inspect the saved FreeCAD document and integrated macro; record exact object names, types, feature dependencies, placements and ownership.
2. Reconcile the component registry with the actual geometry objects and identify parameter sets for each component.
3. Extract existing geometry into parameterized builders, preserving shapes, feature history and placements. Select the first builder from the actual dependency graph and safe ownership boundary.
4. Construct the genuinely missing dome/former, hidden screw geometry and terminal carrier PCB using preliminary parameters where necessary.
5. Compose and validate the complete assembly; only then assign exploded-view movement steps and investigate native FreeCAD 1.1.3 exploded-view support.
6. Test repeated component updates to prove that non-owned objects and sibling components remain unchanged.

The immediate success criterion is forward progress toward a complete assembly, not repeated refinement of one already constructed part.
