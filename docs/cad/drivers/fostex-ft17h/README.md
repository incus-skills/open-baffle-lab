# Fostex FT17H CAD driver record

_Status: reconstruction inputs assembled; no FreeCAD reconstruction artefact committed yet_

## Purpose

This record collects the geometric inputs and CAD artefacts for a provisional FT17H reconstruction. It is distinct from the published acoustic/electrical chart records, which remain under docs/measurements/published-driver-charts/fostex-ft17h/.

## Model boundary

Do not treat the complete original FT17H assembly as the only possible target. Keep three linked concerns distinct:

1. **As-manufactured reconstruction** — original horn/flange, external housing, fasteners, retaining parts and their interfaces.
2. **Electroacoustic mechanism characterisation** — a reusable representation of the driver mechanism, separate from the external housing and original horn wherever the physical interfaces permit.
3. **Alternative acoustic integration** — candidate use of the mechanism with a custom horn, or investigation of its integration into the open-baffle design.

The alternatives remain open. Their feasibility depends on mechanical understanding and acoustic simulation/measurement. The original horn and housing must not become implicit constraints on the eventual architecture.

The case incorporates the horn and is distinct from the driver assembly. A brushed-aluminium ring is adhesively attached as a cover over three screws; those screws secure the driver assembly to the horn. Model the cover ring, three-screw joint, horn-incorporating case and driver assembly as separate entities. The described driver internals are a magnet/motor, an aluminium dome diaphragm and a bullet-shaped aluminium phase plug. Do not treat the cover ring as the fastening mechanism or invent undocumented dimensions and interfaces.

## Measurement-planning role

The parameterised CAD model is also intended to expose missing information and plan physical measurements before any disassembly. The user has physical FT17H units and prefers to have an advance list of required dimensions and observations before opening one.

See the reconstruction investigation's [measurement and access plan](../../investigations/fostex-ft17h-reconstruction/measurement-plan.md). It distinguishes non-invasive observations, model-led unknowns and measurements that may require disassembly. No physical measurement or disassembly is claimed by the current records.

## Current records

- Model-input inventory: model-input-inventory.md
- [Axial profile and mounting-pattern specification](axial-profile-and-mounting-pattern.md): interpreted drawing datums, provisional revolved silhouette, and separate outer/inner fixing-pattern parameters.
- [FreeCAD construction](freecad/README.md): first envelope-proxy macro, model limitations and local validation checklist.
- Calculations: calculations/README.md
- Mounting-pattern calculation: calculations/mounting-pattern.md
- Reconstruction investigation: ../../investigations/fostex-ft17h-reconstruction/INVESTIGATION-STATE.md
- Measurement and access plan: ../../investigations/fostex-ft17h-reconstruction/measurement-plan.md
- Published chart records: docs/measurements/published-driver-charts/fostex-ft17h/

## Artefact status

No FCStd file or tested reconstruction script is part of this repository state at this entry point. The prior FreeCAD MCP experiment established only a local connection and simple cube creation. Document lifecycle, Boolean construction, multiple solids, parameter linkage, shape inspection and save/reopen persistence remain to be tested.
