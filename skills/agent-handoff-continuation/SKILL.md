---
name: agent-handoff-continuation
description: Repository-specific ingress, continuity and clean-session handoff policy for AI agents working in open-baffle-lab. Use before substantive work, at context limits, and when transferring an investigation between agents.
---

# Agent handoff and continuation

## Purpose

Prevent context loss, repetitive reconstruction, unsupported claims and destructive edits during agent/session transitions. This is a project policy skill, not a FreeCAD operation skill.

## Mandatory ingress

Before substantive work:
1. Read repository `AGENTS.md`.
2. Read `PROJECT-STATE.md` and latest `PROGRESS.md`.
3. Read the relevant issue/PR, current diff, branch history and working-tree state.
4. Read the latest relevant continuation trace and this skill.
5. Identify the current source-of-truth files, evidence records, tests and generated artefacts.
6. Check current tool/runtime availability and FreeCAD version. For any FreeCAD API/macro/build task, load and consult the exact preferred Skillselion skill specified in [the repository FreeCAD skill reference](../../docs/cad/FREECAD-SKILL-REFERENCE.md) before coding; do not substitute general training-corpus recall. Check version-sensitive operations against the pinned project runtime. If Skillselion is unavailable, record that and use version-matched official documentation/tests as fallback.
7. Report what was actually inspected and what remains inaccessible.

A previous assistant's summary, prompt or continuation trace is an ingress map, not proof that the repository still has the same state. Re-check moving refs, commits, CI and artifacts.

## Source preservation and component ownership

- Repository component builders/macros and their parameter/evidence definitions are the authoritative construction sources. FCStd files are generated artefacts and validation evidence, not substitutes for source inspection.
- Inspect the complete existing component inventory before drawing or rebuilding anything. Never repeat a partial component reconstruction when a fuller builder already exists.
- One component builder owns one component's geometry and parameter definitions. Assembly orchestration owns composition, placement, interface validation and presentation, not duplicate geometry.
- A builder should be independently callable and update only its own stable objects. Do not delete sibling objects or create/close a caller-owned document.
- Before changing a builder, inspect its history and current tests. Preserve prior working source and record the reason for geometry changes. Do not overwrite a macro with a reduced/partial implementation.
- Keep physical assembly classification separate from CAD representation. A physically integral member may have a separate CAD object; that does not make it a replaceable physical part.
- Keep moving and stationary assemblies distinct. Explicitly represent paired interfaces (e.g. voice coil/magnetic gap; terminal carrier/case slot).

## Evidence and parameter discipline

Apply the [Provisional Parameter Policy](../provisional-parameter-policy/SKILL.md) whenever a value is selected before it is established. A provisional value is allowed—and often useful—to keep parametric construction and investigation moving; it is not a claim of precision. Record its purpose, selection basis, units, provenance, assumptions, uncertainty where defensible, dependencies and revision conditions. Keep it editable, propagate provisional status only through affected dependencies, and do not block unrelated work. Promote, revise or retire it only with a recorded evidential or design basis.


- Images establish observed topology, correspondence and qualitative relationships; do not infer reliable millimetre dimensions or axial sections from image proportions alone.
- Every parameter must retain units, status, provenance, assumptions, uncertainty and dependencies. Distinguish user-confirmed, drawing-stated, measured, image-observed, image-derived, calculated, provisional placeholder and unresolved.
- Placeholder values may enable construction but must remain easy to revise and must never be presented as measured dimensions or validated tolerances.
- Prefer a single authoritative parameter with explicit derived relationships over duplicated independent values. For example, bore ID = pole OD + 2 × radial gap clearance.
- Do not silently reconcile contradictory sources, replace unresolved values, infer unobserved placements, or treat absence of evidence as evidence of absence.
- Keep geometry validity, CAD execution, interface fit, physical conformance and acoustic/electrical validation as separate claims.

## Validation discipline

- Match the project's pinned primary FreeCAD CI target unless an explicitly scoped migration is under test.
- A source edit is not a passing test. A test definition is not a test execution. A completed workflow is not necessarily the relevant head SHA.
- Associate every claimed result with exact commit SHA, workflow/run, job, environment/version and artifact/report where available.
- Inspect failure logs and artifacts. Never weaken assertions solely to make CI green.
- If Freecad/Neko MCP or a local instance is unavailable, say so; do not claim interactive inspection.
- Preserve generated FCStd, JSON reports and test logs as validation artefacts, not source-of-truth geometry.

## Clean handoff protocol

At a genuine context/session boundary:
1. Stop feature expansion and establish the exact branch/head/PR state.
2. Record completed source changes, exact paths, commits and why they changed.
3. Record tests actually executed, exact runtime, run/job IDs, outcomes and artifact links. Mark pending/unverified items plainly.
4. Preserve unresolved questions, assumptions and rejected/superseded interpretations with rationale.
5. Give one bounded next action and explicit stop conditions.
6. Update a dated continuation trace and its index. Update PR description when useful. Follow repository rules for shared progress/state files; do not turn unintegrated branch work into an uncoordinated shared progress entry.
7. Produce a self-contained continuation prompt that instructs the next agent to re-check live repository state rather than trusting stale details.

A useful trace answers: Where am I? What did I inspect? What changed? What evidence supports it? What did I actually execute? What remains unknown? What should happen next?

## Avoid

- Rebuilding flange/bevel repeatedly while other components are omitted.
- Treating a saved partial FCStd as the complete assembly inventory.
- Replacing a component macro with an abbreviated redraw.
- Promoting raster proportions or by-eye placeholders into dimensions.
- Conflating CAD object boundaries with physical replaceability.
- Duplicating parameter ownership across component and assembly builders.
- Claiming CI, FreeCAD or Neko validation without a matching observed run.
- Merging/rebasing/cleaning branches or rewriting shared progress without checking repository policy and current state.
