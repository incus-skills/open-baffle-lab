---
name: fastener-interface-policy
description: Policy guidance for AI agents making CAD decisions about screws, fasteners, holes, counterbores, countersinks, threaded engagement, and provisional fastener placeholders. This is a decision policy, not a CAD operation skill.
---

# Fastener interface policy

## Purpose and authority

This is a **local policy skill** for agents working in this repository. It governs how fastener-related design decisions are framed, evidenced, represented and communicated. It does not teach a particular FreeCAD operation and does not grant a functional capability. Use the relevant FreeCAD or CAD-operation skill for execution.

Apply this policy before creating or modifying fastener-related geometry. The policy does not require every uncertain fastener question to be resolved before useful modelling can proceed.

The governing principle is:

> For new designs, define fastener interfaces from the specified fastener, mating components and joint function. For reconstruction, preserve source-defined and physically observed geometry; do not replace it with dimensions inferred from a plausible fastener. Keep inferred or selected fasteners explicitly provisional until evidence establishes them.

## 1. Distinguish design from reconstruction

### New design

Use a fastener-first, interface-driven approach. Begin with the intended joint and identify, where relevant:

- fastener family and standard;
- nominal size, thread pitch and thread class/tolerance;
- head type and relevant head dimensions;
- shank or shoulder geometry;
- receiving component and whether it is threaded, tapped, or a clearance passage;
- joint function, clamping arrangement and expected loading;
- required clearance, engagement length and available material thickness;
- head seating, recess, tool access, assembly direction and service access;
- washers, inserts, nuts, spacers or other intervening components.

The fastener and mating components together define the interface. Do not treat a hole as an isolated cylinder.

### Reconstruction

Do not infer the original fastener specification solely from a hole diameter, recess, visual resemblance or common practice.

Preserve the hierarchy of evidence:

1. Explicit source dimensions and specifications.
2. Direct observations or measurements of the physical component, with method and uncertainty recorded.
3. Derived geometry whose inputs and method are explicit.
4. Inference from relationships, standard practice or visual evidence.
5. Provisional placeholders selected to enable a useful model.

A lower-ranked inference must not silently overwrite a higher-ranked source dimension or observation. If sources conflict, preserve the conflict and investigate it; do not average or silently choose.

## 2. Keep hole features geometrically distinct

Use precise terminology:

- **Clearance/through-hole:** passage through which the fastener shank passes. Its diameter and clearance class are separate from the screw's nominal thread size.
- **Tapped/threaded hole:** receiving feature intended to engage a specified thread. Record thread standard, nominal size, pitch, class and engagement depth as applicable.
- **Counterbore:** cylindrical, typically flat-bottomed recess that accommodates a non-countersunk head or other cylindrical feature.
- **Countersink:** conical seat intended to mate with a correspondingly tapered head or component.
- **Chamfer/entry relief:** local edge break or lead-in; not automatically a head seat.
- **Spotface:** shallow machined flat seating surface; do not conflate it with a deep counterbore.

A cylindrical or flat-bottomed head does not become a countersunk head merely because its recess is sometimes informally called a countersink. Model the observed or specified seat geometry.

## 3. Treat FreeCAD standards and features as sources of candidate geometry

FreeCAD PartDesign Hole and other native features may provide standard-based thread, clearance, counterbore or countersink options. Their values are candidate geometry derived from the selected configuration and available standards tables.

Agents must:
- select the feature that matches the actual joint geometry;
- verify the selected standard, size, clearance class, head type and dimensions;
- inspect the resulting geometry and its editable feature parameters;
- avoid claiming that a feature's default values prove the physical fastener identity;
- use a separate Pocket or other explicit feature if the required geometry is not faithfully represented by the Hole tool.

A standard selection is not evidence that the original manufacturer used that standard.

## 4. Placeholders are legitimate, but must remain placeholders

A provisional fastener may be selected to explore packaging, clearances, assembly access, a parametric interface or a candidate design. For example, an **M4 socket-head cap screw** may be used as a candidate to develop a counterbore and assembly envelope.

