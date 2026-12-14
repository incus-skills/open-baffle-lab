# 2026-12-14 — Exploded-view revalidation and current assembly CI blocker

## Working position

This increment re-established the live repository state and rechecked whether the exploded-view path can be exercised as an existing implementation. No component geometry, builder, assembly placement or presentation code was changed.

**Finding remains: exploded-view execution is not implemented.** The repository contains named, empty planned view definitions and pure-Python offset arithmetic, but no FreeCAD presentation adapter, command or macro integration. There is therefore no existing assembled → exploded → assembled path to execute or validate.

## Mandatory ingress and sources inspected

Read on the live PR branch:
- `AGENTS.md`
- `skills/agent-handoff-continuation/SKILL.md`
- `PROJECT-STATE.md`
- `PROGRESS.md`
- `docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-13-local-assembly-execution-and-clean-handoff.md`
- `docs/cad/investigations/fostex-ft17h-reconstruction/continuation/README.md`
- `docs/cad/drivers/fostex-ft17h/freecad/assembly/README.md`
- `docs/cad/drivers/fostex-ft17h/freecad/assembly/component-inventory.md`
- `python/ft17h/exploded_views.py`
- `python/ft17h/placements.py`
- `python/ft17h/assembly/driver.py`
- `tests/test_assembly_architecture.py`
- `tests/test_driver_assembly.py`
- `tests/headless_driver_assembly_smoke.py`
- `build_ft17h_driver_assembly.FCMacro`
- `.github/workflows/freecad-ci.yml`
- `docs/cad/FREECAD-COMPATIBILITY.md`
- `docs/cad/FREECAD-SKILL-REFERENCE.md`
- latest phase-plug/dome continuation record and the prior exploded-view audit.

The PR changed-file inventory and complete patch were retrieved. Review in this increment concentrated on the assembly architecture, exploded-view source/tests, assembly entry point, recent phase-plug placement changes, CI configuration and continuation evidence. This is not an exhaustive line-by-line review of all 80 changed files.

## Skillselion FreeCAD skill

Loaded exact skill ID `skill:github/awesome-copilot#freecad-scripts`. Consulted bundled references:
- `references/scripting-fundamentals.md`
- `references/geometry-and-shapes.md`
- `references/gui-and-interface.md`
- `references/workbenches-and-advanced.md`

These are operational references, not authority over repository construction sources or the pinned runtime.

## Live Git and PR state

- Repository: `incus-skills/open-baffle-lab`
- PR #64: open, draft, GitHub reports mergeable.
- Head branch: `investigation/ft17h-modular-assembly`
- Live head at source inspection: `ec100e8d27bb3980dc1359f2cb5fe4bcf4701e7b`
- Base branch: `investigation/ft17h-front-case-profile-scaffold`
- Base SHA: `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`
- Compare: 457 commits ahead, 0 behind; merge base equals the PR base SHA.
- Changed files: 80.
- The user-supplied local head in the prior handoff is `61689fc6f9bb04d1d9a09eedd7373b43b2d5b289`. Live GitHub is 105 commits ahead of that SHA and has no divergence from it. The older recorded `bbf764e42c66a560e14c2a134060a85a7e245533` is also not the live head.

Do not assume the user's local checkout contains the live head. Fetch and verify before asking for GUI tests of current source.

## Exploded-view implementation audit

At the inspected source head:

- `python/ft17h/exploded_views.py` defines `ExplodedStep` and `ExplodedView`, plus named entries `complete_driver` and `motor_phase_plug_detail`.
- Both named entries have empty `steps=()` and default `status="planned"`. No component offsets or ordered movement sequence are defined.
- `component_explosion_offsets()` only accumulates pure-Python translation tuples by stable component ID.
- `python/ft17h/placements.py` provides vector addition, translation accumulation and a pure helper returning assembled translation plus presentation translation. It does not accept or mutate FreeCAD `Placement` objects.
- `python/ft17h/assembly/driver.py` builds and returns component handles and assembled placements. It does not import or call the exploded-view module.
- `build_ft17h_driver_assembly.FCMacro` builds the assembly and sets the normal view; it has no exploded-view selector or command.
- Existing tests exercise test-only offset accumulation and unknown-component rejection. They do not apply offsets to document objects, preserve/restore placements, assert object identity/count, detect duplicate geometry, or save/reopen an exploded state.

