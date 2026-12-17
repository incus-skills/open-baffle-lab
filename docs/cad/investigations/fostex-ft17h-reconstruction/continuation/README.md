- [2026-12-17 — Debian-default CI runtime migration](2026-12-17-ci-runtime-migration.md): exact-head diagnostic clarification run #49952836894 passed; artifact confirms the inner annular closure already exists in the builder and save/reopen persists. Full-cap diagnostic is explicitly non-independent; cover/horn BRep overlap and cover/flange proximity remain unresolved as physical interfaces pending source evidence.

- [2026-12-17 — Debian-default CI runtime migration](2026-12-17-ci-runtime-migration.md): cover-section topology clarification finds an inner annular closure already present in the production builder; full-cap diagnostic is not independent evidence; cover/horn overlap and cover/flange proximity remain uninterpreted without interface acceptance criteria. Exact-head run #49952836894 pending.

- [2026-12-17 — Debian-default CI runtime migration](2026-12-17-ci-runtime-migration.md): Debian exact-head PR run #49951532720 passed all FreeCAD 1.1.3+dfsg-3 stages, including assembled/exploded persistence and report-only cover-interface diagnostics. Artifact #17069087664 inspected; 26 members persisted, 19 exploded placements, 49.5 mm axial datum / 0.1 mm projection. Cover-interface overlap remains diagnostic and unresolved; Devuan dispatch and local GUI inspection remain outstanding.

- [2026-12-16 — Drawing-governed horn axial datum](2026-12-16-drawing-governed-horn-axial-datum.md): operator decision sets the 49.5 mm horn-mouth-to-rear-case drawing dimension as governing and the calculated projection to 0.1 mm. Follow-up corrected JSON report key exports and endpoint identity; first exact-head CI attempt failed during container image pull before tests, so corrected-head CI/artifact inspection remains pending.

- [2026-12-16 — Drawing-governed horn axial datum](2026-12-16-drawing-governed-horn-axial-datum.md): records the operator's explicit decision that the drawing-defined 49.5 mm horn-mouth-to-rear-case distance governs; the active horn projection is recalculated as 0.1 mm, while the former 1.0 mm user-confirmed value and 0.9 mm difference remain historical only. Source/test commits are recorded; exact-head CI is pending.

- [2026-12-15 — Exploded presentation exact-head validation and report serialization repair](2026-12-15-exploded-presentation-exact-head-validation.md): confirms the existing complete-driver and motor/phase-plug detail presentations, reversible placement adapter and save/reopen restoration. Report serialization was repaired without geometry or assertion changes; run #49584369400 passed on `e3af1e81e94a7f2888d7f7866ffd3ec28f9ff7d7`. A stale one-bevel meridian diagnostic was then replaced with the aluminium-cover builder's actual ten-point two-bevel section; exact-head run #49585768959 passed on `fa524d496bc06f1744b119a91a1323941ad1f974`, with 2-D and 3-D cover/horn boundary distances agreeing at 0.507765 mm. Artifact #16901359128 records 26 direct/persisted members, 23 solid-bearing objects and 19 moved objects. Raster registration now provisionally favours the 49.5 mm endpoint being the horn mouth; this conflicts with the user-confirmed 1.0 mm projection by 0.9 mm and requires an operator decision. Local GUI visual inspection remains outstanding.

- [2026-12-15 — Registered lateral profile and horn/cover datum reconciliation](2026-12-15-registered-lateral-profile-and-horn-cover-datum.md): mitered two-bevel production cover passes exact-head CI. Axial drawing's 49.5 mm dimension endpoint is ambiguous between horn mouth and aluminium-cover surface; report records both conditional interpretations (0.1 mm projection or 49.4 mm cover-to-rear-case distance) and preserves the user-confirmed 1.0 mm projection pending operator identification of the referenced line.

- [2026-12-14 — Calibrated lateral profile and horn/cover relationship](2026-12-14-calibrated-lateral-profile-horn-cover-relationship.md): calibrates the drawing's X/Y raster scales independently, records an unlabelled central profile step of approximately 0.88 mm, relates it to the current 1.0 mm horn/cover placement and 0.9 mm overall-depth discrepancy, and leaves the datum mapping/geometry correction unresolved pending a full lateral overlay.

- [2026-12-14 — Assembly persistence pass and complete pure-Python suite expansion](2026-12-14-horn-mouth-annular-face-boundary.md): records exact-head run #578 passing both assembled/exploded persistence checks; expands CI from 7 to all 11 pure-Python test modules, identifies and repairs the previously uncollected missing `triangle()` fixture, and records the next exact-head run as pending.

