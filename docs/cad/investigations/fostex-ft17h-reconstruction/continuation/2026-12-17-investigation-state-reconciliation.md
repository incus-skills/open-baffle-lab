# 2026-12-17 — FT17H investigation-state reconciliation

## Scope and branch state

This is a documentation reconciliation on `investigation/ft17h-modular-assembly`, PR #64. It updates the current-state entry points that still described the early flange-only stage or stated that FreeCAD execution had not occurred. It does not change component builders, parameters, tests, workflow configuration or geometry.

- PR #64 was open/draft at branch head `71960c8eb82d444facf4183bcc5df768bf8f671b` before this documentation increment.
- Validated CAD source head: `4e269ba5aa9cda0b6ed27223a190e4face0f21dd`, exact-head Debian push run #49977425809 passed.
- Validated documentation head: `4d099225356647f7ce669f509d1c5ec6e828ecac`, exact-head Debian PR run #49979722095 passed all 15 steps. Subsequent changes before this increment were continuation/index documentation only.
- Runtime: Debian Testing-derived pinned image, FreeCAD `1.1.3+dfsg-3`; Devuan Freia remains optional/manual only.

## Reconciliations

1. `INVESTIGATION-STATE.md` now describes the current modular-builder/top-level-assembly stage and records the current CI evidence, governing 49.5 mm axial datum, 0.1 mm calculated projection, remaining cover-interface uncertainty and separate local GUI gate. The original flange-only macro is retained as historical development, not the next action.
2. `aluminium-cover-section.md` no longer says the modular cover builder has not been executed. It distinguishes hosted BRep/save-reopen validation from local GUI inspection, drawing correspondence and physical conformance.
3. `freecad/assembly/README.md` and `freecad/assembly/component-inventory.md` now identify the earlier motor/relief FreeCAD-validation-pending statements as superseded by later pinned-runtime smoke validation, while preserving provisional parameter and physical-fit boundaries.
4. This record is indexed in the continuation directory.

## Current engineering boundary

- The complete-driver and motor/phase-plug exploded presentations have passed headless placement, object-inventory, BRep-volume, detail-switching and assembled/exploded persistence checks.
- The 49.5 mm horn-mouth-to-rear-case surface distance is the governing axial relation; the calculated cover-rear-reference projection is 0.1 mm. The former 1.0 mm value is superseded history.
- The separate aluminium annulus is supported by teardown-photo evidence, but its underside section, seat, attachment method and physical wall thickness remain unknown. The 0.5 mm return is a provisional model parameter only.
- Local interactive FreeCAD GUI/Neko inspection remains unperformed. No local document was opened or visually inspected in this increment.
- No CAD source, workflow, geometry, physical-measurement claim or evidence classification was changed.

## Next action

Perform the local interactive exploded-view inspection when the user's FreeCAD/Neko environment is available. In parallel, obtain edge-on/underside or physical section evidence for the cover before changing its production builder. No further CI runtime migration or Devuan dispatch is needed for the default validation path.


## Exact-current-head CI and artifact inspection — 2026-12-17

The previously initializing PR workflow has now completed successfully on the exact then-current PR head `bfaf46bf22e10fd7b6adca308a0c3aea2a11974e`:

