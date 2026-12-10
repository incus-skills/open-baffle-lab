# Continuation — FT17H FreeCAD approach reassessment

_Date: 2026-12-10_  
_Working branch: `investigation/agent-ingress-ft17h-cad-continuity`  
_Context: follow-on to the initial macro-to-FreeCAD construction experiment; PR #58 remains draft/open during this work._

## Starting position

The FT17H investigation had a repository macro, `build_ft17h_envelope.FCMacro`, and a locally generated `.FCStd` document. The user clarified the provenance and purpose of the first model:

- The macro already existed in the Git repository and had been supplied as part of the prior workflow.
- The revolved profile was the user's suggestion to test macro generation through to a FreeCAD 3D representation.
- That experiment was not a settled choice of reconstruction method.
- The user then asked to reassess model generation using the affordances made visible by the external FreeCAD Scripts skill.

This clarification supersedes any interpretation that the revolved-profile method was selected as the definitive FT17H reconstruction strategy or originated from the external skill.

## FreeCAD execution observations

The user generated a new FreeCAD project from the existing macro and supplied the resulting FCStd and macro files in the conversation.

The user supplied the following FreeCAD console output:

```text
EnvelopeRevolution exists: True valid: True null: False
OuterMountingHolePocket exists: True valid: True null: False
```

This establishes that the two named objects existed in the generated document and exposed non-null shapes reported valid by FreeCAD's `Shape.isValid()` check.

The generated document and macro were also supplied for review in the conversation. The model is treated as a generated instance of the macro, not as an independent source of construction intent. The macro remains the reproducible source for this particular experiment.

These observations do not establish complete geometric correspondence to the physical FT17H. In particular, shape validity does not prove that every mounting dimension, through-cut, silhouette station or component interface matches the physical unit. Nor does the closed revolved proxy establish the internal horn passage, wall thickness, mass, acoustic loading or manufacturing construction.

The macro's existing status wording predates this execution. The macro itself is retained unchanged so the source used for the experiment remains identifiable; its historical status wording should not be mistaken for the current execution record.

## External capability reassessment

The `github/awesome-copilot#freecad-scripts` skill and its five bundled references were inspected through Skillselion MCP on 2026-12-10. Relevant affordances include:

- Sketcher geometry and constraints;
- Part edges, wires, faces, shells, solids and Boolean operations;
- Revolution, loft and sweep operations;
- BSpline curves and geometric interpolation;
- topology and shape inspection;
- FeaturePython parametric objects and document persistence.

These affordances widen the set of methods available for consideration. They do not determine which method is appropriate for the FT17H. The source's generic examples have not all been tested in FreeCAD 1.1.3 and are not adopted as project procedure merely by being catalogued.

The chronology is explicit: the user's revolved-profile suggestion and the macro experiment preceded retrieval of the external skill. The skill is relevant to the subsequent reassessment, not the origin of that experiment.

## Decision reached

The user agreed to adopt an **evidence-led, component-oriented modelling strategy** for the next FT17H reconstruction stage.

- Select modelling operations per physical feature, according to source evidence and geometry.
- Keep components separately identifiable where physical evidence supports their distinction.
- Do not assume that visual features necessarily imply separate manufactured parts.
- Preserve drawing dimensions, derived values, image-derived estimates, direct physical observations and unknowns as distinct evidence states.
- Do not fill unknown internal geometry to create a visually complete solid.
- Distinguish CAD validity from reconstruction validity.
- Keep the as-manufactured assembly, reusable electroacoustic mechanism and alternative acoustic integrations as separate concerns.

The existing revolved-envelope macro and FCStd remain a preserved workflow experiment. They are not discarded, but neither is promoted to the definitive model.

The detailed decision and provisional component strategy are recorded in [FT17H modelling strategy](../MODELLING-STRATEGY.md).

## Provisional component direction

| Feature | Candidate approach | Evidence / boundary |
|---|---|---|
| Mounting flange | Constrained Sketcher geometry, Pad, Pocket or equivalent native features. | First implementation target; drawing gives Ø87 flange and four Ø4.5 mm holes on Ø76 mm PCD. |
| Horn-incorporating case / rolled cage | Assess axial section, curves/BSplines, Revolution, Loft or surface/shell construction. | Select only after reviewing available views and profile evidence; do not presume tractrix conformity. |
| Rear housing | Separate section-based construction where symmetry is supported. | Keep distinct from the horn/case until boundaries are established. |
| Cover ring | Separate body/feature. | User identifies an adhesive-attached brushed-aluminium cover ring over three screws; dimensions remain unresolved. |
| Driver-to-horn joint | Separate reference geometry, later fastener features if supported. | Three-screw fastening role is user-described; exact positions and details remain unresolved. |
| Driver mechanism | Separate evidence-backed component representations. | Magnet/motor, aluminium dome diaphragm and bullet-shaped aluminium phase plug identified by user; dimensions and interfaces remain incomplete. |

These are candidate modelling routes, not validated feature choices or claims about manufacturing boundaries.

## Deferred acoustic-design perturbation

Alternative horn loading, including a longer tractrix or other flare, remains a future comparative investigation. It is deliberately deferred until the stock FT17H geometry and evidence-backed baseline have been reconstructed. No acoustic claim about the stock rolled cage is resolved by this CAD decision.

## Repository work in this continuation

- Added `docs/cad/investigations/fostex-ft17h-reconstruction/MODELLING-STRATEGY.md`.
- Added this continuation trace.
- Updated the continuation index to point to this trace as the latest handoff.
- Retained the existing construction macro and generated-model experiment without treating it as the adopted modelling method.

## Current limits and next action

The component strategy is agreed, but no new component-oriented FreeCAD model has yet been built. The next implementation step is to revisit the source drawing and photographs, then construct the mounting flange using constrained native FreeCAD features.

Before that implementation, verify the exact source dimensions and coordinate convention used by the flange sketch. Keep the four outer mounting holes distinct from the three image-derived inner fixing references. Record CAD and reconstruction validation separately.

No alternative horn profile, internal passage, acoustic loading model, physical measurement or disassembly is introduced by this continuation.
