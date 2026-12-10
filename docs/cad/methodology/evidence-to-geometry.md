# Evidence-to-geometry reconstruction

_Status: provisional methodology_

## Feature-level reconstruction

A feature is reconstructed by relating a source observation to a geometric representation. The relationship should be explicit enough that another investigator can understand why the feature has its present form.

For each feature, record as applicable: source document and revision/date; page, figure, view or image identity; directly stated dimensions and units; visible but undimensioned geometry; inferred relationships or constraints; estimated values and their rationale; model feature(s) that represent it; and unresolved ambiguity or alternative interpretations.

A drawing view is a projection, not a complete three-dimensional description. Do not infer hidden geometry from a single view unless the inference is explicitly marked and justified.

## Uncertainty and adequacy

The target is not maximum geometric detail. It is a representation adequate for a stated question while preserving what the evidence cannot establish.

A model may contain source-defined dimensions, dimensions derived from other source-defined dimensions, estimated envelope geometry, deliberately omitted internal detail and alternative candidate interpretations. These categories may coexist in one model. A feature's uncertainty should not be hidden by the fact that FreeCAD requires a numeric value.

## Re-entry

When new evidence arrives, identify which features and downstream calculations depend on it. Preserve the previous model and result lineage; update the current projection without silently rewriting the historical basis.


## Model as a measurement-planning instrument

A parameterised reconstruction may be used to expose missing dimensions and observations, not only to represent known geometry. Maintain an explicit unknown register linking each unresolved parameter to the model features and investigative questions that depend on it. For each unknown, identify whether it can be resolved from existing source evidence, by non-invasive physical measurement, by another source, or only after disassembly.

Capture assembly-state observations before disturbing a physical unit where separation may obscure alignment, orientation, fastener positions, seams, gaps or other relationships. Disassembly should be considered only after a model-led gap analysis identifies decision-relevant unknowns and a unit-specific measurement procedure has been prepared.

## Separate physical reconstruction from alternative use

For a driver that may be reused in different acoustic configurations, distinguish the as-manufactured assembly from the electroacoustic mechanism and from candidate integration geometries. A housing, original horn or retaining feature must not silently become part of the reusable mechanism model. Preserve their interfaces and uncertainties explicitly. Alternative configurations (for example a custom horn or open-baffle integration) remain hypotheses until mechanical compatibility and acoustic behaviour have been investigated.
