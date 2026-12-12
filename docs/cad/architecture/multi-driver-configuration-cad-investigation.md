# Multi-driver configuration CAD architecture — investigation note

## Context

The Fostex FT17H is not the whole first open-baffle-lab loudspeaker. It is the high-frequency driver in the initial three-driver projection:

- Alpha-15A — bass
- Beta-12LTA — midrange
- Fostex FT17H — high frequency

More CAD model material is available for the Alpha-15A and Beta-12LTA than is currently available as reliable dimensional CAD evidence for the FT17H. This asymmetry may usefully perturb the CAD workflow before it becomes fixed around the FT17H investigation.

The initial three-driver set is an experimental configuration, not a permanent project identity or a constraint on future driver count, topology or replacement.

## Architectural distinction to preserve

Do not make the FT17H component tree the project-wide CAD architecture. Keep at least three different concerns distinguishable:

1. **Driver/component definition** — a driver-specific model, its parts, parameters, evidence, interfaces and uncertainty. A driver may be represented by original parametric builders, imported supplier CAD, a neutral exchange model, or a hybrid. Imported geometry does not become measured truth merely by being detailed.
2. **Reusable mechanical/interface definitions** — shared fastening, mounting, datum, clearance, baffle-interface and other contracts where they genuinely recur. Do not force superficially similar driver interfaces into one generic part or parameter set.
3. **Loudspeaker configuration/assembly** — a particular arrangement of driver instances, baffle(s), mounting positions, orientation, spacing, mechanical hardware and other configuration-specific relationships. This layer composes driver definitions; it should not duplicate their internal geometry.

A configuration may instantiate multiple copies of one driver, different driver types, or a changed driver set. Driver count and assignment should be configuration data rather than assumptions embedded in a single assembly builder.

## Candidate conceptual structure (not yet an adopted directory schema)

```text
cad/
  drivers/
    fostex-ft17h/
      source-models/
      evidence/
      parameters/
      components/
      tests/
    eminence-alpha-15a/
      source-models/
      evidence/
      parameters/
      components/
      tests/
    eminence-beta-12lta/
      source-models/
      evidence/
      parameters/
      components/
      tests/
  interfaces/
    fasteners/
    baffle-mounting/
    datums-and-clearances/
  configurations/
    first-open-baffle-three-way/
      configuration/
      assembly/
      placement/
      validation/
```

This is an exploratory map of responsibilities, not an instruction to create all directories now. Retain the existing FT17H paths until a cross-driver inventory demonstrates the right common structure. Avoid a bulk move or premature abstraction.

## Build and validation implications

- Driver builders remain independently executable and testable.
- Assembly composition consumes driver component handles and declared interfaces, not private geometry internals.
- Each placed driver instance has an identity, configuration parameters and placement transform; multiple instances can refer to one driver definition without duplicating its source.
- Imported CAD should retain original file, supplier/source, revision, licence/redistribution status, units, coordinate convention, conversion history and known omissions.
- Compare supplier CAD against independent dimensions, drawings and physical observations. Record the scope and tolerance of any comparison.
- Validate each driver locally before configuration-level checks.
- Configuration validation checks mounting compatibility, envelope collisions, clearances, fastener engagement and baffle interaction without implying acoustic integration is solved.
- Acoustic/electrical relationships remain linked evidence and configuration concerns, not geometry hidden inside driver builders.
- A driver can have multiple model fidelities: imported envelope, parametric reconstruction, detailed internal model. Preserve their lineage and do not collapse them into one supposedly definitive solid.

## Questions for the next reconstruction

1. What native and exchange formats exist for the Alpha-15A and Beta-12LTA models, and what are their provenance and redistribution terms?
2. Which model features are dimensioned, which are supplier approximations, and which require physical verification?
3. Which mounting, datum and clearance contracts are genuinely shared across drivers?
4. Does the first configuration use one continuous baffle or separate baffles, and what mounting/placement relationships follow?
5. Which configuration-level properties should be parameterised (driver count, type, orientation, position, baffle assignment) rather than fixed in code?

## Current status

This note records an architectural perturbation for investigation. It does not authorise a new project-wide CAD schema, migration of existing FT17H files, or acceptance of supplier CAD as authoritative physical geometry. The immediate FT17H motor/surround validation remains a bounded component-level workstream.
