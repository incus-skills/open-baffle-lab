# 2026-12-17 — Debian-default CI runtime and Devuan alternative

## Operator direction

The operator requested that the existing Devuan image configuration remain available as an option while Debian becomes the new default.

## Runtime implementation

- Added `.github/freecad-ci/Dockerfile`, based on `debian:testing-slim`, installing the exact `freecad=1.1.3+dfsg-3` package and `python3-pytest` at image-build time.
- Added `.github/workflows/build-freecad-ci-image.yml`; it publishes the prebuilt runtime to GHCR when the image definition changes or by manual dispatch.
- Image build run [#49910673237](https://github.com/incus-skills/open-baffle-lab/actions/runs/49910673237) completed successfully. The Docker build executed the Dockerfile's FreeCAD executable/version assertion and produced:
  `ghcr.io/incus-skills/open-baffle-lab/freecad-ci@sha256:da256b98464508a2cf67c17fe397ac03036f79707de8fa5071d36f6487ea2838`.
- Updated `.github/workflows/freecad-ci.yml`: Debian GHCR image is the default for push and pull-request validation; manual workflow dispatch offers `debian` and `devuan`. Devuan retains its original pinned image digest and installs/asserts the same FreeCAD package version only when selected. Geometry test commands and report assertions are shared.
- Updated `docs/cad/FREECAD-COMPATIBILITY.md` to record Debian as primary CI, Devuan as the manual alternative, and the two pinned image identities.

## Stale test expectation correction

The exact-head Devuan run [#49910690430](https://github.com/incus-skills/open-baffle-lab/actions/runs/49910690430) successfully initialized its container, installed FreeCAD and reached the pure-Python suite. It failed two assertions that still encoded the superseded 1.0 mm / `user_confirmed` horn projection and old -8.9 mm horn station. This is a stale test-contract failure, not a runtime failure.

Updated:
- `test_assembly_architecture.py`: expect 0.1 mm and `calculated`, matching the operator-approved 49.5 mm drawing datum.
- `test_driver_assembly.py`: expect horn station Z=-8.0 mm, matching the same drawing-governed datum.

No geometry builder, model parameter, or smoke-test assertion was changed in this correction.

## Validation state

- Debian image publication: **passed**, run #49910673237, image digest recorded above.
- The image build ran the FreeCAD command-line version check, but the full project test suite has not yet been demonstrated in the Debian image.
- Default Debian exact-head workflow run #49951077369 (head at the CI workflow switch) was rerun after its first container initialization was cancelled. Its second attempt was observed in progress at container initialization; no geometry test result or pass is claimed.
- A later exact-head run is required for the latest branch head after the compatibility-policy documentation update.
- Devuan alternative has not yet been manually dispatched against the corrected test expectations.
- No local FreeCAD GUI, Neko MCP or RPC inspection is claimed.

## Next bounded action

Obtain a successful Debian-default exact-head run and inspect all test results and uploaded JSON/FCStd artifacts. Then run the same workflow with manual input `runtime=devuan` to verify the retained alternative. If Debian initialization fails at GHCR authentication or image pull, inspect the container initialization log before changing the image or geometry code.

## Debian exact-head run and report-contract correction

- Debian-default PR run [#49951273363](https://github.com/incus-skills/open-baffle-lab/actions/runs/49951273363) on `ae3d492de74de5fc9cbdf9d2011a2265d467bc7e` successfully pulled the pinned GHCR image, initialized the container, and reported FreeCAD `1.1.3+dfsg-3` / FreeCAD 1.1.3.
- The complete pure-Python suite passed: 59 tests and 2 subtests. Motor, aluminium-cover, and horn/unified-phase-plug smoke tests passed. The top-level assembly smoke script itself also printed PASS after its save/reopen checks.
- The workflow nevertheless failed its post-smoke JSON assertion because it expected the obsolete key `user_confirmed_vs_drawing_implied_protrusion_conflict_mm`. The current report schema intentionally records the historical value as `superseded_user_confirmed_vs_drawing_protrusion_difference_mm`; the report already emits that field and value. This is an assertion/schema-name mismatch, not a geometry failure.
- Corrected only the workflow assertion to use the authoritative report key in commit `e58ef313405211f376dba54fcc530c1822802810`. No geometry builder, parameter, smoke-test geometry, or report schema was changed.
- A fresh exact-head Debian run is now required to verify the corrected workflow assertion and continue into the report-only cover-interface BRep diagnostic. The uploaded artifact from #49951273363 remains available for inspection, but the run is not green.
- Devuan manual-dispatch validation remains outstanding. No local FreeCAD GUI, Neko MCP or RPC inspection is claimed.

## Exact-head Debian validation and artifact inspection — passed

- Current PR #64 head at validation: `d37d3dcb43585820ab7298afc5e26e8ad1bfbb02`. PR run [#49951532720](https://github.com/incus-skills/open-baffle-lab/actions/runs/49951532720) completed successfully on the Debian Testing / FreeCAD `1.1.3+dfsg-3` image.
- All job steps passed: image initialization; pure-Python tests; motor, aluminium-cover and horn/phase-plug smoke tests; top-level assembly smoke; report-only cover-interface BRep diagnostic; artifact upload.
- Artifact [#17069087664](https://github.com/incus-skills/open-baffle-lab/actions/runs/49951532720) (SHA-256 `8289af63fd9372d1068de564e0e5016bd4c87ca83e6ab733486d152eee4b634d`) downloaded and inspected. It contains six FCStd validation documents and the associated JSON reports/environment manifest.
- Assembly report: 26 objects and 26 persisted members; 23 solid-bearing objects; 19 moved objects in the complete-driver exploded presentation. Exploded detail switching and assembled/exploded save-reopen restoration both passed. Phase-plug unified shape is valid and one solid; dome axial clearance is 0.5 mm. The assembly's drawing-defined horn-to-rear-case distance is 49.5 mm with zero residual; calculated mouth projection is 0.1 mm. These are CAD/CI observations, not physical fit measurements.
- Cover-interface diagnostic: all reported candidate BReps are valid and save/reopen persistence passed. The production cover and two-bevel full-cap candidate have the same reported volume (~1976.181 mm³); the production cover intersects the drawing-envelope candidate by ~1976.181 mm³ and the thin-wall candidate by ~1117.944 mm³. The horn passage intersects each candidate by ~14.220 mm³. The report explicitly defines this as diagnostic only, with no fit/collision acceptance criteria. These intersections are not evidence of an accepted bond interface or a resolved cap topology. The 0.5 mm wall remains provisional; the drawing-envelope candidate remains image/drawing-derived, not a measured solid or manufacturing wall definition.
- The drawing-envelope candidate persists as one valid solid; two-bevel full-cap candidate persists as one valid solid. The thin-wall profile strip persists as one valid solid but is explicitly not a complete cap. No production geometry was changed by this diagnostic.
- PR #64 remains open and draft, based on `investigation/ft17h-front-case-profile-scaffold`; GitHub reports mergeable. The base is an ancestor of the current head (compare reports 764 commits ahead, 0 behind). This stacked relationship is intentional and is not an integration/merge approval.
- The Devuan manual alternative has not been dispatched in this session: the available GitHub connection exposes read and file operations but no workflow-dispatch action. Its YAML selection and pinned image remain in place; runtime equivalence is not yet verified.
- No local FreeCAD GUI/Neko MCP/RPC observation is claimed. Interactive visual inspection remains a separate evidence source.

## Next bounded action

Resolve the cover-interface evidence question before altering production geometry: identify which drawing-defined surfaces are intended to meet/bond and whether the aluminium cover is a cap, a profile strip, or another topology. Use the inspected report and FCStd artifacts to target a drawing/section comparison; do not infer a manufacturing wall or accept BRep overlap as fit. Separately, run the existing manual `runtime=devuan` workflow when a workflow-dispatch mechanism is available.


## Cover-section topology clarification — 2026-12-17

### Ingress and references

- Re-read AGENTS.md, skills/agent-handoff-continuation/SKILL.md, PROJECT-STATE.md, PROGRESS.md, this continuation and its index.
- Inspected the current assembly component inventory, top-level assembly macro, modular assembly builder, aluminium-cover builder, mounting-flange builder, cover section record and report-only BRep diagnostic.
- Loaded Skillselion skill skill:github/awesome-copilot#freecad-scripts and read SKILL.md, references/geometry-and-shapes.md, and references/scripting-fundamentals.md.
- Inspected Library drawing fostex_FT17H.png. It contains the flange/horn side elevation and dimensions, but does not explicitly label aluminium sheet gauge, underside bond-face construction or a separate cover-wall section.

### Finding: the inner annular closure is already constructed

- The production builder freecad/python/ft17h/components/aluminium_cover.py defines a closed revolved section: top annulus, two-bevel outer contour, provisional 0.5 mm right-normal offset return, and an inner-radius closure back to the top annulus.
- The builder's final profile segment runs at the inner radius from Z=-0.5 mm to Z=0 mm. The closure therefore exists in the current CAD topology; it is not an omitted edge requiring invention. The 0.5 mm thickness remains provisional_placeholder, and the presence of this CAD edge does not establish physical correspondence.
- The diagnostic's TwoBevelFullCapCandidate reproduces the same profile and closure rules as the production builder. Its equality to production cover (same ~1976.181 mm³ volume) is implementation parity, not independent drawing validation.
- The separate thin-wall candidate remains a profile strip only (~1154.573 mm³) and omits the inner closure; it is not a complete cap and not a production alternative.

### Interface findings and limits

- Latest artifact #17070370871 from successful Debian run #49952125947 was downloaded and inspected (artifact digest sha256:68fffb472d6e4de155dbf479e8267730458647cd7e7338d0b9c347fdfcb9ed2c). It records production-cover/horn-passage common volume ~14.220 mm³, and production-cover/mounting-flange common volume 0 mm³ with minimum distance ~4.44e-16 mm.
- The non-zero cover/horn common volume is a BRep intersection, not proof of an intended bond/contact or accepted physical fit. The zero-volume, near-zero-distance cover/flange relationship establishes boundary proximity only; it does not identify the physical bond face. No fit/collision acceptance criteria are defined.
- Updated the report-only diagnostic to record the production section profile, explicitly check the inner closure against the provisional wall parameter, and distinguish implementation parity from independent validation. It changes no production geometry.
- Updated aluminium-cover-section.md with the current builder topology, CI results and unresolved physical/drawing interpretation. No component builder, parameter value, assembly placement or production shape was changed.

### Exact-head validation

- Diagnostic clarification commit: 8046c21beb3516046395293e4ee6f9c63bac10a3.
- Cover section evidence update commit: 9974d11be1d8a26aaa82899d09deb92ce16d91b3.
- Exact-head Debian push run #49952836894 is in progress. At last inspection it was still initializing the container; no result is claimed yet.
- Last fully successful exact-head Debian run remains #49952125947 on bdbd2a78bdb44686cc8a4307b829bb9b0ada9d26.
- Devuan manual-dispatch remains untested because the connected GitHub tools do not expose workflow dispatch. No local FreeCAD GUI/Neko MCP/RPC observation is claimed.

### Next bounded action

Wait for and inspect exact-head run #49952836894, including the new report fields and saved FCStd artifact. If it passes, retain the current provisional shallow-cap builder and record the remaining requirement as physical/drawing evidence for the actual underside bond face and horn interface; do not fabricate a new cap or wall. If it fails, correct only the diagnostic/report contract, not production geometry.

## Exact-head diagnostic clarification validation — passed

- Diagnostic code commit `8046c21beb3516046395293e4ee6f9c63bac10a3` passed exact-head Debian run [#49952836894](https://github.com/incus-skills/open-baffle-lab/actions/runs/49952836894). Workflow conclusion: success. All pure-Python, motor, cover, horn/phase-plug, top-level assembly, report-only cover-interface diagnostic and artifact-upload steps passed.
- Artifact [#17069109422](https://github.com/incus-skills/open-baffle-lab/actions/runs/49952836894) (digest `sha256:bb27cdbd212e07bdb19ce2b1b1f0cddfeaecce00c56bac9ad97351d25a63a73c`) downloaded and inspected. It confirms `save_reopen=passed`, inner annular closure present at radius 20.75 mm from Z=-0.5 to Z=0 (0.5 mm length, parameter still provisional), and explicitly records the full-cap candidate as non-independent.
- Pairwise results remain: production cover/horn passage common volume ~14.220 mm³; production cover/mounting flange common volume 0 mm³ with minimum distance ~4.44e-16 mm. These are BRep observations only, not accepted contact/bond/collision outcomes.
- No production geometry or parameter changed. The report-only diagnostic and section documentation clarify that the closure exists in the current builder but its physical correctness and intended mating interface are not established.
- Follow-up documentation commits: section record `9974d11be1d8a26aaa82899d09deb92ce16d91b3`; continuation trace `f252945bedd93fc24130b267f3cfb94c9cd10b2f`; continuation index `d62389d9671aca91000459b5ff783adbaa1cadd1`; progress `109159477e97d60580ce596fff26866c0e5a0ed2`. The present final trace/index/progress updates will supersede those intermediate documentation commits.
- Current branch head before these final record updates: `109159477e97d60580ce596fff26866c0e5a0ed2`. PR #64 remains open/draft and 772 commits ahead / 0 behind its scaffold base. No merge is authorised.

## Next bounded action and evidence gate

The CAD closure question is now answered at the construction-topology level: the builder already closes the section. What remains unresolved is whether that provisional shallow-cap section corresponds to the physical aluminium cover and how its underside mates/bonds to the horn/front-case assembly. The available drawing does not dimension the wall or explicitly label the bond face. Further production geometry changes require a dimensioned section, physical inspection/measurement, or another authoritative source identifying those surfaces. Until such evidence exists, retain the current provisional builder unchanged. Devuan manual dispatch and local FreeCAD GUI/Neko inspection also remain outstanding.
