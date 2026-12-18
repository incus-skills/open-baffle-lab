# Preferred FreeCAD scripting skill

## Purpose

This repository uses the community-authored **FreeCAD Scripts** skill as its preferred operational reference for FreeCAD Python API work. Agents must consult the skill before writing, editing, reviewing or debugging FreeCAD macros, component builders, Part/Sketcher geometry, FeaturePython objects, GUI integrations or automation.

The intention is to ground API operations in an explicitly retrieved, task-relevant reference rather than relying primarily on an agent's general training corpus or remembered API behaviour.

## Canonical Skillselion reference

- **Catalog name:** `freecad-scripts`
- **Skillselion skill ID:** `skill:github/awesome-copilot#freecad-scripts`
- **Skillselion listing:** https://skillselion.com/skills/github/awesome-copilot/freecad-scripts
- **Upstream repository:** https://github.com/github/awesome-copilot
- **Upstream skill directory:** `skills/freecad-scripts`
- **Catalog description:** FreeCAD Python scripts, macros and automation, including Part, Mesh, Sketcher, FeaturePython, GUI/PySide and Coin3D topics.
- **Install command, if an agent environment needs the skill installed:** `npx skills add https://github.com/github/awesome-copilot --skill freecad-scripts`

The skill is community-authored and distributed through Skillselion. It is not vendored or copied into this repository. Its catalog content may change upstream; agents should load the current skill by the exact ID above and record the retrieval date when its guidance materially informs a non-trivial implementation.

## Required agent procedure

1. Before making a FreeCAD API or macro change, use Skillselion MCP to load the exact skill ID `skill:github/awesome-copilot#freecad-scripts`.
2. Read the returned `SKILL.md` and retrieve any relevant bundled reference file through Skillselion MCP (for example, geometry/shapes, scripting fundamentals, parametric objects, or GUI/interface guidance). Do not assume the summary alone covers the operation.
3. Use the retrieved skill as the preferred operational starting point instead of relying on general model memory. Identify the specific guidance relevant to the operation.
4. Verify version-sensitive API calls against the project's declared FreeCAD compatibility target and the actual runtime. The skill's broad prerequisites and examples do not establish compatibility with every FreeCAD release or workbench.
5. Exercise the actual repository builder in the pinned FreeCAD CI environment where applicable. Preserve existing component ownership, parameter definitions, tests and evidence status.
6. In the continuation record, state whether the skill was loaded, which bundled reference(s) were consulted, and any version-specific discrepancy or fallback used.

If Skillselion MCP or the exact skill is unavailable, agents must say so explicitly. Do not claim to have loaded it and do not silently fall back to training-corpus recollection as if it were verified guidance. Use version-matched official FreeCAD documentation and executable tests as the fallback, and record the limitation.

## Authority and limits

This is a **functional API/operation reference**, not a project decision or evidence policy.

Precedence for this repository remains:

1. Project-local instructions and policy skills, including `AGENTS.md` and `skills/agent-handoff-continuation/SKILL.md`.
2. Existing component builders, parameter/evidence definitions, tests and accepted project decisions as the authoritative sources for this reconstruction.
3. The retrieved FreeCAD Scripts skill as the preferred operational guide for API usage.
4. Version-matched official FreeCAD documentation and the actual pinned runtime as compatibility checks and fallback references.
5. General training-corpus knowledge only as background, never as the primary authority for a disputed or version-sensitive FreeCAD API operation.

The skill cannot authorise geometry changes, promote placeholders into measurements, override component ownership, or weaken validation. If its examples conflict with the repository's FreeCAD 1.1.3 target or executable behaviour, follow the tested target and document the discrepancy.

## Initial retrieval record

- **Retrieved:** 2026-12-12 through Skillselion MCP.
- **Resolved skill:** `freecad-scripts`, ID `skill:github/awesome-copilot#freecad-scripts`.
- **Returned description:** Expert skill for FreeCAD Python scripts, macros, parametric objects and automation.
- **Bundled references advertised:** `references/scripting-fundamentals.md`, `references/geometry-and-shapes.md`, `references/parametric-objects.md`, `references/gui-and-interface.md`, `references/workbenches-and-advanced.md`.
- **Bundled reference files read for this repository change:** none; this change establishes the retrieval and precedence rule and does not implement a FreeCAD operation.

The current primary CI validation target is the pinned Debian Testing-derived image with FreeCAD `1.1.3+dfsg-3`; Devuan Freia is retained as an optional manually dispatched compatibility path. See [FreeCAD compatibility](FREECAD-COMPATIBILITY.md) for the live runtime selection. The skill is not a substitute for that runtime-specific contract.


## Retrieval refresh — 2026-12-17

- Reloaded through Skillselion MCP using the exact ID `skill:github/awesome-copilot#freecad-scripts`.
- Confirmed the catalog entry remains `freecad-scripts`, a community-authored FreeCAD Python/macro/automation skill.
- Reviewed the returned `SKILL.md`. No bundled reference file was fetched in this documentation-only increment because no FreeCAD API or geometry implementation was changed.
- This retrieval does not change the pinned FreeCAD compatibility target, component ownership or project evidence policy.


## Retrieval refresh — 2026-12-18

- Reloaded through Skillselion MCP using the exact ID `skill:github/awesome-copilot#freecad-scripts` before the horn-passage / mounting-flange geometry and assembly-composition changes.
- Read bundled references `references/geometry-and-shapes.md` and `references/scripting-fundamentals.md`.
- Applied the Part shape hierarchy and Boolean-operation guidance to the source-BRep `common` / `fuse` workflow; retained explicit validity and solid-count postconditions and recorded OCCT volume residual rather than assuming exact floating-point inclusion/exclusion.
- Used document-object and `Part::Feature` guidance for the assembly-level derived physical representation. GUI `ViewObject` visibility was guarded because the pinned headless FreeCAD runtime exposes no GUI view object; this does not claim a local GUI appearance check.
- The skill is operational guidance only. The shared horn-rim relationship, provisional overlap allowance, evidence statuses and physical-member classification remain governed by project-local decisions and tests.
