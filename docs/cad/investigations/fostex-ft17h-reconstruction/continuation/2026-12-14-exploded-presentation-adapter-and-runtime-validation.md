# 2026-12-14 — Exploded presentation adapter and runtime validation

## Working position

The assembled FT17H driver baseline has now passed the pinned Devuan Freia / FreeCAD 1.1.3 CI smoke test. This clears the previously recorded gate for implementing a reversible exploded presentation.

Two named views are now populated and connected to a FreeCAD document-object placement adapter. The adapter is presentation-only: component builders remain the geometry authorities; assembled placements are captured as persistent restore values; and view offsets do not represent physical separation, tolerances, service clearances or an inferred disassembly sequence.

The adapter and its expanded headless persistence test have been committed, but the new workflow run has not yet passed. No GUI visual inspection is claimed.

## Assembled baseline: exact-head CI result

The narrow stale-proxy correction in `headless_driver_assembly_smoke.py` was validated by two successful runs against source commit `0b2917936f25896539e7bba42ddaf2c3db1488bb`:

- [Run #284](https://github.com/incus-skills/open-baffle-lab/actions/runs/49244016052)
- [Run #285](https://github.com/incus-skills/open-baffle-lab/actions/runs/49244007049)

Both completed all workflow steps under Devuan Freia / FreeCAD `1.1.3+dfsg-3`: pure-Python motor/voice-coil tests, motor geometry smoke test, and top-level driver assembly smoke test.

The uploaded `driver-assembly-validation-report.json` was inspected from both artifacts. It records:
- validation passed;
- 21 direct assembly members and 21 persisted members;
- 19 solid-bearing objects;
- three phase-plug support solids;
- PCB/case placement, orientation and BRep clearance checks passed;
- former/pole clearance and winding/gap containment passed;
- phase-plug bullet/support/carrier axial ordering passed;
- positive phase-plug/dome axial clearance of 0.5 mm;
- FCStd save/reopen passed.

The report's declared scope excludes physical fit, collision, acoustic, thermal, magnetic and electrical validation. The five unresolved interfaces remain recorded in the report. The two artifacts were generated from the same source SHA and provide duplicate successful workflow evidence, not independent geometry definitions.

## Exploded presentation implementation

### Stable object map

`python/ft17h/assembly/driver.py` now returns a `presentation_objects` map from stable component IDs to the existing builder-owned document objects. It maps top-level components and the nested identities needed by the motor/phase-plug detail. This map creates no geometry and does not change builder ownership.

### Named provisional views

`python/ft17h/exploded_views.py` now defines:
- `complete_driver`: separates cover, rear housing, phase-plug group, motor, carrier surround, voice-coil envelopes and terminal PCB for a broad assembly view;
- `motor_phase_plug_detail`: separates the motor-front representation, carrier surround, phase-plug bullet, supports and carrier, dome/former/winding envelopes, and terminal PCB.

The offsets are explicitly illustrative display translations. They are not image-scaled or physically derived, and they do not imply a removal order. The assembled front case/horn remains the reference body in the complete view.

### Reversible FreeCAD adapter

The adapter uses ordinary FreeCAD document-object placements; it does not depend on the native Assembly workbench or TechDraw APIs. It:
- captures each mapped object's canonical assembled placement in a persistent `App::PropertyPlacement`;
- applies translations in the assembly coordinate frame while leaving BRep geometry unchanged;
- restores the saved assembled placement before switching between named views;
- records the active presentation ID on the assembly parent;
- restores the canonical placements from a reopened exploded FCStd without needing the original Python builder handle.

Entry points:
- `build_ft17h_exploded_driver_assembly.FCMacro`
- `build_ft17h_motor_phase_plug_detail.FCMacro`
- `restore_ft17h_driver_assembly_presentation.FCMacro`

The original `build_ft17h_driver_assembly.FCMacro` remains the assembled-state entry point.

### Tests added

The FreeCAD-independent architecture tests now check that both named views are populated, use known component identities and retain provisional status; duplicate component identities in one step are rejected.

The headless FreeCAD assembly smoke test now additionally:
- captures the assembled placements;
- applies the complete-driver view and checks expected translations;
- checks document object inventory and shape-volume invariance;
- switches to the motor/phase-plug detail and back;
- saves an exploded FCStd;
- restores and saves the canonical assembled FCStd;
- reopens the exploded FCStd and restores its assembled placements from persisted properties.

No component builder, component geometry, dimensional parameter or physical assembly placement definition was changed by the presentation work.

## Current source and workflow state

- PR: [#64](https://github.com/incus-skills/open-baffle-lab/pull/64), open and draft; not merged.
- Base: `investigation/ft17h-front-case-profile-scaffold`, SHA `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`.
- Current PR head at this trace: `70686d05d0cd827a626a41e21bdbbd59a0e133b2`.
- Expanded smoke-test source commit: `02a9f6ae3b9f39eb0dd1a004415decfbd34e2011`.
- [Run #311](https://github.com/incus-skills/open-baffle-lab/actions/runs/49245209328), for that smoke-test source, was still installing pinned FreeCAD at last poll. Its tests had not yet run.
- [Run #305](https://github.com/incus-skills/open-baffle-lab/actions/runs/49245115967), for an earlier source revision in the same implementation sequence, was also still installing FreeCAD. Run #311 is the relevant expanded-test gate.
- Documentation and macro-only commits after the smoke-test source do not change the Python adapter or smoke test.

No local FreeCAD installation or Neko RPC session is exposed in this session. The user has not yet inspected either new view in the GUI. Remote headless CI, when green, will establish the pinned runtime and persistence behaviour, not visual usefulness.

## Remaining uncertainties and next action

1. Obtain the conclusion and artifact for run #311. Do not mark the exploded adapter validated before the expanded smoke test completes.
2. If run #311 passes, inspect `driver-assembly-validation-report.json` for the new exploded-view switch and save/reopen/restore fields, then update this trace and the continuation index with the exact result.
3. If it fails, use the exact failing stage and correct the adapter/test without changing component builders or physical geometry unless independent BRep evidence demonstrates a construction defect.
4. Ask the user to synchronize to the verified PR head and inspect both named views in FreeCAD 1.1.3. Visual offset quality, occlusion and useful framing remain human inspection questions.
5. Keep PR #64 draft and unmerged until the runtime gate and user visual review are reconciled.

The next action is to poll run #311, not to infer success from the earlier assembled-baseline runs.


## Follow-on: first expanded smoke-test failure and handle correction

Run [#311](https://github.com/incus-skills/open-baffle-lab/actions/runs/49245209328), source commit `02a9f6ae3b9f39eb0dd1a004415decfbd34e2011`, completed with failure in the new presentation stage. The pure-Python interface tests and motor geometry smoke test passed; the assembly smoke test reached the phase-plug, dome-clearance and fastener-reference checks, then failed at `handle["presentation_objects"]` with a missing-key exception.

The mapping had been constructed in `assembly/driver.py` but was not included in the returned assembly handle. This was a wiring omission, not a FreeCAD placement, geometry or persistence failure. Corrected by adding the existing map to the returned handle in commit `923caeb66375c0f54df8b97287b342e8397e2601`. No component builder, geometry, parameter, assembled placement or exploded offset changed.

The corrected source needs a fresh pinned-runtime run. The earlier run #305 also failed in the assembly smoke stage, but run #311 provides the exact stage and missing-key diagnosis for the expanded test.


## Follow-on: corrected handle wiring is under pinned-runtime revalidation

The corrected assembly-handle source commit is `923caeb66375c0f54df8b97287b342e8397e2601`. Its exact-source workflow is [run #317](https://github.com/incus-skills/open-baffle-lab/actions/runs/49245517890).

At last poll:
- container setup and checkout had passed;
- installation of pinned FreeCAD and test dependencies was in progress;
- pure-Python tests, motor geometry smoke test and expanded top-level assembly/exploded-presentation smoke test had not yet run.

The current PR branch head after the continuation updates is `49b5f81f7df91de172c0c6f343578d8e50f82824`; PR #64 remains open, draft and unmerged. Do not infer the expanded presentation test has passed from the earlier assembled-only baseline.


## Superseding result — exact-source run #317 passed

The corrected assembly-handle source commit `923caeb66375c0f54df8b97287b342e8397e2601` was validated by [run #317](https://github.com/incus-skills/open-baffle-lab/actions/runs/49245517890), which completed successfully under the pinned Devuan Freia / FreeCAD 1.1.3 environment. All workflow steps passed, including pure-Python interface tests, motor geometry smoke test, and the expanded top-level assembly/exploded-presentation smoke test.

The artifact `freecad-1.1.3-motor-validation` was inspected. Its `driver-assembly-validation-report.json` records:
- validation passed; 21 direct assembly members, 21 persisted members and 19 solid-bearing objects;
- three phase-plug support solids and 0.5 mm positive phase-plug/dome axial clearance;
- complete-driver exploded presentation applied, with 17 moved document objects;
- switching between the complete-driver and motor/phase-plug detail views passed;
- exploded FCStd save, persisted assembled-placement restoration after reopen, and canonical assembled FCStd save/reopen passed.

This establishes the adapter's pinned-runtime and persistence behaviour at that exact source SHA. It does not establish visual usefulness, physical separation distances, physical fit or collision conformance. The user has not yet inspected the views in the GUI.

Subsequent flange and terminal-reference changes are recorded separately in `2026-12-14-terminal-reference-and-flange-counterbore-revision.md` and require their own exact-head CI run. This result supersedes the earlier pending-run status above.
