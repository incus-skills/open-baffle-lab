# Multi-driver configuration CAD architecture — investigation note

_Status: architectural investigation; no project-wide CAD schema adopted_

## Context

The first open-baffle-lab loudspeaker projection contains three drivers:

- Eminence Alpha-15A — bass
- Eminence Beta-12LTA — midrange
- Fostex FT17H — high frequency

The FT17H is one driver-specific reconstruction, not the whole loudspeaker. The Alpha-15A and Beta-12LTA have different available CAD/source-model material and different evidence maturity. This asymmetry is a reason to test the workflow across drivers before making the FT17H folder structure universal.

The initial three-driver configuration is a project configuration, not a permanent constraint on driver count, topology, baffle count or future substitutions.

## Repository inventory observed on 2026-12-12

The current repository contains:

| Driver | Existing model/source material | What is not established by this inventory |
|---|---|---|
| Alpha-15A | `docs/design/alpha-15a-source-model.md`, `docs/eminence_alpha-15a_TS.md`, `docs/t-bass_alpha-15a.md`, `validation/alpha15a-lem/` | No native CAD file (FCStd/STEP/IGES/STL) was found in the repository tree inspected for this note. |
| Beta-12LTA | `docs/design/beta-12lta-preliminary-source-record.md`, `docs/eminence_beta-12lta_TS.md` | No native CAD file (FCStd/STEP/IGES/STL) was found in the repository tree inspected for this note. |
| FT17H | Driver-specific reconstruction records, individual FreeCAD component builders, Python package, assembly builders and headless tests under `docs/cad/drivers/fostex-ft17h/freecad/` | Several internal features remain parameterised placeholders or unresolved topology. |

This is a repository-tree inventory, not an assertion that no CAD models exist elsewhere. User-referenced external, local or Library CAD assets must be separately identified by exact filename, format, source and revision before import or architecture decisions. Earlier local collection notes identify datasheets and T/S records, not a verified CAD asset; those notes are not evidence about any subsequently acquired models.

## Architectural separation to preserve

Do not make the FT17H component tree the project-wide CAD architecture. Keep three concerns distinguishable:

1. **Driver definition** — driver-specific geometry, components, parameters, evidence, uncertainty and interfaces. A driver may use parametric reconstruction, imported supplier CAD, neutral exchange geometry, or a hybrid. More detailed imported geometry is not automatically more authoritative.
2. **Reusable mechanical/interface definitions** — only genuinely recurring contracts such as fasteners, datums, baffle mounting and clearance conventions. Do not force unlike interfaces into one generic part.
3. **Loudspeaker configuration/assembly** — driver instances, type assignments, placements, orientations, baffle assignment, mounting relationships and configuration-level validation. This layer composes driver definitions and does not duplicate their internal geometry.

A configuration should be able to instantiate different driver types, multiple instances of one type, or a changed driver set. Driver count and assignment belong in configuration data, not hard-coded assumptions in an assembly builder.

## Candidate conceptual organisation (not an adopted directory schema)

```text
cad/
  drivers/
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
    fostex-ft17h/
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

This is a responsibility map for discussion, not a migration instruction. Preserve current paths until the source inventory and a second-driver pilot establish the useful common structure.

## Imported-model evidence contract

For each external CAD source, record:

- exact original filename and format;
- source URL, supplier, author or originating archive;
- source revision/date and retrieval date;
- licence and redistribution constraints;
- declared units and coordinate convention;
- whether geometry is native, neutral exchange, mesh or a derived conversion;
- conversion tool/version and settings, if converted;
- represented parts, omitted parts and known simplifications;
- dimensions independently checked against drawings, physical observations or measurements;
- comparison method, tolerances and unresolved differences.

Keep the untouched source artifact distinct from converted working geometry. Imported CAD is one evidence stream, not an automatic replacement for physical measurements or drawing-defined dimensions.

## Build and validation implications

- Driver builders remain independently executable and testable.
- Assembly composition consumes stable component handles and declared interfaces, not private geometry internals.
- Each placed driver instance has an identity, driver-definition reference and placement transform. Multiple instances can share one definition.
- Each driver may have multiple model fidelities (envelope, interface model, internal reconstruction); preserve their lineage rather than merging them into a falsely definitive solid.
- Validate driver-local geometry before configuration-level fit and collision checks.
- Configuration checks include mounting compatibility, envelope collisions, clearances, fastener engagement and baffle interaction. They do not prove acoustic integration.
- Electrical/acoustic relationships remain separately sourced configuration concerns, not geometry hidden inside driver builders.

## Next evidence needed

1. Inventory the actual Alpha-15A and Beta-12LTA CAD assets the project can access, including exact paths/filenames, formats, source and revision. Do not assume they are already in this repository.
2. Inspect each model's geometry scope and fidelity: full assembly, simplified envelope, mounting interface, or partial component.
3. Compare model dimensions with manufacturer drawings and physical observations; label mismatches and unverified dimensions.
4. Determine which interface contracts genuinely recur across all three drivers.
5. Pilot the workflow with the driver whose CAD model is most complete, without changing FT17H's current directory layout.
6. Only then decide what belongs in a shared driver-definition contract and a configuration-level assembly API.

## Current decision boundary

This note records a structural question and a cautious direction. It does not authorise a project-wide schema, bulk migration, or acceptance of supplier CAD as authoritative physical geometry. The FT17H motor/carrier-surround validation remains a bounded component-level workstream.
