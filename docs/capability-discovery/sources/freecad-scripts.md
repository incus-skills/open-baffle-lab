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
| Sketcher | Represent profiles and feature locations with geometric constraints. | Use editable, constrained profiles and mounting features where the evidence and geometry support them. |
| Curves and surfaces | Create arcs, BSplines, interpolated curves, lofts and sweeps. | Consider alternatives for reconstructing the rolled cage/case if a single revolved section is not supported by the source geometry. |
| Topological inspection | Inspect vertices, edges, wires, faces, solids, bounding boxes and shape properties. | Test whether generated geometry has the expected structure and identify where a validity check is insufficient. |
| FeaturePython | Define custom parametric objects with properties and recomputation behaviour. | Explore reusable driver or assembly components whose geometry responds to declared parameters, if native features prove insufficient. |
| Document lifecycle | Create, modify, recompute, save and export document objects. | Improve repeatability and persistence checks for generated CAD artefacts. |
| GUI automation | Build commands, dialogs and task panels. | Consider guided tools for measurements, parameter entry or repeatable reconstruction operations. |
| Mesh conversion | Move between triangulated mesh and Part representations. | Potentially inspect raster-derived, scanned or externally supplied geometry, subject to source quality and conversion limitations. |
| Workbenches and advanced modules | Extend FreeCAD with custom workbenches and domain-specific tools. | A future possibility if repeated investigation tasks justify a dedicated interface or FEM/CAM workflow. |

## Relationship to the FT17H work

Chronology and authorship matter. The user proposed the revolved-profile construction as an experiment to test the workflow from macro generation to a FreeCAD 3D representation. The macro was already present in the project repository and was supplied as part of that workflow. This construction experiment preceded retrieval of the external skill.

The macro successfully generated an inspectable external-envelope proxy. The user reported that `EnvelopeRevolution` and `OuterMountingHolePocket` both existed, exposed non-null shapes and returned `True` from `Shape.isValid()` in FreeCAD 1.1.3. This is project-local evidence about the tested macro/document state. It does not validate the external skill's examples generally, and it does not establish that revolution is the appropriate definitive reconstruction method for the FT17H.

After the skill and its references were inspected, the user explicitly requested a reassessment of the modelling approach. The resulting agreed direction is an evidence-led, component-oriented reconstruction: select FreeCAD operations per physical feature according to the available evidence and geometry; keep components separately identifiable where supported; preserve uncertainty; and distinguish CAD validity from reconstruction validity. The mounting flange is the proposed first implementation target because its principal mounting dimensions are drawing-supported. The rolled cage/case method remains open pending review of the source geometry.

The detailed project decision is recorded in [FT17H modelling strategy](../../cad/investigations/fostex-ft17h-reconstruction/MODELLING-STRATEGY.md).

The external skill therefore contributed to the *reassessment* by making a wider range of FreeCAD affordances visible. It did not originate the revolved-profile experiment, and it has not been adopted as a project methodology.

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
| Did it make a wider range of FreeCAD approaches discoverable? | Yes, including constrained sketches, curves, lofts, topology inspection and parametric objects. |
| Did the revolved-profile experiment originate from this skill? | No. The user proposed it before the skill was retrieved. |
| What local outcome followed skill inspection? | Reassessment and agreement on an evidence-led, component-oriented modelling strategy. |
| Has that new strategy been implemented in FreeCAD? | No. The next proposed implementation is the constrained mounting flange. |

## Revisit when

Consult this source when a FreeCAD task would benefit from alternative geometry-construction strategies, constrained sketches, curves/surfaces, topology inspection, parametric object design, document automation or a custom interface. Inspect only the relevant portions, verify APIs in the installed environment, and record any local adaptation separately.
