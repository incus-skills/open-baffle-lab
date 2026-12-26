# 2026-12-12 — Provisional parameter policy

## Working principle

The user clarified that a value may be included provisionally so parametric construction can continue, with later correction in response to competing constraints or better measurements. Inclusion of a numeric value is not itself a claim of precision.

The policy formulation adopted here is:

> Permit provisional values to keep the model useful; make their provisional status, provenance, purpose, dependencies and revision path explicit.

A placeholder is an intentional modelling instrument. It can enable topology construction, interface exploration, packaging, dependency analysis, comparison, parameter sweeps or partial simulation while the final value remains unknown. It should not be omitted solely because it is not yet measured, and it should not become indistinguishable from a measured, source-defined, accepted or manufacturing value.

## Repository changes

- Added [Provisional Parameter Policy](../../../../../skills/provisional-parameter-policy/SKILL.md), defining status vocabulary, selection rationale, purpose, provenance, editability, dependency-specific status propagation, revision/promotion/retirement and communication.
- Updated `AGENTS.md` to adopt the policy for repository contributors and agents across CAD, calculations, simulations and parameterised work.
- Updated [Agent Handoff and Continuation](../../../../../skills/agent-handoff-continuation/SKILL.md) to require the policy during parameter selection and handoff.
- Updated [FT17H Modelling Strategy](../../MODELLING-STRATEGY.md) to state explicitly that provisional values may keep construction moving and are not claims of precision.
- No component parameter values, CAD builders, geometry or tests were changed in this policy increment.

## Operational interpretation

A parameter may be:
- provisional as a construction seed;
- estimated or image-derived by a stated method;
- derived from inputs whose own status remains provisional;
- accepted for a bounded prototype/design purpose without becoming a physical measurement.

Status is parameter- and dependency-specific. A dependent feature inherits provisional status with respect to the provisional input, but unrelated verified or source-defined properties are not downgraded. Exact arithmetic and CAD recompute do not upgrade evidence quality.

The policy does not require invented uncertainty intervals. Qualitative uncertainty is appropriate when the evidence cannot support a numerical interval. Nor does it require stopping unrelated work: pause only an affected operation where the unresolved value makes the result misleading, unsafe, irreversible or unable to satisfy a critical interface.

## Validation and limits

This is a documentation/policy-only change. No FreeCAD geometry was regenerated and no CAD test is claimed as having run. Review should check the policy's application to existing parameter records and builder metadata in a subsequent bounded pass; do not mechanically relabel every existing numeric parameter without inspecting its provenance.

## Resume point

Apply the policy prospectively to new and materially revised parameters. During later component reviews, check that each provisional parameter is editable, labelled, traceable and linked to its dependencies and revision conditions. Preserve existing values unless a specific evidence or constraint review justifies changing them.