- Debian Testing / FreeCAD `1.1.3+dfsg-3`, PR workflow run [#49980386526](https://github.com/incus-skills/open-baffle-lab/actions/runs/49980386526), job #154059797583: success. All 15 job steps completed; the Devuan-only package-install step was skipped as designed.
- Artifact [#17082441862](https://github.com/incus-skills/open-baffle-lab/actions/runs/49980386526/artifacts/17082441862), `freecad-1.1.3-motor-validation`, downloaded and inspected. ZIP SHA-256: `f48ab9cc63837f373bdc5b9b8390ed23d6c5036c6157d9468a7f7e7d364b4856`.
- The assembly report records 26 objects and 26 persisted members, 23 solid-bearing objects, 20 complete-driver exploded moves, three independently exploded concealed motor fasteners, successful exploded detail switching and assembled/exploded save-reopen restoration.
- FreeCAD runtime identity in the report: `1.1.3`, build `20260725`, commit `145529fe741292ff0b3977a01195bf0247425794`.
- The axial diagnostic records the drawing-governed 49.5 mm horn-mouth-to-rear-case distance with zero residual; mouth Z=-8.0 mm and 0.1 mm projection beyond the cover rear reference. The report's user-confirmed projection field is now 0.1 mm.
- The production cover report records a valid one-solid BRep and save/reopen, but explicitly retains the 0.5 mm return as provisional. The cover-interface report explicitly says BRep overlap/proximity does not establish the physical bond/contact interface.
- Five interface classes remain unresolved in the assembly report: rear motor magnetic circuit/backplate, terminal exact stamped profile/gauge/pads/solder/lead routing, concealed motor fastener catalogue/thread/substrate engagement, flange counterbore head clearance/fastener identity, and physical seating/clearance of the front acoustic clamp stack.

This run validates the exact PR head at the time of execution. The artifact is headless CI evidence, not local GUI inspection or physical conformance. No CAD source, workflow, builder, parameter or geometry was changed by this validation-recording increment.

## Next action

The CI gate for the current head is complete. The remaining useful work is not another repeat CI run: it is local interactive inspection of the existing exploded presentations when the user's FreeCAD/Neko environment is available, plus evidence acquisition for the cover underside/seat/bond and the unresolved physical interfaces. Keep production geometry unchanged until those evidence gates are met.


## Documentation-head CI closure — 2026-12-17

The documentation-only continuation/index commits advanced the PR from the previously validated CAD/source head without changing executable source. The exact resulting PR head `4b4257b800d7943c5b0023ea2c80f9d97a557010` has now also passed the Debian Testing / FreeCAD `1.1.3+dfsg-3` workflow:

- PR run [#49980722868](https://github.com/incus-skills/open-baffle-lab/actions/runs/49980722868), job #154060916854: success. All 15 test/report steps completed successfully; the Devuan-only installation step was skipped as intended.
- This closes the previously pending status recorded in the PR description. The artifact and detailed CAD metrics were already inspected from run #49980386526 on the identical executable CAD/test/workflow content; run #49980722868 independently re-executed all those tests on the documentation-updated exact head.
- No CAD source, test, geometry or workflow change was made in this closure entry.

The next gate remains interactive inspection in the user's local FreeCAD environment and evidence-led resolution of physical interfaces. Do not manufacture a local GUI result or change production geometry based on headless diagnostics.


## Exact-head CI artifact inspection — run #49980722868

Downloaded and inspected the artifact produced by the successful exact-head run above:

- Artifact [#17081509764](https://github.com/incus-skills/open-baffle-lab/actions/runs/49980722868/artifacts/17081509764), `freecad-1.1.3-motor-validation`; ZIP SHA-256 `c97857dd06446c0bcd6999ab92f008584660b25388aecac57bce985ae2ac28f5`.
- Contains six FCStd documents (motor/surround, aluminium cover, horn/phase plug, cover diagnostic, assembled driver and exploded driver) plus five JSON reports, the pinned-image manifest and OpenCascade library inventory.
- The exact-run assembly report independently records 26 objects and 26 persisted members, 23 solid-bearing objects, 20 exploded moves, three independent concealed fasteners, detail switching and exploded save/reopen restoration all passed. The 49.5 mm horn-to-rear-case relation has zero residual; calculated projection is 0.1 mm. The former 1.0 mm projection is explicitly marked superseded.
- The exact-run cover report records one valid solid, 0.5 mm provisional wall thickness and save/reopen. The interface diagnostic retains the explicit boundary that BRep intersection/proximity is not physical fit or bond acceptance. Motor and unified phase-plug reports also pass their BRep and persistence checks.
- Artifact report scope explicitly excludes physical fit, collision acceptance, acoustic, thermal, magnetic and electrical validation. All unresolved interface classifications remain active.

This artifact provides exact-run headless evidence; it does not resolve local GUI inspection or physical interface evidence.


## Horn-mouth lateral-profile correction — 2026-12-17

The user identified the lateral projection in Library file `fostex_FT17H.png` as the controlling horn-mouth profile. The image was retrieved and inspected. It shows the tractrix reaching the inner mouth diameter, followed by a flat annular top and a vertical outer-diameter wall; there is no external bevel.

Implemented on PR #64:

- `front_case.py`: removed the forced outer-mouth endpoint that connected the offset wall to the outer land with a diagonal segment. The revolved meridian now carries the normal-offset wall to the mouth, continues radially across the flat annular top, then descends at constant outer radius to form the sharp 90-degree external corner. The tractrix interior is unchanged.
- Updated the planar annular-face highlight area to describe the actual flat top.
- Added `test_horn_mouth_profile.py` to check the inner-diameter tractrix endpoint, radial flat and vertical outer-diameter segment.
- Commits: `9321c1e`, `acbe86f`, `720203f`. Current PR head `720203f39c9789c1d3c3abea8d401cbb77cd16bb`.
- New exact-head CI run [#49984970950](https://github.com/incus-skills/open-baffle-lab/actions/runs/49984970950) is in progress. Previous successful CI predates this geometry correction and is not evidence for it.

No aluminium-cover geometry, flange geometry, horn tractrix equation, throat, axial datum or physical-interface claim was changed. Await CI before treating the corrected profile as validated.


## Horn-mouth smoke-test correction — 2026-12-17

The first CI attempt after the lateral-profile geometry change exposed a stale test expectation, not a geometry failure: the existing horn/phase-plug smoke test still required two separate coplanar annular faces (wall-top band plus land). FreeCAD produced one continuous planar annulus, with measured area `209.1044070229368 mm²`, which is the intended lateral-drawing topology: tractrix inner mouth, flat annular top to the outer diameter, then vertical external wall. The previous test expected separate face areas `102.541584213` and `106.562822810 mm²` and therefore rejected the correct merged face.

Corrective changes:

- Updated `headless_horn_phase_plug_smoke.py` to require the single full flat annular face from the 40 mm tractrix mouth ID to the outer land diameter; report fields now describe that one face rather than two separate bands.
- Corrected the direct meridian regression test's outer-mouth vertex index so it checks the first point on the reversed outer profile, not its final throat endpoint.
- Commits `47ccde9` and `59f06f1`; current PR head `59f06f176b62c728c99760f45b2dc25d80ad39bd`.

CI run [#49985048313](https://github.com/incus-skills/open-baffle-lab/actions/runs/49985048313) failed only at the horn/phase-plug smoke test due to that obsolete two-face assertion. Motor, cover and preceding pure-Python checks passed. The separate first run [#49984970950](https://github.com/incus-skills/open-baffle-lab/actions/runs/49984970950) was cancelled during container initialization before checkout and provides no test result. The corrected exact-head run has not yet appeared in the workflow-run listing; do not claim validation until it runs and passes.


## Second horn-mouth geometry correction — remove diagonal offset-endpoint segment

Inspection of the failed exact-head run #49986547410 showed the top-level assembly still rejected the expected mouth annulus. A closer profile review established that the earlier endpoint override was itself wrong: forcing `outer_profile[0]` radially to the OD moved the endpoint but left a diagonal segment between that point and the next normal-offset tractrix sample. That was the bevel still visible to the user.

Correct construction now preserves the natural normal-offset tractrix endpoint, then explicitly appends:

1. A radial (constant-Z) shoulder from that natural outer-wall endpoint to the specified OD.
2. A constant-radius vertical OD wall from the shoulder down to the mouth plane.
3. The lower flat annular mouth face closing from OD back to the tractrix inner mouth ID.

The inner tractrix still terminates at Ø40 mm. The existing 0.8 mm parameter is the radial extension beyond the nominal wall envelope; with the 0.8 mm wall the total planar inner-ID-to-OD annular width is 1.6 mm. No aluminium-cover, flange, throat, tractrix equation or axial datum value changed.

Tests now check both the meridian and generated BRep:

- `test_horn_mouth_profile.py` checks the untouched natural offset endpoint, horizontal upper shoulder, vertical OD segment, horizontal lower mouth annulus and no zero-length edges.
- `headless_horn_phase_plug_smoke.py` checks the full planar mouth-annulus area and a real cylindrical face at the outer radius.
- `headless_driver_assembly_smoke.py` uses the authoritative revolution profile for its meridian diagnostic, checks the full inner-ID-to-OD planar face and vertical cylindrical OD BRep, and reports both extension and total annular width.

Relevant commits: `7907346`, `77d2b46`, `d9cfc37`, `1df3132`, `84a0691`, `61f3267`, `65ec16b`, `a4e7e3e`. Current code/test head `a4e7e3e690f4da44376f54308513bc31af1a14d1`.

CI run [#49987316361](https://github.com/incus-skills/open-baffle-lab/actions/runs/49987316361) is queued/pending against that exact code/test head. Run #49986547410 failed in the assembly smoke at the old 0.8 mm annulus-area assertion; the updated expected face now spans the inner ID to the OD. Do not claim validation of this correction until #49987316361 passes, including both BRep-level horn assertions and assembly save/reopen.


## Exact-head validation of the unbevelled horn-mouth BRep — 2026-12-17

The stronger exact-head Debian run has now passed on code/test head `f98d8601196159470524adcfc9c0dfc97a57c96e`:

- Workflow run [#49987443109](https://github.com/incus-skills/open-baffle-lab/actions/runs/49987443109), Debian Testing / FreeCAD `1.1.3+dfsg-3`, job #154082781651: **success**. All 15 job steps passed; the Devuan-only install step was skipped as intended. The targeted horn/phase-plug test, top-level assembly smoke and report-only cover-interface diagnostic all passed.
- Artifact [#17085329137](https://github.com/incus-skills/open-baffle-lab/actions/runs/49987443109/artifacts/17085329137) downloaded and inspected. ZIP SHA-256: `1d40766dd67224c28a51b5ede02566e0654ca8f01f37145be1fc7d8492560429`. It contains six FCStd documents, five JSON reports, the pinned Debian manifest and OCCT library inventory.
- Generated horn BRep report: Ø40.0 mm inner mouth; Ø43.2 mm outer diameter; 0.8 mm radial extension beyond the nominal 0.8 mm wall envelope (1.6 mm total ID-to-OD flat annulus); outer-wall shoulder Z height 0.7998569623 mm; one cylindrical face at the vertical OD; planar mouth-annulus area 209.1044070229 mm². The targeted BRep assertions also found the separate planar radial shoulder at the natural offset-wall station.
- Top-level assembly BRep checks independently found the full planar inner-ID-to-OD mouth annulus, the upper radial shoulder, and the vertical cylindrical OD. Assembly report: 26 objects, 26 persisted members, 23 solid-bearing objects, 20 exploded moves; detail switching and assembled/exploded save-reopen passed.
- Axial datum remained unchanged: 49.5 mm horn-mouth-to-rear-case surface distance, zero residual, calculated cover projection 0.1 mm. Aluminium cover and flange builders were not changed.

The bevel correction is now validated in the generated FreeCAD BRep and by the full assembly run. This remains headless CI validation; local visual inspection in the user's GUI is still separate.


## Interactive FreeCAD stale-import diagnosis — 2026-12-17

The user reported that the corrected horn outer bevel was still visible in local FreeCAD despite successful headless BRep validation. Inspection of the top-level macro identified a local execution-path risk: `build_ft17h_driver_assembly.FCMacro` previously imported `ft17h.assembly.driver` directly without clearing Python's process-level module cache. Rerunning a macro in the same FreeCAD GUI process can therefore retain the pre-pull `ft17h.components.front_case` module and its old builder function, even when the checkout's source file has changed.

Corrected the top-level macro:
- Canonicalises and prepends the macro checkout's own `python/` package root to `sys.path`, removing duplicate entries first.
- Evicts `ft17h` and every `ft17h.*` child from `sys.modules` before importing the assembly driver, preventing stale package and aliased builder imports.
- Prints the exact `front_case.py` source path loaded by FreeCAD.
- Prints the expected local meridian stations: inner tractrix mouth, natural offset-wall endpoint, radial shoulder outer endpoint and vertical OD lower endpoint; also prints the rebuilt horn body's BRep validity/solid count/bounds.

Macro change commit: `3b759229ee4f2221eed233df30d6cef05fc9947f`. Current PR head at this record: `3b759229ee4f2221eed233df30d6cef05fc9947f`. Debian run [#49988610401](https://github.com/incus-skills/open-baffle-lab/actions/runs/49988610401) is in progress at container initialization; it validates the branch's existing component/assembly suites but does not interact with the user's GUI process.

User-side refresh after pulling the current branch: rerun the repository's `build_ft17h_driver_assembly.FCMacro` (not an older standalone/integrated macro copy). The console must print a `front_case.py` path under this checkout and the profile stations. A fresh FreeCAD process is a fallback if another extension retains stale references. Do not infer successful local visual replacement solely from CI.


## Macro reload validation and exact CI artifact — 2026-12-17

The Debian run triggered by the macro bootstrap fix has now completed successfully:

- Run [#49988610401](https://github.com/incus-skills/open-baffle-lab/actions/runs/49988610401), on macro commit `3b759229ee4f2221eed233df30d6cef05fc9947f`, passed all 15 job steps using Debian Testing / FreeCAD `1.1.3+dfsg-3`. Devuan-only install skipped as intended. Component/horn/assembly/cover diagnostic tests and artifact upload all passed.
- Artifact [#17086621292](https://github.com/incus-skills/open-baffle-lab/actions/runs/49988610401/artifacts/17086621292) downloaded and inspected; ZIP SHA-256 `24282c1c30103cc98aae183294b2cbf8a979ccaa653db1d6ab13a90badb1df57`.
- Targeted horn report confirms Ø40.0 mm ID, Ø43.2 mm OD, 1.6 mm total mouth annular width, 0.7998569623 mm upper wall station, one vertical cylindrical OD face, 209.1044070229 mm² mouth annulus; BRep and save/reopen passed.
- Full assembly report independently confirms the vertical OD face, full annular area, 26 persisted members, 23 solid-bearing objects, 20 exploded moves and assembled/exploded save-reopen/detail switching.
- The macro's Python cache eviction itself is not executed by headless component tests; it is the local GUI execution-path fix. It prints the loaded `front_case.py` path and four profile stations so the user can confirm the current checkout is being loaded.

Current branch head after the macro change and documentation updates: `90a181326b4c0e6bdd38076bf149f211040de1c7`. The executable macro change is commit `3b759229`; subsequent commits `a42f4ed` and `90a1813` are trace/index only. The user must fetch/pull this branch before rerunning the macro. If the console path does not point inside this checkout, the wrong macro/repository copy is being executed. Also avoid the older integrated `build_ft17h_component_assembly.FCMacro`; use `build_ft17h_driver_assembly.FCMacro` from this branch.

## Aluminium-cover two-part observation and topology check — 2026-12-17

The user reported that the aluminium cover appeared to consist of two parts in their interactive model. The saved CI FreeCAD document from run #49988610401 was inspected:

- The AluminiumCover PartDesign Body contains one connected solid (solid_count=1), and that solid count is preserved after save/reopen.
- The Body contains two child features: CoverSection (a sketch) and CoverRevolution (the physical revolved feature). These are feature history inside one Body, not two physical pieces.
- MountingFlange is a separate top-level assembly component from AluminiumCover; it is not a second constituent of the cover. The exploded view deliberately keeps the cover distinct from the surrounding assembly.

Code/test clarity updates:
- Corrected the aluminium-cover smoke-test docstring and report policy, which had said no single-solid contract while the test itself already asserted exactly one solid.
- Renamed the Body and child labels to make the one-piece cover / construction-sketch / revolved-solid distinction explicit.
- Full-driver assembly smoke now enforces exactly one aluminium-cover Body in the top-level assembly, exactly one connected solid, the expected two feature-history children, and no extra cover-named shape objects outside the Body.
- Top-level macro now prints cover Body identity, BRep validity, solid count, volume, child feature history and any additional cover-named shape objects in a reused document. It also lists MountingFlange separately. It does not automatically delete user objects.

Commits:
- 48fc25c — correct one-solid topology policy in the cover smoke test.
- c5cdde1 — relabel cover Body and child features.
- 8eeca36 — enforce one Body / one solid / no stray external cover geometry in full assembly smoke and report.
- c4bf549 — add live FreeCAD console diagnostics for cover and extra cover-like objects.
- 5f28260 — label the Body as one-piece aluminium cover.
- 0c6f417 — document the topology finding and interpretation.

The prior exact artifact's one-solid result is evidence about a clean generated document, not proof about a user's already-open/reused document. The updated macro diagnostics distinguish a stray legacy object outside the Body from the separate MountingFlange assembly component. Await exact-head Debian CI before treating the strengthened regression checks as passed. Local visual identification remains dependent on running the latest macro in the user's checkout.

### Cover duplicate-detector false positive correction

The first full-assembly execution of the new duplicate detector rejected MountingFlange because its descriptive label includes “cover-mating shoulder”. This was not a second cover object. The detector was narrowed to stable object names containing “cover” or an explicit ComponentID of “aluminium_cover”; it no longer treats an unrelated component label as identity. The one-Body / one-solid / feature-history assertions remain intact. Corrective commits: f6cf68d (assembly smoke), 04b5bce (macro console diagnostic). Exact-head rerun #49992500614 is in progress.


## User-confirmed front-to-rear stack and rear-entry motor screws — 2026-12-17

The physical retention sequence was restated and confirmed by the user as:

`horn -> phase_plug_ring -> cardboard_dome_voice_coil_carrier -> dome -> voice_coil -> motor_face`.

The cardboard carrier is an annular dome/voice-coil carrier located around the dome skirt at the motor-front datum; the dome cap projects hornward. The former/winding extends rearward into the magnetic gap. The phase-plug ring retains the stack from the horn-facing side.

The three motor screws were previously oriented incorrectly. That revision is superseded:
- Heads and Phillips recess now face the rear-facing side of MotorFrontPlate at local Z=front_plate_depth (currently Z=3.0 mm).
- MotorFrontPlate owns the rear-entry counterbores and through-bores.
- Shanks extend forward in -Z through the motor face toward the carrier/dome/phase-plug/horn stack.
- Candidate head interval: [1.2,3.0] mm; candidate shank interval [-6.8,1.2] mm, derived from 3.0 mm plate depth, 1.8 mm head, 8.0 mm under-head length.
- The Phillips cross recess opens on the rear-facing head surface.
- Candidate identity (M2.5/ISO7045-style) and all screw/head/seat dimensions remain provisional; receiving thread/substrate and engagement unresolved.

The XY positions were expressly retained from the original bare-drive photo and four-flange-hole registration, not recomputed as part of the orientation change:
- r=24.7 mm, phase=84.2° in FreeCAD +Y-up.
- centres: (2.4960905404, 24.5735535081), (-22.5293668695, -10.1250989359), (20.0332763290, -14.4484545722) mm.
- source derivation: 126.8/195.1 × 38 mm, with four flange holes drawing-defined on Ø76 mm PCD; three larger front-case apertures and three bare-drive motor screw heads are the image evidence. This is image-derived preliminary, not metrology.
- The separate Ø7.1 mm central drawing datum and four flange fasteners are not this screw pattern. The earlier 10.8 mm feasibility seed and 281° legacy screen-space angle are historical superseded states.

Implementation changes: motor.py rear-entry bores/counterbores; fasteners.py reversed candidate screws; front_acoustic_stack.py retention relation; exploded_views.py places screw heads behind the motor face; headless motor/full assembly tests check axial intervals and unchanged XY pattern; pure-Python stack/exploded tests check ordering and rear-entry direction; top-level macro prints head/shank intervals.

Validation history: run #50088744578 passed all 63 pure-Python tests and two subtests but failed in the FreeCAD motor smoke because _candidate_screw was passed the resolved wrapper rather than its nested motor_parameters record (KeyError: front_plate_depth). Corrected in commit ca66f7f03dca93219c341df54c6807b62067d222. The exact-head Debian run [#50089295365](https://github.com/incus-skills/open-baffle-lab/actions/runs/50089295365) is initializing against the corrected code. The reversed screw geometry is not considered validated until that run passes the motor and top-level assembly smoke tests and its report confirms the rear-entry head/shank intervals and three unchanged XY centres.


## Assembly stack assertions corrected for exploded presentation state — 2026-12-17

The first stack-clearance correction measured the intended support-to-dome interface, but it still read `Shape.BoundBox` after the test had switched into `motor_phase_plug_detail`. The resulting 1.8 mm measurement was contaminated by exploded-view translations. Diagnostic values showed the FreeCAD BRep bounds already reflected the active object placement, while the test also added the current placement a second time. The ring-to-dome value (3.5 mm) was a different interface and was not the 0.5 mm parameter's definition.

Corrected the stack test helper to reconstruct the assembled world-Z bounds from the captured pre-explosion placements: take each current BRep bound, then translate by `baseline_placement - current_presentation_placement`. It checks rotations are unchanged by the presentation. Stack relations are now measured against the assembled arrangement even though the document is currently in the exploded detail view.

This preserves all physical placements, geometry and provisional values. The rearmost phase-plug support to dome apex clearance remains the existing 0.5 mm placeholder; the ring-to-dome gap remains a separate measured diagnostic. No screw positions, screw directions, stack member placements or physical dimensions were changed in this test correction.

Commit `2dbe48c427f5cd55497df526eed922e0e7440799` contains this test-only assembled-frame correction. Exact-head Debian run [#50092372440](https://github.com/incus-skills/open-baffle-lab/actions/runs/50092372440) is in progress; earlier run #50091692352 reached the diagnostic and showed the exploded-view offset was being incorrectly included. Do not call the rear-entry screws or full stack regression fully validated until #50092372440 completes.


### Hidden phase-plug source placement capture

The first assembled-frame stack assertion attempt failed with `KeyError: PhasePlugCarrier`: the ring Body is a hidden construction/source object inside the unified phase-plug assembly, so it is not included in the visible `presentation_objects` placement manifest. The full stack assertion nevertheless needs its assembled position to inspect the physical source features without treating them as exploded presentation members.

Added a separate `baseline_document_placements` snapshot of every document object's placement before the exploded views are applied. The physical stack BRep helper now restores its bounds using this complete baseline map; the existing `baseline_placements` map remains limited to visible presentation members and continues to govern the explode/restore inventory and persistence assertions. No hidden source object is added to the presentation or assigned a display offset.

Commit `893ebe14aa8a1bbbff671d55cff26252193ad862` contains this test-only bookkeeping change. Exact-head Debian run [#50092852125](https://github.com/incus-skills/open-baffle-lab/actions/runs/50092852125) is queued. The physical support/dome clearance remains the 0.5 mm provisional parameter; no geometry or dimension change was made.


## Exact-head Debian validation of user-confirmed stack and rear-entry motor screws — 2026-12-17

The corrected complete assembly has now passed the exact-head Debian Testing / FreeCAD `1.1.3+dfsg-3` workflow:

- Run [#50092852125](https://github.com/incus-skills/open-baffle-lab/actions/runs/50092852125), executable test head `893ebe14aa8a1bbbff671d55cff26252193ad862`, job #154443417975: **success**. All 15 job steps succeeded; the optional Devuan install was skipped as intended. Pure-Python motor/voice-coil tests, motor geometry smoke, aluminium-cover smoke, horn/phase-plug smoke, full driver assembly smoke, and cover-interface diagnostic all passed.
- Artifact [#17133509130](https://github.com/incus-skills/open-baffle-lab/actions/runs/50092852125/artifacts/17133509130) downloaded and inspected. ZIP SHA-256: `cf95c8b3d22beaa9b667a5f1255f0d037433251278a4c314f36bfd90c81b643f`. It contains canonical and exploded assembly FCStd files, motor/cover/horn/cover-interface FCStd documents, five JSON reports, Debian image manifest and OCCT library inventory.

### Rear-entry screws: exact-run assembly report

- Three separate Phillips candidate solids; head entry face is the rear-facing motor-plate face at local Z=`front_plate_depth`.
- Head interval: `[1.2, 3.0]` mm. Shank interval: `[-6.8, 1.2]` mm; shank direction is `-Z` forward toward the horn/front-case stack.
- Head seat clearance and forward shank through-bore clearance passed in the motor host BRep.
- Three XY centres preserved exactly (motor-local mm): `(2.4960905404, 24.5735535081)`, `(-22.5293668695, -10.1250989359)`, `(20.0332763290, -14.4484545722)`. Radius `24.7 mm`, phase `84.2°` in +Y-up. This remains image-derived preliminary from the original bare-drive JPG / four drawing-defined Ø76 PCD flange-hole registration, not metrology.
- The three screw heads were independently exploded.

### Exact-run physical stack and assembly presentation

- Reported physical order: `horn -> phase_plug_ring -> cardboard_dome_voice_coil_carrier -> dome -> voice_coil -> motor_face`.
- Rearmost phase-plug-support to dome-apex clearance: `0.5 mm` (the existing provisional parameter).
- Assembled ring-to-dome gap: `0.5 mm`, calculated in the assembled frame, not from exploded placements.
- Assembled global Z bounds (mm): phase-plug ring `[3.808002, 5.808002]`; cardboard carrier `[10.808002, 11.608002]`; dome `[6.308002, 10.808002]`; voice-coil former `[10.808002, 18.808002]`; winding `[10.808002, 13.308002]`; motor face `[10.808002, 13.808002]`. These bounds describe overlapping/nested component envelopes, not six disjoint slabs.
- Assembly report retains 26 direct/persisted members, 23 solid-bearing objects, 20 exploded moves. Detail switching, assembled/exploded restoration and save/reopen passed.

The prior assembly assertion failures were test-coordinate issues: the BRep bounds already reflected object placements, then the helper added placements again; later the stack test evaluated physical relationships while detail-exploded offsets were active; and the hidden `PhasePlugCarrier` source object was not in the visible presentation placement map. The final test reconstructs assembled world bounds from a separate pre-explosion placement snapshot of all document objects, while keeping the visible presentation/restore manifest separate. No physical geometry, screw centre, screw parameter, phase-plug clearance value or stack placement was changed to force a pass.

The executable geometry and test changes are on head `893ebe14aa8a1bbbff671d55cff26252193ad862`; subsequent commits update only this continuation record and its index. PR #64 remains open/draft and unmerged.
