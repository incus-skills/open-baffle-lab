# FreeCAD development workflow — live-document iteration and reproducible macros

_Status: adopted development approach; live RPC execution depends on the FreeCAD RPC/NEKA MCP connection being available to the acting agent._

## Purpose

The FT17H reconstruction supports two complementary development modes:

1. **Live-document, agent-driven iteration** — the preferred mode for exploration, diagnosis, feature development and validation.
2. **Macro-driven reconstruction** — the reproducible build mode used to create or regenerate a known model state.

These are alternatives for how a modelling change is developed, not competing definitions of the model. The macro is not the mandatory interface for every edit, and writing a macro followed by asking the user to run it and relay console output is not the default development loop.

The FreeCAD RPC/NEKA MCP connection and the FreeCAD Scripts skill are intended to let an agent work against the active FreeCAD document and undertake the recursive inspect–modify–recompute–test cycle directly.

## Mode A — live-document, agent-driven iteration

Use this mode when the FreeCAD session and RPC/NEKA MCP tools are available to the agent.

### 1. Establish the live state

- Identify the active document and its saved path/state.
- Enumerate the document tree, Bodies, Groups, sketches, PartDesign features, reference geometry and dependency links.
- Inspect the relevant feature's actual properties, enumeration values, support/profile links, placement, attachment and visibility.
- Record the current shape state: null/valid status, shape type, solids, volume, area, bounding box and relevant subshape/topology information.
- Identify whether the document corresponds to the current repository macro revision. Do not assume that it does.

### 2. Form a testable diagnosis

Relate the observed state to the intended geometry and source evidence. Distinguish an incorrect feature definition, a placement or orientation error, a failed or stale recompute, a valid feature that cuts/adds the wrong amount of material, a visual presentation issue, and an unresolved or conflicting source dimension.

Do not infer success from a feature's State alone. A valid solid can still be geometrically wrong.

### 3. Make a bounded edit

- Preserve the existing document and component structure.
- Prefer the smallest reversible change that tests the diagnosis.
- Avoid rebuilding the whole assembly to fix one feature.
- Keep uncertain parameters and their provenance explicit.
- Where a change could destroy or substantially alter geometry, save a working copy or capture the pre-change state first.

### 4. Recompute and inspect

After each meaningful change, recompute the document; inspect feature errors and dependency states; compare pre/post volume and bounding dimensions; test solid count and shape validity; inspect affected faces, edges, openings, clearances and component relationships; and use orthogonal and section views where the drawing constrains them.

A successful recompute is not equivalent to dimensional or physical conformance. Record each validation claim at the level actually tested.

### 5. Iterate from observed results

Use the new live state to choose the next test. Do not ask the user to copy console commands or relay routine diagnostics when the agent can obtain those results through RPC. Ask the user for visual judgement only where the decision genuinely depends on comparison with the source drawing, photographs, physical part or an intended design choice.

### 6. Persist the validated result

Once a live edit is understood and validated, transfer the change into the canonical macro or other reproducible build definition; ensure a fresh macro build represents the same intended geometry; update the component record, evidence ledger and continuation trace; distinguish live-document validation from clean-build validation; and record the FreeCAD version, document identity, relevant object names, changed properties, recompute outcome and measured geometry.

Do not silently copy an unvalidated live experiment into the canonical macro.

## Mode B — macro-driven reconstruction

Use this mode when creating a new document, when the construction is already sufficiently understood to encode declaratively, for clean-build regression checks, or when live RPC is unavailable.

The macro should create the component and feature structure deterministically; expose assumptions and evidence status; use stable object names and meaningful labels; include geometry checks that test the intended result, not only non-null/valid shape status; avoid silently resolving contradictory dimensions; and report failures with enough context to diagnose them.

The macro is a build artefact and regression fixture. It should not force every exploratory edit through a full-document rebuild.

If RPC is unavailable, a macro may be used as a fallback execution route, but the limitation should be explicit. Do not present a user-mediated macro/console exchange as equivalent to agent-controlled recursive iteration.

## Evidence and provenance rules

Keep API/property correctness, CAD validity, geometric correctness, drawing correspondence and physical correspondence distinct. A claim at one level does not establish the next. Record provisional values as provisional and preserve the source, derivation and uncertainty. Framework-generated geometry must remain challengeable by the source observations.

## Application to the FT17H assembly

The flange mounting-hole problem illustrates why live iteration is preferred. The active PartDesign Hole feature exposed actual values and a negligible removed volume, showing that the problem was not merely a display issue. The appropriate next action is to inspect and correct that live feature, recompute and measure the result, then encode the verified settings in the macro. Repeatedly revising a macro from assumptions and asking the user to run it is not the intended primary loop.

The current assembly macro is also an incomplete projection of the established component inventory. Its contents must be audited against the component record before it is treated as the canonical assembly build. Drive-unit registration geometry and the raised horn-mouth rim are not equivalent to the corresponding physical components.

## Tooling boundary

The FreeCAD Scripts skill supplies API and modelling guidance; it does not itself connect to a running FreeCAD session. Live iteration requires an available, authenticated FreeCAD RPC/NEKA MCP tool path. If that path is absent from the acting agent's tool environment, the agent must say so plainly and must not claim to have inspected, edited or validated the live document.