- [2026-12-14 — Bonded aluminium cover thin-cap construction](2026-12-14-horn-mouth-and-unified-phase-plug.md): adds a provisional 0.5 mm thin annular cap with offset outer wall and underside bond face; explicitly excludes cup wall/base and horn-mouth outer bevel. Adds focused BRep/save-reopen smoke and CI stage. Exact-head validation pending; motor smoke double-close corrected, but complete assembly PCB terminal-edge relief probe remains failing at 4.368 mm³ and bond-face coincidence remains untested.

- [2026-12-14 — Aluminium-cover topology test correction](2026-12-14-aluminium-cover-topology-test-correction.md): records the revised construction distinction between the joined horn/flange/bevel structure and the separate 0.5 mm bonded aluminium cover; diagnoses workflow run #564 as a stale `solid_count == 1` postcondition after a valid two-solid BRep passed save/reopen; removes that unsupported exact-count gate. Structural fusion and explicit bond-interface validation remain outstanding.



- [2026-12-14 — Ordered exploded stack and FreeCAD CI efficiency](2026-12-14-ordered-exploded-stack-and-ci-efficiency.md): separates dome, cardboard carrier-surround, coil former and motor front plate into the user-specified horn-to-motor order; keeps the phase-plug carrier distinct; adds object identity/order smoke assertions; runs both FreeCAD geometry smoke suites in one FreeCADCmd process and avoids duplicate push/PR feature-branch runs. Exact-head CI result pending; the prior PCB terminal-facing relief probe remains a blocker.

- [2026-12-14 — Terminal carrier outline and male spade geometry refinement](2026-12-14-terminal-carrier-outline-and-spade-geometry.md): adds the photo-observed central carrier-edge relief, keeps the 180° outward orientation, parameterises the male 3 mm flat spade shoulder/tip and provisional rivet heads, and replaces the failed point test with a BRep notch probe. The horn's existing 0.8 mm annular BRep face now receives a contrasting GUI display colour. A FreeCAD BRep probe then exposed that ignored TopoShape.rotate() return values prevented the 180° transformation reaching the PCB and terminals; commit 4146a9be9cd008d1cc889b31d051536ed422798d applies returned shapes consistently. Exact-head CI is pending; the cover face for the 1 mm projection remains to be confirmed. The 0.8 mm annular land and 1 mm rear-face projection exist in the previous generated BRep, but the user's latest visual report leaves the intended cover face unresolved; do not move axial geometry before confirming the datum.

- [2026-12-14 — Outward terminal carrier and visible horn-mouth revision](2026-12-14-outward-terminal-and-visible-horn-mouth-revision.md): rotates the PCB and attached features 180° so male spade tabs point outward, adds a provisional rounded carrier outline and shaped tab profiles, and registers the horn mouth 1 mm beyond the cover rear face. Exact-code-head Devuan Freia / FreeCAD 1.1.3 run #49281386069 passed with save/reopen; artifact #16748668310 confirms 180° PCB orientation, two male spade tabs, 0.8 mm planar annular BRep land and 1.0 mm cover projection. The assembled mouth-to-rear-case distance is 50.4 mm against the drawing's 49.5 mm datum (0.9 mm discrepancy).

- [2026-12-14 — Rear feature, terminal assembly and horn-mouth edge correction](2026-12-14-rear-terminal-and-horn-mouth-correction.md): adds the user-confirmed Ø51 × 2 mm concentric rear projection, 0.8 mm flat horn-mouth annulus, riveted 3 mm spade terminals with 4 mm attachment lands/45° bend/35° rivet-centred splay, and a retaining-screw centre reference; records the unresolved 0.9 mm conflict between the 1 mm horn protrusion and existing axial drawing stations. Exact-head CI is pending.

- [2026-12-14 — Terminal reference and flange counterbore revision](2026-12-14-terminal-reference-and-flange-counterbore-revision.md): records the two metal terminal positions from the Library drawing's side elevation as provisional PCB-relative envelopes, and the user-confirmed 0.8 mm flange counterbore depth with through-holes carried through bevel and plate; exact-head FreeCAD CI remains pending.

- [2026-12-14 — Exploded presentation adapter and runtime validation](2026-12-14-exploded-presentation-adapter-and-runtime-validation.md): records the green assembled baseline, two provisional named exploded views, persistent reversible FreeCAD placement adapter, headless save/reopen/restore checks, and the pending exact-source runtime gate.

- [2026-12-14 — Exploded-view revalidation and current assembly CI blocker](2026-12-14-exploded-view-revalidation-and-ci-blocker.md): rechecks live PR #64 state, confirms the named exploded views remain empty planned scaffolds without a FreeCAD presentation adapter, records the 105-commit local/live discrepancy and exact-head carrier/support CI failure, and bounds the next action to resolving the pinned-runtime coordinate diagnostic.

