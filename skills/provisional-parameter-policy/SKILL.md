---
name: provisional-parameter-policy
description: Repository policy for using provisional parameter values to keep models constructible while preserving uncertainty, provenance, dependencies and revision conditions.
---

# Provisional parameter policy

## Purpose and governing principle

A parametric model often needs a numeric or otherwise selected value before the corresponding physical quantity, design choice or interface is fully established. **A provisional value is an intentional modelling instrument, not a claim of precision or truth.**

A placeholder may be introduced so construction, comparison, dependency analysis, packaging checks, interface exploration or a useful partial simulation can continue while evidence is incomplete. It may later be revised because of a new measurement, a competing constraint, a better interpretation, a changed component, or a deliberate design decision.

Do not omit a useful feature or halt unrelated model development merely because its final value is unknown. Equally, do not allow the placeholder to become indistinguishable from a measured, source-defined, accepted or manufacturing value.

The governing discipline is:

> Permit provisional values to keep the model useful; make their provisional status, provenance, purpose, dependencies and revision path explicit.

## 1. Status is not precision

A numeric value does not imply precision. The number of decimal places, the fact that a CAD kernel requires a number, a successful recompute, or a visually plausible result does not upgrade its epistemic status.

Use explicit status labels. Recommended vocabulary:

- **Provisional placeholder** — selected to enable construction or investigation; not established as the physical or accepted design value.
- **Estimated** — approximate value inferred by a stated method from incomplete evidence; retain the method and uncertainty.
- **Image-derived** — extracted from image/raster evidence; state the image, landmarks/edges, registration, scale basis and limitations.
- **Measured** — obtained from a physical or experimental measurement; record method, instrument, conditions, uncertainty and date where available.
- **Source-defined** — explicitly stated by an identified drawing, specification, datasheet or standard.
- **Derived** — calculated from identified inputs and an explicit reproducible relationship; its status is bounded by its inputs.
- **Inferred** — interpreted from evidence or relationships but not directly stated or measured.
- **Accepted design value** — explicitly adopted for a defined design purpose; acceptance does not make it a physical measurement.
- **Unresolved** — no defensible value or selection has yet been made.

These labels may be combined where needed, such as `provisional / image-derived`, `provisional / estimated` or `derived from provisional inputs`. Avoid a single undifferentiated confidence score when parameter-level status can be retained.

## 2. Record the purpose and selection basis

For each material provisional parameter, record as applicable:

- stable parameter name and value;
- units and coordinate/reference convention;
- explicit status (provisional/placeholder);
- source or provenance, including artifact identity/revision/date;
- selection method or rationale (for example, by-eye seed, image-space estimate, convenient construction seed, interface closure, or a competing-constraint trial);
- intended purpose and the modelling question it enables;
- known uncertainty, ambiguity or range, where defensible;
- assumptions and constraints that bound its use;
- dependent parameters, features, interfaces and outputs;
- evidence, constraint or decision that could revise, confirm or retire it.

A provisional value need not have a defensible statistical uncertainty interval. Do not invent one merely to make the record look quantitative. State the uncertainty qualitatively when that is all the evidence supports.

## 3. Keep values editable and relationships explicit

- Put provisional values in named parameters, a spreadsheet, configuration object or another clearly inspectable source; avoid unexplained literals embedded in geometry operations.
- Prefer one authoritative parameter and explicit equations/expressions for dependent values over duplicated independent inputs.
- Distinguish a value entered to seed construction from a value derived from other parameters.
- If competing constraints require a value to change, record the constraint conflict and resulting change; do not silently tune geometry until it looks plausible.
- A placeholder can be replaced, constrained, parameterised as a range or retired. Preserve the prior value and rationale in history when the change is consequential.
- Do not claim a spreadsheet, parameter record or configuration drives geometry unless an actual dependency exists.

## 4. Propagate status locally through dependencies

A feature or result that depends on a provisional parameter inherits provisional status **with respect to that dependency**. This does not invalidate unrelated source-defined dimensions, independently measured features or verified relationships.

Record dependency-specific status rather than assigning one blanket confidence label to an entire component. Where practical, expose parameter provenance/status in CAD properties, evidence tables, reports and exported data so downstream users do not lose the distinction.

Derived values inherit the limitations of their inputs. For example, an exact calculation from two provisional inputs is still a derived provisional value; arithmetic precision is not evidence precision.

## 5. Keep modelling moving without laundering uncertainty

- Continue with a provisional value when it enables useful construction and does not conceal a decision-critical incompatibility.
- Model topology and relationships even when dimensions are placeholders, where doing so is useful and the feature identity is sufficiently supported.
- Use parameter sweeps, ranges or alternative configurations when competing constraints are better explored as alternatives than collapsed into one selected value.
- Keep placeholder geometry visually or semantically identifiable where confusion with verified geometry is likely.
- Pause only the affected operation when an unresolved value makes the result misleading, unsafe, irreversible, or incapable of satisfying a critical interface; unrelated work may continue.
- Do not present placeholder-driven fit, clearance, stress, acoustic, thermal or manufacturing results as validated merely because the software produced an output.

## 6. Promotion and revision

A provisional parameter may be promoted, revised or retired only when the basis is recorded. Promotion may follow:
- a traceable physical measurement;
- an explicit source specification;
- a reproducible derivation from sufficiently established inputs;
- an authorised design decision for a defined implementation.

Promotion is scoped. A value accepted for a prototype, fit study or one configuration is not automatically a universal physical specification or manufacturing tolerance.

When revising a value:
1. preserve the previous value/status and its reason where consequential;
2. identify the new evidence or constraint;
3. state which dependent geometry/results changed;
4. recompute or revalidate affected interfaces and outputs;
5. distinguish the new parameter status from the validation status of the resulting model.

## 7. Communication

When reporting a model or analysis, state what is provisional and why it is present. Do not repeatedly caveat every use of a known placeholder, but ensure a reader can discover its status at the point of use and trace its provenance.

Use wording such as:
- "provisional construction value, retained to keep the parametric model constructible";
- "image-derived estimate used as a revisable seed; not a calibrated physical dimension";
- "derived from provisional inputs; result remains provisional";
- "accepted for this prototype configuration; not a measured stock dimension".

Avoid wording that implies false certainty, such as "measured" or "precise", unless the evidence supports it.

The objective is not to eliminate uncertainty before modelling. It is to make uncertainty visible, localised, useful and revisable while preserving the ability to continue the investigation.
