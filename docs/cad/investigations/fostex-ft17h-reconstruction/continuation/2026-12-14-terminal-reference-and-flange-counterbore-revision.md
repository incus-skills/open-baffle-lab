# 2026-12-14 — Terminal reference and flange counterbore revision

## Working position

This continuation records two user-directed refinements to the FT17H modular assembly:
1. Use the side elevation in Library image `fostex_FT17H.png` to represent the two metal terminal positions relative to the PCB carrier.
2. Keep the four flange screw passages open through the bevel and flange, while limiting the counterbore to a shallow 0.8 mm bevel-zone recess rather than cutting through the complete flange thickness.

The work is on PR #64, branch `investigation/ft17h-modular-assembly`. The branch is an investigation contribution, not a merged project-state decision. Do not update shared `PROJECT-STATE.md`, `PROGRESS.md` or `CHANGELOG.md` before integration.

## Ingress and source authority

Re-read:
- `AGENTS.md`;
- `skills/agent-handoff-continuation/SKILL.md`;
- `skills/provisional-parameter-policy/SKILL.md`;
- `skills/fastener-interface-policy/SKILL.md`;
- `docs/cad/FREECAD-SKILL-REFERENCE.md`;
- `PROJECT-STATE.md`, latest `PROGRESS.md`, `CHANGELOG.md`;
- the continuation index and the exploded-presentation validation trace.

Loaded the repository's exact preferred Skillselion skill, `skill:github/awesome-copilot#freecad-scripts`, and its `references/geometry-and-shapes.md` guide before changing FreeCAD builders. The project runtime remains pinned to Devuan Freia / FreeCAD 1.1.3.

Inspected the actual Library image `fostex_FT17H.png` as a standalone image. Its right-hand side elevation shows the terminal pair below the rectangular carrier outline. The same image includes the drawing's Ø87 mm flange callout, which provides a raster registration reference. The image does not provide a direct dimension callout for terminal blade gauge or depth location.

## Terminal positions relative to the PCB carrier

### Source observation and provisional representation

The PCB builder previously stopped at a carrier plate and explicitly left terminal positions unresolved. It now returns a separate `TerminalMetalContacts` Part::Feature containing two simple blade-envelope solids, placed relative to the existing carrier:
- count: 2, status `observed`;
- X pair half-spacing: 8.2 mm, status `preliminary`, raster-derived from the side elevation and Ø87 mm drawing registration;
- blade envelope width: 2.6 mm, status `preliminary`, raster-derived;
- downward projection below the carrier lower face: 4.2 mm, status `preliminary`, raster-derived;
- blade thickness: 0.5 mm, status `preliminary`, visualisation-only placeholder;
- Y/depth position: carrier mid-depth, explicitly a projection assumption because the side elevation does not resolve depth.

These are not physical measurements. The rectangular envelopes do not claim the exact stamped bend/profile, metal gauge, solder pads, contact construction or conductor routing. The carrier board's existing width, depth, thickness and case-owned placement are unchanged.

The PCB builder returns the carrier and metal terminal envelope as separate objects. The assembly's stable `terminal_pcb` and `terminal_carrier_pcb` presentation groups include both, so exploded presentations move them together without duplicating geometry or changing builder ownership.

### Tests

The FreeCAD-independent architecture tests now check the observed count and parameter provenance/status. The assembly composition tests check that the terminal envelope is part of the PCB presentation group. The pinned FreeCAD headless smoke test checks:
- exactly two terminal solids;
- symmetric X placement at ±8.2 mm relative to carrier centre;
- contact at the carrier lower face;
- 4.2 mm downward projection;
- the provisional 2.6 × 0.5 mm cross-section envelope;
- no volumetric overlap with the PCB laminate.

The test does not claim physical fit, electrical continuity or exact terminal manufacture geometry.

## Flange mounting holes and counterbore

### User-confirmed and retained inputs

