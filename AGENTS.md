# Working conventions

These conventions apply to human contributors and AI agents working in this repository.

## Ingress

Before substantive work:

1. Read `PROJECT-STATE.md`.
2. Read the latest entry in `PROGRESS.md`.
3. Inspect the issues and documents relevant to the task.
4. Check the current Git state and recent history when repository access permits.
5. Establish which statements are source data, measurements, calculations, model outputs, hypotheses, decisions or open questions.

The progress trace is an entry point, not an authority that overrides source documents, issue history or Git history.

## Evidence and reasoning

- Preserve provenance: identify the source, revision/date where available, measurement conditions and assumptions.
- Distinguish manufacturer specifications from independent measurements. Do not silently combine different revisions or measurement conditions.
- Label calculations with equations, inputs, units and assumptions.
- Identify the model and its limitations when recording simulation results.
- Do not present a hypothesis, AI-generated suggestion or plausible engineering interpretation as a validated result.
- Preserve uncertainty. In particular, an absence of evidence is not evidence that an effect is absent.
- When correcting inherited material, explain what changed and why. Preserve useful historical reasoning rather than silently erasing it.
- Separate a proposed design direction from an accepted project decision. Record decisions with scope, rationale, alternatives and conditions for revisiting them.

## Local policy skills

- [Provisional Parameter Policy](skills/provisional-parameter-policy/SKILL.md) governs the intentional use of provisional values to keep models constructible, including status, provenance, editability, dependency propagation, promotion and revision. Apply it across CAD, calculations, simulations and other parameterised work.

Local policy skills guide agent decisions and evidence handling; they are distinct from functional ability skills that teach how to perform an operation. Apply relevant policy skills before using functional skills or tools.

- [Fastener Interface Policy](skills/fastener-interface-policy/SKILL.md) governs fastener-first interface decisions, reconstruction evidence precedence, hole/head-seat distinctions and provisional fastener placeholders.
- A policy skill does not itself provide a CAD capability or replace the relevant functional skill.
- If a policy skill and an operation skill appear to conflict, follow the policy for decision/evidence handling and do not perform an operation that would violate it. Record and resolve genuine policy ambiguity rather than silently improvising.

## Preferred FreeCAD functional skill

For any task that writes, edits, reviews or debugs FreeCAD Python, macros, component builders, Part/Sketcher geometry, FeaturePython objects or FreeCAD automation, agents **must load and consult the repository's preferred [FreeCAD Scripts skill reference](docs/cad/FREECAD-SKILL-REFERENCE.md) through Skillselion MCP before relying on remembered API knowledge**. Use the exact catalog skill ID recorded there. Do not treat general model training or recollection as the primary FreeCAD API reference.

This is a functional operation skill, not a project policy. It does not override this file, the agent-handoff skill, evidence/provenance requirements, component ownership, or the pinned FreeCAD compatibility target. Check version-sensitive guidance against the project's declared FreeCAD version and executable CI/runtime. If Skillselion MCP or the skill is unavailable, disclose that and do not claim it was consulted; use version-matched official FreeCAD documentation and executable tests as the fallback.

## Diagram policy