The architecture contract remains valid: assembled placements are authoritative; explosion transforms are presentation-only; no native Assembly workbench dependency is currently justified. The two named presentations exist only as empty planned data-model entries, not executable presentations.

## Current-head CI result and separate assembly blocker

Workflow run [#49206739030](https://github.com/incus-skills/open-baffle-lab/actions/runs/49206739030) was returned for exact source head `ec100e8d27bb3980dc1359f2cb5fe4bcf4701e7b`.

- Job: Devuan Freia / FreeCAD `1.1.3+dfsg-3`
- Pure-Python motor/voice-coil interface tests: passed.
- Motor geometry smoke test: passed.
- Top-level driver assembly smoke test: failed.
- Artifact upload completed; artifact ID `16714849199` (not downloaded or inspected in this increment).

The failure is the carrier/support terminal-plane assertion. The log reports:
- carrier global top: 14.256815 mm (shape ZMax 8.128408, object Placement Z 6.128408);
- support global top: 15.956815 mm (shape ZMax 8.128408, object Placement Z 7.828408);
- reported difference: -1.700000 mm.

The diagnostic values do not yet establish whether the discrepancy is in the BRep local/global coordinate interpretation, the test's placement arithmetic, or the source geometry/placement relationship. Do not change carrier/support dimensions or builder geometry merely to silence the assertion. First establish the FreeCAD 1.1.3 object/Shape.BoundBox coordinate semantics and compare the raw object placements with the generated geometry.

The combined commit-status endpoint returned no status records; the Actions workflow result above is the current relevant CI evidence.

## Local interactive and RPC boundary

The prior user report remains: the user executed the assembly macro and saw the assembled model in the Part Design workbench at local head `61689fc...`. That report predates 105 commits now present on the live branch.

No Neko/FreeCAD RPC tool or connected local FreeCAD instance is exposed in this session. I did not inspect, alter, save or reopen the user's local document. The local FreeCAD version, console diagnostics, repeat-run behaviour, local save/reopen and exploded presentation remain unverified.

## Changes and validation performed in this increment

- No CAD source, builder, geometry, parameter or assembly placement changes.
- No tests were executed locally.
- No new CI run was triggered.
- Repository reads and GitHub CI log inspection only.
- This continuation record and its index entry are documentation updates; their commit IDs are reported in the session summary.

## Remaining uncertainties

1. Whether the current carrier/support terminal mismatch is caused by a test coordinate calculation or actual BRep/placement state.
2. Whether the user's local FreeCAD checkout is still at `61689fc...` or has since been advanced.
3. The exact stable component groupings and ordered steps for each exploded presentation remain unselected.
4. The compatible FreeCAD 1.1.3 presentation mechanism and its save/reopen policy remain unimplemented and untested.
5. No exploded offsets have been accepted as physical disassembly dimensions or sequence evidence.

## Next bounded action

Resolve the current FreeCAD 1.1.3 carrier/support terminal-plane smoke-test discrepancy by inspecting the actual BRep bounds and object placements in the pinned runtime. Do not alter component geometry until the coordinate semantics are established. Once the assembled state is passing and its object mapping is stable, implement a separate presentation adapter with reversible offsets and tests for placement restoration, identity/count invariance, no duplicate geometry and persistence. Then request GUI execution against the synchronized live PR head; do not claim local validation without it.

PR #64 remains draft and must not be merged on the basis of this increment.


---

## Follow-on: FreeCAD BRep bounds correction

### Diagnosis

The earlier smoke-test failure was caused by double-applying object placement to `obj.Shape.BoundBox` values.

The current source's phase-plug builder creates component-local geometry and assigns assembly placements to the returned document objects. The observed pinned-runtime diagnostic values establish that the returned shape bounds already include the placement:

- Carrier: local pad extent 0–2 mm, object placement Z=6.128408 mm, returned shape ZMax=8.128408 mm.
- Supports: local box extent -1–0.3 mm, object placement Z=7.828408 mm, returned shape ZMax=8.128408 mm.

Both located BReps therefore terminate at the same assembled Z plane, 8.128408 mm. The former smoke test added each object's placement to those already-located shape bounds, producing the artificial 1.7 mm discrepancy.

This interpretation is consistent with the FreeCAD Placement documentation's distinction between shape vertex coordinates and object Placement, and with the TopoShape API's transform/bounding-box model. The source builders also provide an independent arithmetic contract: carrier top = support origin + support/carrier overlap; the generated carrier and support local terminal extents both resolve to that same plane after their respective placements.

### Source correction

- Source file: `docs/cad/drivers/fostex-ft17h/freecad/tests/headless_driver_assembly_smoke.py`
- Commit: `c329924a7c4debd937a4e3198ff36ac9e30e6291`
- Change: phase-plug and dome axial intervals now use the returned BRep `BoundBox` coordinates directly. Placement is retained in failure diagnostics but is no longer added a second time.
- The existing dome-clearance, bullet/support ordering, three-support-solid count and carrier/support terminal-plane assertions remain.
- No component builder, construction parameter, geometry, or assembled placement was changed.

### CI status at this record update

- Workflow run: [#49241695846](https://github.com/incus-skills/open-baffle-lab/actions/runs/49241695846), run number 275.
- Triggered by push of source commit `c329924a7c4debd937a4e3198ff36ac9e30e6291`.
- Devuan Freia / FreeCAD `1.1.3+dfsg-3` job had completed container initialization and checkout.
- The pinned FreeCAD installation step was still in progress; pure-Python tests, motor smoke test and top-level assembly smoke test had not yet run.
- No pass is claimed at this point. The local container available in this session does not have FreeCAD installed, and no Neko RPC connection is exposed.

### Updated next action

Obtain the conclusion and diagnostics for workflow run #49241695846. If the top-level assembly smoke test passes, treat the former 1.7 mm failure as a test-coordinate defect now corrected, then proceed to the separate exploded-presentation adapter design and test plan. If it fails elsewhere, investigate that failure without changing component builders unless the BRep evidence demonstrates a construction defect.


---

## Follow-on: run #275 reveals a deleted-document-object failure

### Result

Workflow run [#49241695846](https://github.com/incus-skills/open-baffle-lab/actions/runs/49241695846), run number 275, has completed with failure on source commit `c329924a7c4debd937a4e3198ff36ac9e30e6291`.

- Pure-Python motor / voice-coil interface tests: passed.
- FT17H motor geometry smoke test: passed.
- FT17H top-level driver assembly smoke test: failed.
- The former carrier/support terminal-plane assertion did not recur.
- FreeCAD reported: `Cannot access attribute 'Shape' of deleted object` while processing `headless_driver_assembly_smoke.py`.
- The workflow uploaded artifact `16730256155` (`freecad-1.1.3-motor-validation`).

### Artifact inspection

The artifact contains:
- `FT17H_modular_driver_assembly.FCStd`
- a timestamped FCStd backup
- `FT17H_motor_surround_smoke.FCStd`
- `motor-validation-report.json`
- the OpenCascade library record.

The motor validation report records `validation: passed` and `save_reopen: passed`. No `driver-assembly-validation-report.json` was emitted. The presence of the assembly FCStd confirms the assembly document reached the save stage, but does not establish that its reopen/persistence checks completed.

### Interpretation and limits

The BRep-bounds correction removed the previous false 1.7 mm terminal-plane mismatch. The new failure is a distinct FreeCAD document-object lifecycle/access problem in the top-level smoke-test execution. The current log does not include a Python traceback or source line, so the exact failing expression and object identity are not yet established.

Do not infer that the component builders or geometry are defective from this exception. Do not suppress the exception or skip shape validation. Next isolate the lifecycle boundary with narrowly placed stage diagnostics and object-name checks in the smoke test, then correct only the demonstrated test/document-reference defect. Keep component builders, dimensions and placements unchanged unless independent evidence requires otherwise.

### Current repository state

- Source correction commit: `c329924a7c4debd937a4e3198ff36ac9e30e6291`.
- Continuation record prior head: `41763f46a9cf860934e47cbf4c39c26c4c2e0f5a`.
- PR #64 remains open and draft; no merge.
- No local FreeCAD execution or Neko RPC session was available in this session. Remote CI is not a substitute for the user's GUI/repeat-run/save-reopen evidence.

### Next bounded action

Add stage-specific diagnostics to the top-level smoke test around the post-build checks, document save, close, reopen, and persisted-object inspection. Include the object name and stage when a deleted or unavailable document object is encountered. Re-run the pinned Devuan Freia / FreeCAD 1.1.3 CI job. Do not begin exploded-view presentation implementation until the assembled baseline completes its smoke test and persistence checks.


---

## Follow-on: stage diagnostics for the deleted-object failure

The failed run's artifact and source review narrowed the next step to the top-level smoke-test lifecycle. The assembly FCStd was written before the exception, while the success report was not. The available FreeCAD log does not provide a Python traceback or identify the object or source expression. It would be premature to attribute the failure to any component builder.

Added diagnostics to `headless_driver_assembly_smoke.py`:

- Explicit flushed stage markers now bracket assembly build, document recompute, initial member shape inventory, PCB/case checks, BRep interface checks, phase-stack checks, fastener-reference checks, final save, close, reopen, reopened recompute, persistence inspection and report emission.
- `shape_record` now wraps Shape access with stage and object-name context, preserving the original exception as the cause.
- The diagnostic name lookup itself is guarded because a deleted FreeCAD proxy can reject access to `Name` as well as `Shape`.
- No component builder, CAD geometry, parameter, placement, or exploded-view implementation was changed.

Commits:
- Continuation record of run #275: `5027420236ac011c38ef6b1b5abc95259e017225`.
- Stage diagnostics: `750942a13f90e4dd566d5544eb4079702bdcdb68`.
- Hardened deleted-object diagnostic context: `73239d1903a39dfacd9105aca85b9e5e993e8c98`.

At the time of this update, the PR head is `73239d1903a39dfacd9105aca85b9e5e993e8c98`, still open and draft against base `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`. A push-triggered workflow run was not yet returned by the commit-run query. Do not claim the diagnostic run has started or passed until a run ID and job state are observed.

Next: poll Actions for the diagnostic commit. Use the emitted stage marker and object context to fix only the proven lifecycle/test issue. Keep the assembled baseline as the gate before implementing exploded presentation behaviour.


---

## Follow-on: deleted proxy traced to post-close report construction

### Exact failure location

The two diagnostic runs (#281 and #282) both reached all of the following stages:
- assembly build and recompute;
- direct assembly-member shape inventory;
- PCB/case and voice-coil/motor BRep checks;
- phase-plug/dome clearance and carrier/support checks;
- motor fixing-reference validation;
- save of the assembled FCStd;
- close of the original document;
- reopen and recompute of the saved FCStd;
- persisted parent, membership and object-shape inspection;
- entry into successful validation-report construction.

The final exception occurred after the `write successful assembly validation report` stage marker. Reviewing the report expression against document lifecycle established the precise stale reference: the report recomputed `len(phase_objects["phase_plug_supports"].Shape.Solids)` after the original document had been closed. `phase_objects` still held Python proxies belonging to that closed document. The exception was therefore caused by the smoke test retaining and dereferencing a deleted document-object proxy after close, not by the builders, assembly geometry or save/reopen operation.

The successful report was not written because its construction accessed that stale proxy. This explains why the earlier stage log appeared to stop immediately after entering report emission.

### Narrow correction

Commit `0b2917936f25896539e7bba42ddaf2c3db1488bb` changes only the smoke test:
- Capture the phase-plug support solid count while the original document and its objects are still live, immediately after the three-support assertion.
- Use that plain integer in the report after close/reopen.
- No document-object proxy is accessed after its owning document has been closed for this report field.
- No builder, geometry, parameter, placement, or presentation code changed.

### Validation state

Runs #281 and #282 both failed at report construction, but their stage traces show that save/reopen and persisted-object shape checks completed before the stale-proxy access. This is strong diagnostic evidence, not yet a passing smoke test. The narrow correction must pass the pinned runtime before the assembled baseline is considered green.

The source commit above was pushed to `investigation/ft17h-modular-assembly`. At the time this record was written, its Actions run had not yet appeared in the commit-run query. PR #64 remains open and draft.

### Next bounded action

Poll the workflow for `0b2917936f25896539e7bba42ddaf2c3db1488bb`. If it passes, inspect the generated assembly report and confirm save/reopen, object counts, support count and BRep checks. If it fails, use the exact new failure location; do not change builders to compensate for a test-only lifecycle error. Exploded-view implementation remains gated on a fully passing assembled baseline.