- Four mounting holes, Ø4.5 mm, on Ø76 mm PCD remain drawing-defined.
- The through-hole diameter is retained independently of the fastener head recess.
- Counterbore depth is now 0.8 mm, status `user_confirmed`, provenance is the user's explicit instruction on 2026-12-14.
- Counterbore diameter remains 7.0 mm and provisional; the candidate M4 socket-head envelope is not confirmation of original Fostex hardware.
- Flange plate thickness remains a 3.0 mm preliminary placeholder.
- The cover-mating bevel axial height remains 0.8 mm, user-confirmed.

### Geometry change

The through-hole sketch now starts at the lowest axial point of the bevel (`z = -bevel_height`) rather than at the bevel height evaluated only at the PCD radius. This avoids a partial cap where the conical bevel falls below the former sketch plane. The Ø4.5 mm holes therefore extend through the bevel and the full flange plate.

The separate counterbore pocket starts at the bevel's lower axial datum and has a 0.8 mm axial length, ending at the `z = 0` front-face datum. It is confined to the bevel-height envelope and does not cut through the flange plate. A guard prevents a counterbore depth greater than the available bevel height. The 7.0 mm diameter and original fastener/head clearance remain provisional.

This is a CAD construction definition; it does not establish the original fastener identity or prove physical seating. The precise counterbore/head interface remains unresolved.

### Geometric tests

The headless FreeCAD smoke test now probes all four mounting locations:
- a Ø4.4 mm internal test cylinder must have no common volume with the final flange, establishing an unobstructed Ø4.5 mm through path through bevel and plate;
- a cylinder within the Ø7 mm counterbore envelope and bevel-height zone must have no common volume with the flange;
- an annular probe immediately above the counterbore's `z = 0` limit must retain flange material, checking that the counterbore does not continue through the flange plate.

It also checks the four-hole count, Ø4.5 mm Hole feature diameter, ThroughAll mode, 0.8 mm Pocket length and the hole/counterbore sketch datum. These are geometric implementation checks, not physical fastener validation.

## Source changes

The principal source changes are:
- `python/ft17h/components/mounting_flange.py`: user-confirmed 0.8 mm counterbore depth; through-hole datum moved below the bevel; bevel-zone pocket guard and evidence metadata.
- `python/ft17h/components/terminal_pcb.py`: two separate image-derived terminal blade envelopes and explicit evidence/projection metadata.
- `python/ft17h/assembly/driver.py`: includes the terminal envelopes in the PCB presentation groups; refines unresolved-interface/evidence wording.
- `tests/test_assembly_architecture.py`: checks the new parameter statuses and values.
- `tests/test_driver_assembly.py`: checks that terminal envelopes travel with the PCB presentation group.
- `tests/headless_driver_assembly_smoke.py`: adds four-hole/counterbore BRep probes and terminal-to-carrier registration checks.
- `assembly/README.md`: documents both changes and their limits.

Code-bearing source at the latest pre-trace head is commit `96ab9287138304d0e779241f54de6cb109119cc4`. The changes were authored in commits `0050f9f9292b607dff3ae65baf6805fad3234e44`, `841ff9b6456edff85753bd290ffcc09596b65d7c`, `d87979c9c8c9114ca3789d2f39a8157c60ccbb1a`, `c395b87d9a0f0c55d2da5d49accb16e8287d03c3`, `7a947964eedd4a1d0afc6e5d232ddd380bfb472f`, `be23903c560cb7c5cbf4bf2a8a86428c849fa7d1`, `c7c421ef8f27b5c39d483ede7d4f17c356c5d3dd`, `50f22fc200b777649f8689e8781e791b283f5839`, `009afe9dbb7cd092c9287077305b94bec7f32e52` and `96ab9287138304d0e779241f54de6cb109119cc4`. Documentation-only continuation commits follow.

## Prior exploded-view validation gate

