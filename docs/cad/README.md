# CAD reconstruction workspace

_Status: provisional working area; structure is under evaluation_

## Purpose and boundary

This workspace records CAD-based reconstruction of loudspeaker components and the investigations through which those reconstructions are produced. It is initially being exercised through the Fostex FT17H reconstruction.

A CAD model is a particular geometric projection assembled from evidence, assumptions and modelling choices. It is not automatically a complete description of the physical component, a validated manufacturing model, or an authoritative statement of the component's acoustic behaviour.

This directory structure is a scoped experiment. It does not establish a repository-wide document taxonomy or fixed CAD schema. Revise it when actual work exposes a better arrangement.

## Agent entry and routing

For any task supplied with this repository URL:

1. Start at the root README and AGENTS.md.
2. Establish project context in PROJECT-STATE.md and the latest relevant PROGRESS.md entry.
3. Determine whether the task is about a maintained driver model, an active reconstruction investigation, CAD methodology, or an unrelated project strand.
4. For the FT17H reconstruction, continue through the investigation state.
5. Inspect the model-input inventory, calculation records, source records and FreeCAD artefacts before changing geometry.
6. Read the latest applicable handoff under continuation, then verify that its branch, files and tool state still apply.

Do not assume that the latest continuation trace is relevant if the supplied task concerns another driver or another investigation.

## Workspace map

- [Methodology](methodology/README.md): evidence-to-geometry reconstruction, parameter provenance, calculation reuse, validation and FreeCAD workflow.
- [FT17H driver records](drivers/fostex-ft17h/README.md): maintained driver-specific source and model-input records.
- [FT17H reconstruction investigation](investigations/fostex-ft17h-reconstruction/INVESTIGATION-STATE.md): current scope, working position, dependencies and open questions.
- [FT17H measurement and access plan](investigations/fostex-ft17h-reconstruction/measurement-plan.md): model-led unknowns, non-invasive observations and any justified disassembly-dependent measurements.
- [Templates](templates/README.md): provisional record patterns to use only where they help preserve reconstructability.

## Record responsibilities

- Driver records describe the component projection and its source/model inputs.
- Investigation state describes the current investigative position and points to current evidence and artefacts.
- Results preserve substantive outputs, calculations, observations, validation and their provenance.
- Continuation traces preserve a specific handoff between sessions or agents. They link to state and results rather than duplicating them.
- Root PROJECT-STATE.md and PROGRESS.md remain the project-wide synthesis and chronology. Do not create a competing CAD-wide project history.

## Evidence and model status

Keep at least these distinctions visible where applicable: source-stated or drawing-derived; directly observed from a source artefact; digitised from a rendered source; calculated/derived; estimated or provisional; measured on an identified physical unit; modelled or simulated; independently verified or not yet verified.

A geometrically valid FreeCAD solid is not proof that its dimensions, internal construction, materials or acoustic behaviour correspond to the physical driver.

## Current reconstruction

The FT17H work begins as an inspectable, editable geometric envelope, but the CAD model is also intended to expose unknowns and plan measurements before any physical disassembly. Keep the as-manufactured assembly, reusable electroacoustic mechanism and alternative acoustic integrations distinct. Candidate custom-horn and open-baffle configurations remain dependent on mechanical characterisation and acoustic simulation/measurement. This is not a manufacturing drawing or a validated acoustic/structural model. See the FT17H model-input inventory and measurement plan for current evidence boundaries.