# FT17H reconstruction continuation traces

Continuation traces are created at genuine session or agent handoff points. Each trace records the observer/working position at handoff, actions performed in that session, changed artefacts, results created, tooling state, failures and the next useful action.

Do not create a trace that pretends to describe work not actually performed. The initial investigation state was reconstructed from repository records and the preceding conversation; it is not a verbatim session trace.

## Current status

- [2026-12-14 — Horn-mouth annular face boundary and exact-head validation](2026-12-14-horn-mouth-annular-face-boundary.md): records the distinct 0.8 mm annular BRep face correction and its pinned FreeCAD 1.1.3 validation; run #575 reached the top-level assembly after all geometry/interface assertions, then exposed four resolved terminal-reference values missing from the PCB builder handle. Commit `4a591f7c5b0c252b39d370cb0f97c5af0b93ff55` restores those reference values without changing geometry; exact-head run #577 is pending. Exploded switching and both FCStd persistence paths remain unverified.

- [2026-12-14 — Persistent carrier/support CI failure and coordinate diagnostics](2026-12-13-phase-plug-profile-and-dome-orientation.md) — records failed exact-head assembly smoke test and adds raw BRep-bound/placement diagnostics before further geometry changes.

- [2026-12-14 — Carrier/support BRep terminal-face correction](2026-12-13-phase-plug-profile-and-dome-orientation.md) — fixes the 0.3 mm carrier/support joint offset exposed by FreeCAD 1.1.3 CI; exact-head rerun pending.

- [2026-12-14 — Forward phase-plug assembly and dome clearance](2026-12-13-phase-plug-profile-and-dome-orientation.md) — separates the phase-plug carrier from the motor clamp datum and derives bullet/support/ring placement to maintain a positive provisional axial gap ahead of the dome; exact-head CI and user visual inspection pending.

- [2026-12-14 — Cylindrical phase-plug barrel support datum](2026-12-13-phase-plug-profile-and-dome-orientation.md) — moves the radial-support contact from the taper onto the constant-radius barrel and adds a source-level regression test; dome clearance remains unresolved.

- [2026-12-13 — PCB orientation, phase-plug/dome diagnostic and fastener interface follow-up](2026-12-13-phase-plug-profile-and-dome-orientation.md) — records current source placement, axial overlap diagnosis, stale test-fixture repair, fastener pattern distinctions and pending exact-head CI.

- [2026-12-13 — Cover-concealed motor-front fixing locations](2026-12-13-phase-plug-profile-and-dome-orientation.md) — user identifies the three central drawing features as motor-front fixing screw locations hidden by the aluminium cover; distinguishes them from the separate outer driver-to-horn pattern and four flange fasteners.

- [2026-12-13 — Terminal PCB plane and opening-centre correction](2026-12-13-terminal-pcb-plane-and-opening-centre.md): preserves the user-confirmed case opening and rear-datum centre while replacing the standing placeholder with a centred motor-front-plane PCB; records the provisional by-eye board depth and FreeCAD validation boundary.

- [2026-12-13 — Phase-plug profile and dome orientation correction](2026-12-13-phase-plug-profile-and-dome-orientation.md): uses the two newly identified Ldsound photographs to orient the dome toward the horn and corrects the phase-plug bullet termination to the carrier-ring plane, retaining explicit provisional axial/radial support engagement and recording the FreeCAD validation boundary.

- [2026-12-13 — Connected phase-plug subassembly correction](2026-12-13-phase-plug-connected-subassembly.md): uses the user's isolated phase-plug photograph as topology evidence, corrects bullet/support/carrier contact and axial alignment with provisional editable overlaps, and records source-level tests plus the remaining FreeCAD validation boundary.

- [2026-12-13 — Exploded-view implementation audit](2026-12-13-exploded-view-implementation-audit.md): confirms that complete-driver and motor/phase-plug view definitions are currently empty planned data-model scaffolds; no FreeCAD presentation adapter is wired into the assembly. Records exact-head CI, the local/live branch-head discrepancy, and the bounded adapter-validation next step.


- [2026-12-13 — Local modular assembly execution and clean-session handoff](2026-12-13-local-assembly-execution-and-clean-handoff.md): records the user's successful local execution of the modular assembly macro, confirmed local branch/head and macro inventory, separates user-reported GUI evidence from CI evidence, and bounds the next task to exploded-view presentation validation.

