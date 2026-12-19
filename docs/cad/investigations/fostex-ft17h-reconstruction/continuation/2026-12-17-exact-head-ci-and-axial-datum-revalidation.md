# 2026-12-17 — Exact-head CI and axial-datum revalidation


## Subsequent exact-head verification — report-lifetime correction

This addendum supersedes the earlier “bounded next action” CI-pending status above for the report-lifetime defect. The earlier axial-datum and cover-interface conclusions remain unchanged.

- Validated source head: `4e269ba5aa9cda0b6ed27223a190e4face0f21dd` on `investigation/ft17h-modular-assembly`.
- Correction: `headless_driver_assembly_smoke.py` now captures the concealed-fastener count, solid count and drive label as plain Python values while the FreeCAD object is still alive. The JSON report uses those values after the source/reopened documents are closed. This removes the post-close `Shape` dereference that caused run #49976122258 to fail during report generation. It changes test-report lifetime handling only: no builder, geometry, placement, parameter or assertion was changed or weakened.
- Exact-head push run [#49977425809](https://github.com/incus-skills/open-baffle-lab/actions/runs/49977425809), workflow run 720, job [154050159195](https://github.com/incus-skills/open-baffle-lab/actions/runs/49977425809): **success**. All 15 job steps completed successfully. The Devuan-only install step was skipped as intended because Debian Testing is the default CI runtime; this does not represent a missing default-pipeline check.
- Artifact [#17080723307](https://github.com/incus-skills/open-baffle-lab/actions/runs/49977425809/artifacts/17080723307), SHA-256 `6ce2a7bbcd2d27c3e5e943024ab64090d4bf423f08a96082e1c6d98ee3fb9287`, downloaded and inspected. Manifest records `debian:testing-slim`, FreeCAD `1.1.3+dfsg-3`, `freecadcmd`, and Python 3.14.11.
- Assembly report: 26 objects and 26 persisted members, 23 solid-bearing objects; 20 objects moved in the complete-driver exploded presentation. Detail-view switching, exploded restoration, save/reopen and presentation restoration passed. The three concealed motor fasteners are three independently exploded solids with Phillips crosshead drive; the ISO 7045-style M2.5 candidate envelope remains provisional.
- Motor, cover, horn/phase-plug, assembly and cover-interface diagnostic reports all state validation passed and preserve their save/reopen checks. The phase-plug unified BRep is one valid solid; the reported dome axial clearance is 0.5 mm. PCB/case placement and centre alignment pass; voice-coil former/pole clearance and winding containment in the magnetic-gap BRep pass.
- The active drawing-governed horn-mouth-to-rear-case distance remains 49.5 mm with zero residual and 0.1 mm calculated projection beyond the cover rear reference. The former 1.0 mm projection remains superseded history (0.9 mm difference), not an active constraint.
- Cover/horn BRep common volume remains a diagnostic intersection, not evidence of physical contact, bond, seat or accepted mating interface. The 0.5 mm return remains provisional; underside topology, seat and attachment remain unresolved.

PR #64 remains open and draft; no merge or rebase was performed. Local interactive FreeCAD GUI/Neko inspection remains outstanding. Debian Testing is the default CI runtime and passed exact-head validation; Devuan is retained only as an optional manually dispatched alternative, not a required gate. The daily “Continue FT17H CI” ChatGPT automation was paused at the user's request because its daily cadence cannot support short-interval CI polling; no further scheduled checks are expected. The CI workflow defaults to the maintained Debian Testing image; the Devuan Freia branch is an optional compatibility path only and is not a pending requirement. Continue checks manually when another CI result or user instruction warrants them.

**Next useful action:** keep production cover geometry unchanged while seeking underside/edge-on, section or physical evidence; separately complete the outstanding local GUI exploded-view observation. No Devuan dispatch is required for the default pipeline.

## Working position and ingress

Repository: `incus-skills/open-baffle-lab`  
Branch: `investigation/ft17h-modular-assembly`  
PR: [#64](https://github.com/incus-skills/open-baffle-lab/pull/64), open and draft  
Exact branch head inspected: `25ea542878118171daeacd4dba9c3c6e185da089`  
Base: `investigation/ft17h-front-case-profile-scaffold` at `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`

Re-read `AGENTS.md`, `skills/agent-handoff-continuation/SKILL.md`, `PROJECT-STATE.md`, the current `PROGRESS.md` entry, continuation index and latest relevant continuation records. Rechecked the assembly architecture and component inventory, current PR metadata, branch comparison, exact-head Actions run, job steps and uploaded artifact. No FreeCAD API, macro or builder source was edited in this increment; the Skillselion FreeCAD Scripts skill was therefore not needed.

## Exact-head CI

PR run [#49966611393](https://github.com/incus-skills/open-baffle-lab/actions/runs/49966611393) completed successfully on exact head `25ea542878118171daeacd4dba9c3c6e185da089`.

- Job: Debian Testing / FreeCAD `1.1.3+dfsg-3`.
- All 15 job steps passed, including pure-Python motor/voice-coil interfaces, motor geometry, aluminium-cover smoke, horn/phase-plug smoke, complete-driver assembly, cover-interface diagnostic and artifact upload.
- Devuan-only install step was skipped as intended; the verified result is the default Debian Testing runtime.
- Artifact [#17077045373](https://github.com/incus-skills/open-baffle-lab/actions/runs/49966611393/artifacts/17077045373), digest `sha256:c27f6875df4934f099644caa5bb25246e95b82b5fc97da2257b19944f317f2ad`, was downloaded and inspected.

The assembly report records:

- 26 assembly objects, 26 persisted members/objects and 23 solid-bearing objects;
- 19 moved objects in the `complete_driver` exploded presentation;
- detail-view switching, assembled restoration, assembled/exploded save/reopen and presentation restoration all passed;
- phase-plug unified BRep is valid and one solid; dome axial clearance is 0.5 mm;
- PCB/case placement matches; voice-coil former/pole BRep clearance and winding containment in the magnetic-gap BRep pass.

This validates the headless presentation adapter and persistence contract in the pinned Debian runtime. It does not establish visual quality or local GUI behaviour. No Neko MCP / FreeCAD RPC connection was available, so no local interactive inspection is claimed.

## Drawing-governed axial datum

The exact-head assembly report and the drawing-governed axial-datum continuation agree:

- the 49.5 mm horn-mouth-to-rear-case surface dimension is the governing drawing datum;
- actual model distance is 49.5 mm and the reported residual is 0.0 mm;
- the calculated horn-mouth projection beyond the cover rear reference face is 0.1 mm;
- the former 1.0 mm projection is retained only as superseded historical evidence, differing by 0.9 mm.

This is not an unresolved operator choice. The report serializes both the active calculated value and the superseded historical value distinctly. No new geometry or parameter change was made in this increment.

## Cover interface: still evidence-gated

The cover diagnostic passes as a construction/reporting diagnostic, not as a physical interface acceptance test.

- The production cover remains a valid one-solid BRep; its 0.5 mm normal-offset return remains a `provisional_placeholder`.
- The full-cap diagnostic candidate reuses the production section/closure rules. Equality with production is implementation parity, not independent drawing validation.
- The report records a non-zero cover/horn BRep intersection (approximately 14.220 mm³ in the corresponding diagnostic) and zero cover/flange common volume with boundary proximity. Neither relationship identifies an accepted physical bond, seat or mating surface.
- The available face-on/oblique teardown photos establish a separate annular cover and the three concealed internal fixing positions, but do not establish underside topology, seat, attachment method or material thickness.

Do not alter the production cover builder or promote the 0.5 mm return without edge-on/underside imagery, an authoritative section, or physical measurement of the cover and its seat.

## PR and integration state

- PR #64 remains open and draft.
- Base SHA `69ad23aed6772bbaabffb81e9206dbe8330ce9eb` is the merge base; GitHub compare reports 786 commits ahead and 0 behind.
- This is a stacked integration branch, not merge approval. Full stacked diff review remains outstanding; no merge or rebase was performed.
- Local GUI/Neko inspection remains outstanding. Debian Testing is the default runtime and passed exact-head validation; Devuan is optional and not a required gate.
- The PR description's leading “Current state” block still contained stale head and axial-datum language; it has been refreshed alongside this trace. Older dated sections are retained as history.

## Bounded next action

Continue the independent cover-interface evidence investigation only when a usable edge-on/underside view, manufacturer section, or physical measurement becomes available. Until then, preserve current production geometry and provisional status. Local GUI exploded-view observation remains a separate validation task; Devuan is optional and not a required CI task.