That selection must not be represented as an established fact unless evidence supports it.

For every placeholder, record as applicable:

- parameter or feature being provisionally defined;
- placeholder value and units;
- candidate identity (for example, M4 socket-head cap screw);
- why the placeholder was selected and what question it enables;
- status: provisional/assumed, not source-defined or physically verified;
- provenance or standard reference for candidate dimensions;
- dependent geometry/features that inherit its provisional status;
- evidence or decision required to confirm, replace or remove it.

Keep the value easy to change. Prefer named parameters, expressions, a spreadsheet, a configuration object or a clearly isolated feature over unexplained hard-coded dimensions. Do not claim a spreadsheet drives geometry unless an explicit dependency does so.

Do not block unrelated modelling merely because a fastener is unresolved. Propagate uncertainty to dependent geometry and outputs instead. If the unresolved fastener changes a critical interface or makes the model misleading, pause that affected operation and state why.

## 5. Status and provenance propagation

Keep these states distinguishable in records and model annotations:

- **Source-defined:** explicitly specified in an identified drawing, datasheet or standard.
- **Physically observed/measured:** established from an identified physical item using a recorded method.
- **Derived:** calculated from identified inputs and a reproducible method.
- **Inferred:** interpretation supported by evidence but not directly stated or measured.
- **Provisional placeholder:** selected to permit exploration; not an established physical or design requirement.
- **Unresolved:** no defensible value or selection yet.

A feature that depends on a provisional fastener parameter is itself provisional with respect to that dependency. This does not invalidate unrelated source-defined dimensions or independently verified geometry. Preserve parameter-level status rather than assigning one blanket confidence label to an entire part.

## 6. FT17H reconstruction application

For the current Fostex FT17H flange reconstruction:

- The four outer through-holes are drawing-defined as Ø4.5 mm. Preserve that diameter.
- The physical flange has a cylindrical, flat-bottomed counterbore rather than a conical countersink, according to the user's physical observation.
- The screw head is described as non-tapered.
- The exact fastener identity and counterbore diameter/depth have not yet been established.
- An M4 socket-head cap screw may be represented as a **candidate placeholder** for interface exploration only. It is not a confirmed Fostex fastener specification.
- Do not convert the Ø4.5 mm source-defined through-holes into threaded holes or alter their diameter to match a candidate fastener.
- Keep counterbore dimensions provisional until measured from the physical part or supported by reliable source evidence.
- The three inner fixing features are a separate unresolved interface; do not assume they share the outer-hole fastener specification.

The flange's existing 3 mm thickness is also a provisional modelling value, not a drawing-defined dimension. Its status must remain separate from the fastener placeholders.

## 7. Agent decision procedure

Before changing fastener-related CAD geometry:

1. Determine whether the task is a new design, reconstruction, or a mixed case.
2. Identify the joint and mating components, not just the hole.
3. Locate source dimensions and physical observations; preserve their provenance.
4. Identify the actual fastener if specified. If it is not specified, decide whether a placeholder is useful.
5. Distinguish through-hole, thread, counterbore, countersink, chamfer and spotface requirements.
6. Choose a native CAD feature that expresses the intended geometry.
7. Keep candidate parameters editable and label provisional values.
8. Propagate status to dependent features and records.
9. Validate the model operation separately from design adequacy and physical correspondence.
10. Record unresolved questions and what evidence would resolve them.

Do not infer physical truth from successful CAD recompute, a standard-library entry, a visually plausible fit or an AI-generated suggestion.

## 8. Communication requirements

When reporting a fastener-related model:
- state what is source-defined, observed, derived, inferred and provisional;
- identify candidate fasteners as candidates, not facts;
- distinguish geometry successfully created from geometry verified against the physical item;
- identify unverified dimensions and dependencies;
- explain what evidence would promote a placeholder to a confirmed specification.

The objective is not to eliminate uncertainty before modelling. It is to make uncertainty visible, localised, revisable and reconstructable.