- [2026-12-12 — Top-level FT17H driver assembly composition](2026-12-12-top-level-driver-assembly.md): adds a single composition entry point for the existing component builders, reuses one front-case instance for the paired terminal PCB, and records the remaining physical/electrical interfaces and pending headless validation.\n\n- [2026-12-12 — Provisional parameter policy](2026-12-12-provisional-parameter-policy.md): establishes that provisional values are legitimate construction enablers, not claims of precision; records status, provenance, editability, dependency propagation and revision requirements.

- [2026-12-12 — C/D angular evidence registration: bare-drive front view](2026-12-12-cd-angular-evidence-registration.md): records the Library front-view image, manual image-space candidate points, provisional angles, centre/parallax concern, and why the CAD angle placeholders remain unchanged.

- [2026-12-12 — Motor through-bore and voice-coil interface validation](2026-12-12-motor-interface-validation.md): records the corrected FreeCAD headless test, explicit two-face through-bore probe, 16 pure-Python passes, inspected JSON/FCStd metrics, derived axial datum and remaining C/D angular evidence boundary.

- [2026-12-12 — Clean-session handoff and agent continuation policy](2026-12-12-clean-session-handoff.md): records the live PR #64 entry point, latest motor-gap boundary decision, source changes requiring verification, bounded next steps, and the repository-local agent handoff skill. Re-check the live branch/head and CI before relying on recorded state.


- [2026-12-12 — Terminal PCB and front-case cutout pairing](2026-12-12-terminal-pcb-case-slot-pairing.md): extracts a separate carrier-plate builder whose outline is derived from the user-confirmed case opening; records the preliminary fit allowance/thickness, image evidence boundary and unverified FreeCAD validation.

- [2026-12-12 — Hidden motor-fixing reference component](2026-12-12-hidden-fastener-reference-component.md): adds three zero-dimensional datum references inherited from the motor-owned fixing pattern; keeps fastener identity, screw solids, host holes and seats unresolved under the repository fastener policy.

- [2026-12-11 — Modular assembly and exploded-view foundation](2026-12-11-modular-assembly-and-exploded-view.md): introduces stable component identities, interface records, placement/explosion separation and the staged extraction plan; native FreeCAD exploded-view API inspection remains pending.

- [2026-12-11 — Component assembly reconstruction](2026-12-11-component-assembly-reconstruction.md): moves from reference scaffolding to separate FreeCAD component objects using the two orthogonal drawing views and existing photographs; corrects the cover's 0.8 mm upper-bevel height and records the assembly macro's validation boundary.

- [2026-12-11 — Front-case axial profile scaffold](2026-12-11-front-case-profile-scaffold.md): adds a reference-only XZ construction sketch for the horn-incorporating front case, retaining drawing-stated radial references and provisional raster-derived horn-top/rim stations without creating unsupported solid or internal geometry.

- [2026-12-11 — Screw-pattern registration and voice-coil diameter test](2026-12-11-screw-pattern-registration-and-coil-diameter-test.md): records first-order registration of the three rear-drive screws to the exposed front-case fixing pattern; a correction distinguishes the photographed ~24.7 mm screw-pattern radius from the separate ~7.1 mm central drawing feature and revises the annular outer boundary to ~15.6–16.2 mm; coil-edge correspondence remains unresolved.
- [2026-12-11 — Shared nominal datum and magnetic-gap interpretation](2026-12-11-shared-datum-and-magnetic-gap-registration.md): promotes the drawing-indicated common centreline to the nominal CAD datum and separates nominal concentricity from measured image residuals.

- [2026-12-10 — Image evidence and placeholder-led component reconstruction](2026-12-10-image-evidence-and-placeholder-modelling.md): reconciles the drawing, assembled and isolated phase-plug photographs; records the provisional cover/flange interpretation, annular passage and tractrix caveats; establishes estimated-feature placeholders as a measurement-planning mechanism.

- [2026-12-10 — Constrained flange implementation](2026-12-10-constrained-flange-implementation.md): records direct inspection of the original Library drawing, the flange datum and evidence split, the first constrained native FreeCAD macro, and the remaining execution/validation work.
- [2026-12-10 — FreeCAD approach reassessment](2026-12-10-freecad-approach-reassessment.md): clarifies the purpose and provenance of the revolved-profile experiment, records the external skill affordances inspected, and establishes the agreed evidence-led component modelling direction.
- [2026-12-09 — Drawing-to-CAD geometry specification](2026-12-09-drawing-to-cad-geometry.md): drawing datum interpretation, first axial silhouette, distinct outer/inner fixing patterns and initial macro authoring.

The current working position remains in INVESTIGATION-STATE.md, read together with the later modelling-strategy decision and continuation trace. Create further dated traces only at genuine session/task handoffs; link to models, scripts, calculations and validation records rather than duplicating them.
