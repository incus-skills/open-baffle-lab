# Fostex FT17H CAD driver record

_Status: reconstruction inputs assembled; no FreeCAD reconstruction artefact committed yet_

## Purpose

This record collects the geometric inputs and CAD artefacts for a provisional FT17H reconstruction. It is distinct from the published acoustic/electrical chart records, which remain under docs/measurements/published-driver-charts/fostex-ft17h/.

## Current records

- Model-input inventory: model-input-inventory.md
- Calculations: calculations/README.md
- Mounting-pattern calculation: calculations/mounting-pattern.md
- Source records: docs/measurements/published-driver-charts/fostex-ft17h/

## Model boundary

The first CAD projection is an inspectable external geometric envelope assembled from separately editable features where practical. It is not a manufacturing drawing, an internal motor reconstruction, a material model or a validated acoustic representation.

Do not silently convert estimated flange thickness, horn profile, throat, wall thickness, terminals or hidden internal construction into source-defined geometry. Keep estimates independently identifiable and readily revisable.

## Artefact status

No FCStd file or tested reconstruction script is part of this repository state at this entry point. The prior FreeCAD MCP experiment established only a local connection and simple cube creation. Document lifecycle, Boolean construction, multiple solids, parameter linkage, shape inspection and save/reopen persistence remain to be tested.
