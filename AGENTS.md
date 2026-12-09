# Working conventions

These conventions apply to human contributors and AI agents working in this repository.

## Agent ingress and continuation

The repository root is the common ingress point for human contributors and AI agents. A task prompt may provide only this repository URL and a task description; the agent is responsible for routing itself to the relevant work rather than assuming that the latest activity is the correct continuation.

Before substantive work:

1. Read this file and the repository README navigation.
2. Read PROJECT-STATE.md to establish project purpose, current understanding, boundaries and explicit decisions.
3. Read the latest entry in PROGRESS.md for project-wide chronology and its current resume pointers. Follow links relevant to the task; do not treat the latest entry as automatically relevant to every task.
4. Classify the task: continuation of an existing investigation, a new investigation, a cross-cutting change, or a bounded independent task.
5. Route to the relevant issue, pull request, branch and documentation entry point. Follow the local index to the investigation state, evidence/results and latest applicable continuation trace.
6. Check the current Git state, branch/ref and recent history when repository access permits. Verify that referenced work still exists and that the selected branch or PR is still the correct working context.
7. Establish which statements are source data, direct observations, measurements, digitised observations, calculations, model outputs, hypotheses, decisions or open questions.

If the task does not match the most recently active investigation, do not force it into that investigation. If records are missing, contradictory or stale, report the gap and preserve uncertainty rather than inventing a continuation point.

The normal route is:

repository URL → README.md / AGENTS.md → PROJECT-STATE.md → PROGRESS.md → task-relevant issue or documentation index → investigation state → evidence and results → latest applicable continuation trace

This is a navigational contract, not a mandatory linear investigative method. Revisit earlier records when the task or evidence requires it.

### Continuation and handoff

- Investigation state describes the current working understanding and points to the evidence, artefacts, open questions and latest applicable continuation trace.
- Results preserve substantive observations, calculations, model runs and validation outcomes with their provenance. They are not session diaries.
- A continuation trace records a particular handoff: the starting observer/working position, work performed, artefacts changed, results created, tool/runtime state where relevant, failed or incomplete attempts, and the next useful inspection/action.
- A continuation trace supplements rather than replaces the investigation state and result records. Do not copy large bodies of evidence into handoffs; link to their durable records.
- Before resuming, check whether later commits, issues, PRs or records supersede the handoff. A continuation trace is historical evidence of a handoff, not an instruction that overrides current repository state.
- At the end of a meaningful work unit, update the relevant investigation records and create a continuation trace only when a genuine session/task boundary or handoff needs preserving.

### Calculation and result reuse

- Before repeating a mathematical or computational operation, search the relevant investigation records and existing project documents for an equivalent recorded result.
- Reuse is not independent verification. Record whether a result was reused, reproduced, independently checked or recalculated with changed inputs.
- Preserve input values and units, source identities/revisions, equations or algorithms, coordinate/sign conventions, assumptions, tool/version/configuration, outputs/units/precision, dependencies and verification outcomes.
- Keep source observations, digitised values, calculated quantities and model outputs distinct. A derived value does not become a measurement because its inputs were measured.
- When inputs or assumptions change, retain the prior run and identify affected dependent results as stale until recomputed. Do not silently overwrite historical results.
## Repository skills

- [Image-to-Geometry Registration](skills/image-to-geometry-registration/SKILL.md) provides operational guidance for relating multiple visual sources, transferring geometric constraints and preserving uncertainty. Apply it when the task involves corresponding features across drawings, photographs, isolated parts or assembly states. It supplements the evidence and provenance conventions below; it does not replace source inspection or engineering judgement.

## Evidence and reasoning

- Preserve provenance: identify the source, revision/date where available, measurement conditions and assumptions.
- Distinguish manufacturer specifications from independent measurements. Do not silently combine different revisions or measurement conditions.
- Label calculations with equations, inputs, units and assumptions.
- Identify the model and its limitations when recording simulation results.
- Do not present a hypothesis, AI-generated suggestion or plausible engineering interpretation as a validated result.
- Preserve uncertainty. In particular, an absence of evidence is not evidence that an effect is absent.
- When correcting inherited material, explain what changed and why. Preserve useful historical reasoning rather than silently erasing it.
- Separate a proposed design direction from an accepted project decision. Record decisions with scope, rationale, alternatives and conditions for revisiting them.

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