The previous exact-source run [#317](https://github.com/incus-skills/open-baffle-lab/actions/runs/49245517890), for source `923caeb66375c0f54df8b97287b342e8397e2601`, completed successfully under FreeCAD 1.1.3. The inspected artifact recorded both named exploded views switching successfully, 17 moved objects, exploded FCStd save, restoration after reopening, and canonical assembled FCStd save/reopen. This is the baseline before the present flange/terminal changes, not validation of the new head.

## Current state and next action

- PR #64: open, draft, not merged.
- Base branch: `investigation/ft17h-front-case-profile-scaffold`, SHA `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`.
- Code source SHA at the start of this trace: `96ab9287138304d0e779241f54de6cb109119cc4`.
- The present flange/terminal changes have not yet been executed in the pinned FreeCAD CI environment.
- No local FreeCAD instance or Neko RPC session is available in this session; no interactive inspection is claimed.

Next: obtain a fresh exact-head workflow run after the continuation/index commits. Inspect the first failing stage and report/artifact; do not weaken geometry assertions merely to obtain a green run. If green, review the resulting FCStd/report and ask the user to inspect the terminal orientation and flange counterbore presentation in FreeCAD 1.1.3. Keep PR #64 draft and unmerged pending that reconciliation.


## Follow-on: paired front-case/terminal helper updated

A subsequent source review found that the standalone `assembly/front_case_terminal.py` helper still described terminal geometry as unmodelled, even though its PCB builder now returns the two side-elevation envelope solids. Updated the helper's evidence boundary and return contract to expose the terminal-contact placement and the terminal-pair parameter references. The helper composes the same builder-owned objects; it does not create duplicate terminal geometry.

This follow-on is commit `b624edf079c5e4ceefa329268974d88293350f92`. Exact-source pull-request and push workflows were both triggered:
- [Run #344](https://github.com/incus-skills/open-baffle-lab/actions/runs/49250468051) (pull request)
- [Run #343](https://github.com/incus-skills/open-baffle-lab/actions/runs/49250452813) (push)

Both were in progress at the time of this update. The earlier [run #342](https://github.com/incus-skills/open-baffle-lab/actions/runs/49250278235) tests source `47ae5feaa107e61da150af29231e04f4d947a824`, which contains the flange/terminal builder and smoke-test changes but predates this paired-helper follow-on. Treat #343/#344 as the exact-current-source validation gate.


## CI failure diagnosis and provenance correction

The first workflow runs for the flange/terminal revision (#339–#342) failed before FreeCAD geometry execution, in the pure-Python architecture test. The exact assertion expected the `terminal_pair_half_spacing` provenance string to name `fostex_FT17H.png`; the value and status were present, but that particular provenance string only named the Ø87 mm drawing callout and omitted the image filename. The remaining 36 tests passed. The motor-geometry and top-level assembly smoke stages were skipped because the earlier pytest step failed.

This was a provenance-record/test-contract mismatch, not a FreeCAD API or BRep failure. Corrected the source provenance to explicitly identify Library image `fostex_FT17H.png` in commit `21fbdea5618b4b0f17bd9e00ad54e158eba5d731`. No geometry or parameter value changed.

At the time of this note, the new exact-head workflow for `21fbdea5618b4b0f17bd9e00ad54e158eba5d731` had not yet appeared in the Actions run list. The existing runs #343–#347 are on earlier source heads and cannot validate this correction. Re-check the live Actions list for the new head before claiming the tests have rerun.


## Paired-helper test fixture follow-on

The paired composition helper's existing unit-test fake still returned only a PCB object and omitted the newly returned terminal-contact object and its parameter references. Updated `test_front_case_terminal_assembly.py` to provide both builder-owned objects and assert that their placements are shared and the side-view terminal positions propagate through the helper. This is a test-fixture contract update; it does not change geometry. Commit: `9c3ff40c790cab03fd9223f433bbb4a78e8ffb10c`.

The exact-head workflow for this latest test fixture commit was not yet visible at the time of this note. Run #350 is for earlier head `39da92de7f3d34c19505c80aeefc750b3a62f80a` and predates this fixture update. Re-check the live Actions list for the branch head.


## Follow-on: terminal depth projection made editable

The side elevation does not constrain terminal position through the PCB carrier's Y/depth axis. The initial mid-depth placement was explicitly described as an assumption but was a literal in the builder. To preserve the provisional-parameter policy, added editable `terminal_depth_offset` (default 0.0 mm, status `preliminary`) relative to carrier mid-depth. The resolver constrains the blade envelope to remain within the carrier depth; the builder metadata and paired composition helper expose the offset and its provenance.

Updated the FreeCAD-independent interface/architecture tests, paired-helper test fixture, and headless smoke test to validate the offset and its default projection. No other board dimensions, terminal X/Z positions or envelope values changed. Principal follow-on commits include `0f67dfbb066fd4dfe751a674a2d1233b44fc97e9`, `4b923b963c77b54153f7543231eae929e90da66b`, `1406d1e6a8003049b3aa37b1f33cf673171f41de`, `76f04af98acd5c3e02ffe526a01c283f7060851d`, `319a5e5c3a7db193b0cb230a838297d4de577a35`, `1d7e79d1f748c6e548d7230936028ecba0d7dc3f` and `fa96cc942af440c977a5e9e00c071bf8b2f5c107`. Documentation follow-ons record the editable assumption.

A new exact-head run is required for this parameterisation and its tests; earlier workflows did not include these commits.


## Latest source and exact-head validation

The top-level assembly handle now also exposes the terminal-contact placement directly, with a corresponding regression assertion. This is commit `471e27b112c245cf44e88ce5a46a352dfee76e53`; the test update is `58ef8752675ba9ab2a60b68dc70ab1d7eb20dad8`.

The latest code-bearing source head is `58ef8752675ba9ab2a60b68dc70ab1d7eb20dad8`. Exact-source workflows are:
- [Run #374](https://github.com/incus-skills/open-baffle-lab/actions/runs/49251237091) (pull request)
- [Run #373](https://github.com/incus-skills/open-baffle-lab/actions/runs/49251227397) (push)

Both were in progress at the last poll. The preceding #367–#372 runs cover earlier source revisions in the same sequence; prefer #373/#374 for the latest code and test state. Documentation-only commits after the code head do not alter the tested Python sources.


## Source provenance and placement follow-on

The editable terminal-depth offset is now exposed in both the paired front-case/PCB helper and the top-level assembly handle. The top-level `placements` map includes `terminal_contacts`, and the assembly composition regression test checks that it shares the case-owned placement with the PCB carrier. The side-view source image is also named explicitly in the terminal-gauge and depth-offset parameter provenance and asserted by the architecture tests.

Relevant follow-on commits: `471e27b112c245cf44e88ce5a46a352dfee76e53`, `58ef8752675ba9ab2a60b68dc70ab1d7eb20dad8`, `df718db5939549d934540117303a4eb1a3b076f1`, and `5748b0d59885ba60f2c492f7de8a3eb55567276c`.

The latest code-bearing head is `5748b0d59885ba60f2c492f7de8a3eb55567276c`. Runs #373–#376 were still in progress or testing earlier source revisions at the last poll. Re-check the Actions list for a run on this exact head; do not treat an earlier green or failed run as validation of the latest provenance assertions.


## FreeCAD smoke-test report failure and correction

The exact-source runs #351/#352 for commit `9c3ff40c790cab03fd9221ae465f5384e8ffb10c` passed all pure-Python tests and the motor geometry smoke test, then reached the top-level assembly smoke test. Assembly construction, flange/terminal BRep checks, both exploded views, save/reopen and placement restoration all completed. The failure occurred only while constructing the final JSON report: the newly added report fields dereferenced `flange_hole.Diameter` and `flange_counterbore.Length` after the original FreeCAD document had been closed. This is the same class of stale document-proxy error previously corrected for the phase-plug support count.

Corrected the smoke test to capture all flange, terminal, PCB and voice-coil report metrics as plain scalar/dictionary values while the original document is still live, then use only those values after close/reopen. No CAD geometry, placement, parameter or test acceptance condition was relaxed. The correction is in commits `327a59b707ab9d1bc4b7250429afc0a370a1cda2` and `dadb3dfb18b575023a17db4d21332204b812370f`; the latter replaces all post-close report dereferences with the captured metrics.

Exact-head workflows for corrected source `dadb3dfb18b575023a17db4d21332204b812370f`:
- [Run #386](https://github.com/incus-skills/open-baffle-lab/actions/runs/49251679471) (pull request)
- [Run #385](https://github.com/incus-skills/open-baffle-lab/actions/runs/49251671481) (push)

Both were in progress at the last poll. This is the current gate for the new flange and terminal checks.
