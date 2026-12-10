# External capability and affordance discovery

_Status: provisional initial model; opened under [issue #59](https://github.com/incus-skills/open-baffle-lab/issues/59)._

## Purpose and boundary

This record makes externally available capabilities and possible approaches discoverable to future investigations and agents. It is intended to reduce dependence on the first approach that comes to mind in a session, and to reduce repeated rediscovery of useful techniques.

It is not an endorsement registry, a catalogue of trusted instructions, or an external methodology to which the project must conform. The project-local investigation remains responsible for deciding what is relevant, examining source material, evaluating it in context and developing its own methods.

The catalogue complements [the general resource index](../resources.md). That index points to external research and software resources. This catalogue adds a different kind of information: what a resource appears to make possible, which approaches it may afford, where those approaches might apply, and what has actually been evaluated locally.

## Working distinctions

These are useful distinctions for the initial records, not a settled ontology or mandatory schema.

| Distinction | Meaning | Example |
|---|---|---|
| External source | The skill, repository, tool, library, API, documentation collection or service being described. | `github/awesome-copilot#freecad-scripts` |
| Capability | A function or area of practice the source provides guidance or tooling for. | FreeCAD Part and Sketcher scripting |
| Affordance | An approach or possibility made visible by a capability in some context. | Constrained feature sketches, revolved sections or lofted geometry |
| Potential application | A task or investigative condition in which an affordance may be useful. | Choosing a suitable construction for an FT17H component |
| Discovery/access mechanism | How an agent finds and retrieves the source or its contents. | Skillselion MCP |
| Local evaluation/adaptation | What has actually been inspected, tested, used, adapted or found unsuitable in this project. | Skill inspection and subsequent FT17H modelling-strategy reassessment |

The distinctions matter because the evidence for each is different:

- A catalogue listing establishes that a listing was returned; it does not establish the full contents or quality of the source.
- Reading a skill establishes what its inspected text says; it does not establish that its examples work in the installed environment.
- An affordance inferred from guidance is a possibility, not a tested procedure.
- A plausible application is not an adopted approach.
- A successful local test establishes only the tested behaviour under its recorded conditions.
- Adoption into project-local practice requires a separate, explicit decision and should preserve the basis and scope of that decision.

A record may be useful while its evaluation is incomplete. Unknown revision, compatibility or licensing status should remain visible rather than being silently filled in.

## Relationship to project-local knowledge

The relationship is deliberately asymmetric:

1. External ecosystems expose capabilities, examples and approaches.
2. This catalogue preserves their identity, provenance, possible affordances and access routes.
3. A project investigation determines whether an affordance is relevant and inspects the underlying source.
4. Local evaluation establishes what works, what needs adaptation and what remains uncertain.
5. Useful findings may be incorporated into project-local skills, procedures or investigation records, with their external lineage retained.

The catalogue does not prescribe the project's investigative methodology. External material does not become normative merely because it is listed, popular, discoverable or security-scanned. Nor should a local adaptation be represented as though it were supplied or validated by the external source.

## How an agent should consult it

When a task presents meaningful uncertainty about how to proceed, an agent may consult this catalogue to expose alternatives beyond its initial approach.

A proportionate traversal is:

1. Identify the task and the kind of capability that may help.
2. Search the catalogue for relevant sources and affordances; do not assume it is exhaustive.
3. Inspect the source itself and the relevant bundled references or documentation.
4. Compare the available approaches with the task's actual constraints, environment and evidence requirements.
5. Select, defer or reject an approach with reasons. Discovery does not create an obligation to use it.
6. If used, test it in the actual environment and record the conditions and result.
7. Return reusable findings to the appropriate project-local record. Update this catalogue when the external source's affordance or evaluation status has materially changed.

This is guidance for deliberate exploration, not a mandatory search pipeline. The amount of exploration should be proportionate to the consequence, reversibility and uncertainty of the task. Do not download or execute external code merely because a catalogue entry points to it.

## Initial catalogue

### External sources

| Source | Domain | Discovery/access | Inspection status | Local evaluation status |
|---|---|---|---|---|
| [FreeCAD Scripts](sources/freecad-scripts.md) — `github/awesome-copilot#freecad-scripts` | FreeCAD Python scripting, modelling and automation | Skillselion MCP; upstream GitHub repository | `SKILL.md` and five bundled reference files inspected on 2026-12-10 | Inspection prompted an FT17H modelling-strategy reassessment. An evidence-led, component-oriented approach was agreed; no new FreeCAD implementation or generic API validation is claimed. |

### Discovery and access mechanisms

| Mechanism | What it enables | Boundary |
|---|---|---|
| [Skillselion MCP](mechanisms/skillselion-mcp.md) | Search the Skillselion catalogue, load a matching skill and retrieve listed bundled files. | Search rankings and catalogue metadata are discovery signals, not validation of source correctness, security, compatibility or suitability. |

## Record maintenance

For each source, preserve enough information to reconstruct what was actually consulted:

- stable identity and upstream location;
- revision, release or retrieval date (and explicitly state when an exact revision was not captured);
- discovery and retrieval route;
- files or sections actually inspected;
- capabilities stated by the source, kept distinct from interpretations;
- inferred affordances and potential applications;
- environment/version constraints and provenance or licensing questions;
- local inspection, testing, adaptation and adoption history, including negative or inconclusive results.

Do not copy third-party skill content into this repository merely to make the catalogue self-contained. Prefer concise descriptions and links; check licensing and provenance before redistributing source material.

## Open questions

- Whether source records should eventually be split by resource type or remain a common record form.
- Whether a lightweight status vocabulary would improve clarity without hardening into an ontology.
- How to record sources that are mutable, mirrored, generated or accessible only through a catalogue.
- Whether and how this catalogue should connect to the project-local skills tree once a concrete reuse case emerges.
- Which minimal agent-ingress guidance, if any, should be promoted from this provisional document into `AGENTS.md`.

These questions remain open until the initial records have been exercised in more than one context.
