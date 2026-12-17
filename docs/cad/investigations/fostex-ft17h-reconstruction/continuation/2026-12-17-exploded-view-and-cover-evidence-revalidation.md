# 2026-12-17 — Exploded-view exact-head revalidation and cover evidence gate

## Working position and ingress

Repository: `incus-skills/open-baffle-lab`  
Branch: `investigation/ft17h-modular-assembly`  
PR: [#64](https://github.com/incus-skills/open-baffle-lab/pull/64), open and draft  
Exact branch head inspected: `492c6674c2b0a0a4015a37c37830bfe59973b8d5`  
Head commit: `Record exact-head cover evidence validation in index`  
Parent: `c4678853ba0a9460fa8b0c2e445b0a814ccfa56d`

Read or rechecked:

- `AGENTS.md` and `skills/agent-handoff-continuation/SKILL.md`.
- `PROJECT-STATE.md` and `PROGRESS.md`.
- The 2026-12-13 local assembly handoff, 2026-12-15 exploded-view validation trace, 2026-12-16 axial-datum trace, 2026-12-17 CI-runtime trace and continuation index.
- FT17H assembly architecture and component inventory.
- `python/ft17h/assembly/driver.py`, `python/ft17h/exploded_views.py`, the assembly smoke test, aluminium-cover builder and report-only cover-interface diagnostic.
- Current PR metadata, branch ref, base comparison, exact-head workflow and uploaded artifact.

Loaded the preferred Skillselion skill `skill:github/awesome-copilot#freecad-scripts`. No FreeCAD API or builder code was changed in this increment, so no bundled API reference was needed.

## Live PR and branch relationship

- PR #64 head: `492c6674c2b0a0a4015a37c37830bfe59973b8d5`.
- Base branch: `investigation/ft17h-front-case-profile-scaffold`.
- Base SHA: `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`.
- GitHub comparison: 784 commits ahead, 0 behind; the base SHA is the merge base.
- PR remains open and draft. The stacked branch relationship is not merge approval.
- The handoff's candidate commit `1d7fda9ef582a1857010e483f1734f6b8b473cb4` is no longer the branch head. Its run #49526983679 is historical relative to the current head.

## Exploded-view implementation and validation

The feature is implemented, not an empty data-model scaffold:

- `python/ft17h/exploded_views.py` defines populated `complete_driver` and `motor_phase_plug_detail` presentations.
- The adapter stores canonical placements in persistent `FT17H_AssembledPlacement` properties, applies presentation-only translations to existing builder-owned objects, switches named views from the assembled baseline, and restores the assembled state after reopening an exploded document.
- `assembly/driver.py` supplies a stable-ID-to-existing-object presentation map. It does not create geometry or change component ownership.
- Interactive entry points include `build_ft17h_exploded_driver_assembly.FCMacro`, `build_ft17h_motor_phase_plug_detail.FCMacro` and `restore_ft17h_driver_assembly_presentation.FCMacro`.
- No native Assembly workbench dependency is used.

### Current exact-head CI

Run [#49965934265](https://github.com/incus-skills/open-baffle-lab/actions/runs/49965934265):

- Exact head: `492c6674c2b0a0a4015a37c37830bfe59973b8d5`.
- Result: **success**.
- Runtime: Debian Testing, FreeCAD `1.1.3+dfsg-3`; image manifest reports Python 3.14.11.
- Artifact [#17076970656](https://github.com/incus-skills/open-baffle-lab/actions/runs/49965934265/artifacts/17076970656), digest `sha256:3b9ab4c66955c87caa3cb85c579ebcaa0618a03cfd8eab5e706625d09d1c3ce7`, downloaded and inspected.

The artifact contains assembled and exploded FCStd documents plus JSON reports and the environment manifest. The assembly report records:

- 26 assembly objects and 26 persisted members/objects;
- 23 solid-bearing objects;
- 19 moved objects in `complete_driver`;
- `exploded_detail_view_switch=passed`;
- `exploded_restore_save_reopen=passed`;
- `save_reopen=passed`;
- `validation=passed`.

The current head's `headless_driver_assembly_smoke.py` explicitly snapshots the document object-name inventory, canonical placements and baseline BRep volumes before applying the exploded view. It asserts unchanged object inventory and volume, checks each expected presentation translation, checks that the detailed stack uses distinct object identities and has the requested dome → carrier surround → former → motor front-plate order, restores assembled placements, saves both states, reopens the assembled document, then reopens the exploded document and restores its canonical placements.

This is headless validation in the pinned Debian runtime. It does not establish visual usefulness or the user's local GUI behaviour. No Neko MCP / FreeCAD RPC connection was available; no local document inspection or interactive execution is claimed.

## Two-bevel cover diagnostic: construction finding

The current exact-head artifact's `cover-interface-diagnostic-report.json` confirms:

- The production aluminium-cover builder already has an inner annular closure from (20.75, -0.5) to (20.75, 0.0), length 0.5 mm. This is present in the production section; it is not a missing topological edge.
- The `TwoBevelThinWallCandidate` is a valid one-solid profile strip, volume approximately 1154.573 mm³. It intentionally omits the inner annular closure and is not a complete cap.
- The `TwoBevelFullCapCandidate` is a valid one-solid candidate, volume approximately 1976.181 mm³. It reuses the production builder's section stations, normal-offset rule and shallow inner closure; its equality with production geometry is implementation parity, not independent drawing validation.
- The production cover and full-cap candidate have the same reported volume. The 0.5 mm normal-offset return remains a `provisional_placeholder`.
- Production cover / horn-passage common volume is approximately 14.220 mm³. Production cover / mounting-flange common volume is zero, with minimum distance approximately 4.44e-16 mm.

These are BRep observations only. The cover/horn common volume is an intersection, not evidence of an accepted bond/contact interface. Zero common volume and near-zero distance at the cover/flange boundary do not identify or validate the physical mating face. No collision, fit or bond acceptance criteria have been adopted.

No production geometry, parameter, component builder, assembled placement or exploded offset was changed.

## Additional Library evidence search

Searched the user's Library for FT17H cover/annulus underside, edge-on and section evidence, and visually inspected relevant returned photographs, including:

- `fostex_ft17h-ldsound.ru-4.jpg`: separate annular cover shown face-on beside the exposed front assembly; three internal fixing positions are visible when the cover is absent, distinct from the four outer flange fasteners.
- `fostex_ft17h-ldsound.ru-5.jpg`: additional disassembled-driver view; it does not provide a calibrated edge-on cover section or reveal the underside seating surface.
- `fostex_ft17h-ldsound.ru-1.jpg`: assembled front view, not underside section evidence.

The additional indexed photographs do not resolve the underside profile, wall thickness, seat/contact surfaces or attachment method. No millimetre values were inferred from image proportions.

## Evidence boundary and next action

The exploded-view implementation and its reversible/persistent behaviour are validated in headless CI. The remaining GUI observation is separate: the user's local FreeCAD instance was not accessible through Neko MCP or RPC in this session.

The cover reconstruction has a more substantive unresolved evidence requirement. The drawing and available photographs do not establish the loose annulus's underside section or the surface to which it mates. Obtain one of:

1. an edge-on photograph of the loose annulus;
2. an underside photograph showing its seating/bonding face;
3. a manufacturer section drawing that identifies those surfaces; or
4. a physical section/measurement of the cover and its seat.

Until that evidence exists, retain the current shallow-cap construction and 0.5 mm return as provisional. Do not alter the production cover builder, promote the wall thickness, or treat the diagnostic BRep intersections as accepted physical fit.

The Devuan manual-dispatch alternative and local GUI inspection also remain outstanding. The available GitHub tool connection exposes repository reads/writes but no workflow-dispatch action; Debian exact-head CI is validated, while Devuan equivalence has not been newly tested here.

## One bounded next action

Acquire or locate an edge-on/underside view or physical measurement of the separate aluminium annulus and its mating seat. Reconstruct that section from the evidence, then compare it with the existing production profile before making any geometry change.
