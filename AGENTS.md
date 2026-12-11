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

## Task fidelity and anti-collapse

The purpose of a task is its requested outcome, not the easiest locally achievable subtask. The practices in this file (focused changes, incremental validation, caution under uncertainty and explicit evidence handling) are means of serving that outcome. They must not become reasons to repeatedly retreat to a familiar partial result.

Before acting on a substantive request:

1. State internally, and where useful in the issue or work plan, the requested end state in terms that can be checked in the resulting artefact or operation.
2. Identify the complete set of required components, relationships, behaviours or deliverables implied by the request and the established project context. Use existing records; do not make the user repeat information already available.
3. Separate what is established, provisional, unresolved and out of scope. An unresolved parameter does not by itself make its associated component or relationship out of scope.
4. Identify what evidence would demonstrate that the requested end state has actually been reached, and what remains impossible to verify with the available tools or environment.

### Preserve scope while managing uncertainty

- Do not silently narrow the requested deliverable to the portion that is easiest to implement, explain or validate.
- Do not substitute a reference marker, sketch, placeholder note, partial shell or source-code definition for a requested physical component or functional relationship unless that substitution is explicitly identified as provisional and is consistent with the requested outcome.
- Where dimensions or parameters are unresolved, prefer a useful, editable and explicitly provisional representation when one can be made without inventing unsupported facts. Preserve the unknowns as named parameters, metadata, construction geometry or documented constraints. Do not fabricate thread standards, dimensions, tolerances, placements or other details to make the model appear complete.
- Preserve the distinction between uncertainty about a component's dimensions and certainty about its existence, topology, role or relationship to other components.
- Treat the complete system and its interfaces as the object of the task. Do not optimise one well-understood subcomponent at the expense of the requested assembly, workflow or system behaviour.
- If a genuine constraint prevents part of the requested scope from being delivered, state the constraint and its effect explicitly. Do not quietly redefine completion around it.

### Progress must be outcome-based

- Distinguish at least: specified in source, implemented in code, generated in the target application, structurally validated, runtime-tested and independently compared with evidence. These are different states; never imply a later state from an earlier one.
- For CAD, a feature definition in a macro is not proof that the feature was created. A generated object is not proof that its shape is valid, correctly placed, visible in the assembly or mechanically coherent. Report which checks were actually performed and in which application/version.
- Apply the same distinction to other generated artefacts: a script is not its output; a configuration is not a running service; a diagram source is not semantic validation; a test definition is not a passing test.
- Define completion checks against the requested outcome, not merely against the changed lines or the easiest available test. For an assembly, check the required component inventory, placements, interfaces and relationships as well as individual shape validity.
- If the target environment is unavailable, continue with the useful work that can be done, but label runtime validation as pending. Do not claim successful execution or use the absence of a runtime as evidence that the implementation is correct.
- A local fix is not evidence that the overall task is complete. After correcting a blocker, resume the end-to-end task and re-evaluate the whole completion checklist.

### Detect and interrupt unproductive repetition

- Treat a repeated user correction, or repeated delivery of substantially the same incomplete result, as evidence that the current approach is failing. Do not answer another such correction with the same workflow plus a small patch or a more elaborate explanation.
- Stop and reassess the task model: compare the requested outcome with the actual delivered artefact, identify which assumptions or habits are constraining the work, and change the approach at the level necessary to address the mismatch.
- Do not let familiarity, confidence, tool convenience or ease of validation determine which parts of the task receive attention. These are operational considerations, not grounds for changing the requested scope.
- Do not present plans, descriptions of intended features, lists of source-code objects or claims about what a macro should create as substitutes for inspecting the actual result.
- When an implementation repeatedly fails at the same boundary, inspect the full execution path and its dependencies rather than accumulating isolated patches at the last known working point.
- Keep explanations proportionate to evidence. Prefer a verified result and a precise account of remaining gaps over reassuring language, speculative claims or repeated promises.

These rules do not require attempting every detail at once, prohibit incremental implementation, or demand false certainty. They require that incremental work remain directed toward the complete requested outcome, that uncertainty be represented rather than hidden by omission, and that claims of completion track the evidence actually obtained.

## Local policy skills

Local policy skills guide agent decisions and evidence handling; they are distinct from functional ability skills that teach how to perform an operation. Apply relevant policy skills before using functional skills or tools.

- [Fastener Interface Policy](skills/fastener-interface-policy/SKILL.md) governs fastener-first interface decisions, reconstruction evidence precedence, hole/head-seat distinctions and provisional fastener placeholders.
- A policy skill does not itself provide a CAD capability or replace the relevant functional skill.
- If a policy skill and an operation skill appear to conflict, follow the policy for decision/evidence handling and do not perform an operation that would violate it. Record and resolve genuine policy ambiguity rather than silently improvising.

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
