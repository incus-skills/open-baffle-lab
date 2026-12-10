# External source: FreeCAD Scripts

- **Catalogue identity:** `skill:github/awesome-copilot#freecad-scripts`
- **Name:** `freecad-scripts`
- **Publisher/repository:** `github/awesome-copilot`
- **Upstream location:** https://github.com/github/awesome-copilot/tree/main/skills/freecad-scripts
- **Skillselion listing:** https://skillselion.com/skills/github/awesome-copilot/freecad-scripts
- **Discovery route:** Skillselion MCP `load_skill`, followed by `read_skill_file` for bundled references.
- **Inspected:** 2026-12-10
- **Revision status:** Retrieved from the upstream `main`-based catalogue listing. An exact upstream commit SHA or immutable skill revision was not captured; the inspected source should therefore be treated as mutable and not reproducibly pinned yet.
- **Redistribution:** This record links to the source and describes its coverage; it does not copy the skill into this repository. Check the upstream licence before redistributing any content.

## What the source says it covers

The skill describes itself as guidance for FreeCAD Python scripts, macros and automation. Its stated areas include:

- FreeCAD document lifecycle, objects, properties and recomputation;
- Part geometry and BRep construction;
- Sketcher geometry and constraints;
- Draft operations;
- mesh creation and conversion;
- topology inspection and shape properties;
- FeaturePython parametric objects and view providers;
- GUI commands, PySide dialogs and task panels;
- Coin3D/Pivy scenegraph manipulation;
- custom workbenches;
- FEM, Path/CAM, export and other advanced scripting topics.

The source contains code examples and links to official FreeCAD documentation. It is a broad capability reference, not a project-specific reconstruction methodology.

## Material inspected

The loaded `SKILL.md` and all five listed bundled references were retrieved:

- `references/scripting-fundamentals.md`
- `references/geometry-and-shapes.md`
- `references/parametric-objects.md`
- `references/gui-and-interface.md`
- `references/workbenches-and-advanced.md`

This records inspection of the retrieved text, not independent verification of every API example or linked page.

## Affordances made visible

The following are interpretations of possible approaches suggested by the source. They are not all tested project procedures.

| Capability area | Possible affordance | Potential application in this investigation |
|---|---|---|
| Part geometry | Construct solids from primitives, edges, wires and faces; revolve a profile; combine or subtract shapes. | Compare alternative constructions for external envelopes, mounting features and later mechanical proxies. |
| Sketcher | Represent profiles and feature locations with geometric constraints. | Move from macro-parameter-driven geometry toward editable, constrained profiles where that is useful. |
| Topological inspection | Inspect vertices, edges, wires, faces, solids, bounding boxes and shape properties. | Test whether generated geometry has the expected structure and identify where a validity check is insufficient. |
| FeaturePython | Define custom parametric objects with properties and recomputation behaviour. | Explore reusable driver or assembly components whose geometry responds to declared parameters. |
| Document lifecycle | Create, modify, recompute, save and export document objects. | Improve repeatability and persistence checks for generated CAD artefacts. |
| GUI automation | Build commands, dialogs and task panels. | Consider guided tools for measurements, parameter entry or repeatable reconstruction operations. |
| Mesh conversion | Move between triangulated mesh and Part representations. | Potentially inspect raster-derived, scanned or externally supplied geometry, subject to source quality and conversion limitations. |
| Workbenches and advanced modules | Extend FreeCAD with custom workbenches and domain-specific tools. | A future possibility if repeated investigation tasks justify a dedicated interface or FEM/CAM workflow. |

## Relationship to the FT17H work

The session initially explored a different construction path before a revolved-profile approach was suggested. That approach was useful for constructing the external-envelope proxy. The later discovery of this skill provides a broader external reference through which future agents can identify and compare modelling alternatives.

Chronology matters: the revolved-profile approach was surfaced in the investigation before this skill was loaded. The skill must not be credited as the source of that suggestion, nor should the successful local construction be described as validation of the skill.

The FT17H macro's revolved profile and resulting shape were subsequently inspected in FreeCAD 1.1.3; the relevant objects were reported as existing, non-null and valid. This is project-local evidence about that macro and model state only. It does not validate all techniques or examples in the external skill.

## Compatibility and limitations

- The skill recommends FreeCAD 0.19+ generally and references 0.21+/1.0+ for newer APIs. This broad range does not establish compatibility of every example with FreeCAD 1.1.3.
- GUI examples use PySide2. Confirm the binding and API available in the installed FreeCAD environment before adapting those examples.
- The source includes a broad range of modules and workflows not relevant to the current FT17H external-envelope task. Their presence is not a reason to introduce them.
- Examples are generic and may omit task-specific evidence, uncertainty, geometric interpretation and validation requirements. Those remain project-local responsibilities.
- The Skillselion listing reported three security scans passed. This is catalogue metadata only; it is not an independent security audit or a guarantee that retrieved code is safe to execute.

## Evaluation status

| Question | Status |
|---|---|
| Was the skill identity and listing discovered? | Yes, through Skillselion MCP. |
| Was the main skill text inspected? | Yes. |
| Were the five bundled references inspected? | Yes. |
| Was an exact upstream commit captured? | No. |
| Were all API examples tested in FreeCAD 1.1.3? | No. |
| Was the skill adopted as project methodology? | No. |
| Did it make a wider range of FreeCAD approaches discoverable for future work? | Yes, as a reference inventory. |
| Is the FT17H revolved-profile macro proof that the skill itself works? | No; the construction predates retrieval of the skill. |

## Revisit when

Consult this source when a FreeCAD task would benefit from alternative geometry-construction strategies, constrained sketches, topology inspection, parametric object design, document automation or a custom interface. Inspect only the relevant portions, verify APIs in the installed environment, and record any local adaptation separately.