This repository adopts the [Diagram Policy, revision 2.2](https://github.com/incus-skills/skills-development/blob/29d23a136cc238362bd0951d33917c4b3f7a11fd/diagram-policy/POLICY.md) as the normative authoring and validation policy for diagrams created or maintained in this repository.

- The cited policy revision is the adopted baseline. A later upstream revision does not become binding here automatically; review and record an intentional adoption update.
- The companion [diagram-policy skill](https://github.com/incus-skills/skills-development/blob/5c1bb4516c5c02997dc13545bf6b36aadc9fcde1/diagram-policy/SKILL.md) provides operational guidance for applying the policy. The policy remains the authority if the skill and policy differ.
- Use Mermaid as the canonical diagram source. Treat rendered images as derived artefacts, not independent sources of truth.
- Choose notation according to the semantics being represented; do not force process, lifecycle and architecture into one diagram when separate views are clearer.
- Preserve ambiguity and uncertainty in the source material. Syntax validity is not semantic validation.
- Where a diagram makes a substantive structural claim, retain an independently stated intended-structure reference and report semantic validation separately from syntax/render validation.
- If a policy conflict or an unresolved question of applicability affects the requested diagram work, identify the conflict and its impact, record it, and pause the affected operation pending an authorised resolution. Do not silently choose the more convenient interpretation.

This adoption governs repository diagrams. It does not make diagrams authoritative over source evidence, measurements, design decisions or the project state.

## Changes

- Prefer focused, reviewable changes.
- Do not reorganise or rewrite the existing research corpus wholesale as an initialisation exercise.
- Do not add installers, executables, copied websites or third-party reference documents without considering provenance, licensing and redistribution.
- Prefer bibliographic records and source links where redistribution is not clearly permitted.
- Keep generated simulation output distinct from inputs, scripts and measured data.
- Record enough information to reproduce a calculation or experiment.

## Branching and integration

- A worktree provides a separate working directory and index; it does not create an independent repository or isolate branches from integration conflicts. Worktrees share repository history and refs. Separate worktrees therefore do not prevent conflicts when branches change the same tracked files.
- Keep branches focused on coherent investigations or contributions. Prefer changing artefacts specific to that work. Treat edits to shared files as coordination points rather than assuming separate branches make concurrent edits independent.
- `PROGRESS.md` is a shared chronological record, not a branch-local session diary. While work remains on a concurrent, unintegrated branch, preserve its detailed findings in the relevant investigation artefacts and issue. Append the shared progress entry when the contribution is integrated; preserve distinct contributions and their chronology.
- `PROJECT-STATE.md` is a shared synthesis of the current project understanding. Update it when integration materially changes that understanding, and coordinate changes if multiple branches need to alter it.
- Integrate a branch when it has a meaningful contribution to make or another strand depends on it. Do not merge or rebase branches merely to keep separate worktrees synchronised.
- Before integration, inspect the changes since the branches' common base and identify shared files that need coordination. Integrate coherent contributions and bring in newer base-branch changes when needed for that integration, rather than as an automatic housekeeping step.
- If a conflict occurs, inspect the common base and both changed versions. Reconstruct the intent and provenance of each contribution, preserve compatible or independently valuable material, and resolve the actual incompatibility. Do not choose one side wholesale merely to clear the conflict. Review the resulting diff and check for leftover conflict markers.

These practices reduce avoidable overlap; they do not guarantee that Git will never report a conflict. A textual conflict can still occur between changes whose underlying intentions are compatible.

## Issues and continuity

- Use GitHub issues for investigations, questions, defects and bounded work.
- An issue should state the question or objective, why it matters, known context, evidence needed and a useful completion condition. Do not force a premature answer.
- Link relevant issues from technical documents and progress entries.
- Update `PROJECT-STATE.md` when the current understanding, decisions or active work materially changes.
- Append to `PROGRESS.md` at the integration point for a meaningful work unit. Record findings, changes, unresolved questions and a concrete resume point; keep detailed work-in-progress observations in the relevant investigation artefacts and issue until then.
- Keep `CHANGELOG.md` for durable changes to repository contents or project artefacts, not as a duplicate session diary.

## Engineering caution

- Check electrical and acoustic assumptions before deriving component values or design constraints.
- Treat driver impedance as frequency-dependent unless a stated approximation is being used.
- Do not assume a baffle characteristic frequency is a sharp cutoff or a complete description of the angular and frequency-dependent radiation.
- Do not assume that a mechanical/acoustic slope can be substituted directly for an electrical filter order without examining complex acoustic transfer functions, phase, directivity and driver integration.
- Verify amplifier output topology and grounding before proposing shared connections between amplifier channels.
- Treat safety, power handling, excursion and thermal limits as engineering constraints, not informal caveats.

## Communication

Be explicit about what was inspected and what was not. If a local file, measurement, repository state or external source is inaccessible, say so rather than implying it was reviewed.

- [Agent Handoff and Continuation](skills/agent-handoff-continuation/SKILL.md) is mandatory for clean-session ingress and context handoff. It supplements this file; it does not override source records, Git history or evidence.
