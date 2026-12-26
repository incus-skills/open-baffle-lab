## 2026-12-18 — FT17H horn-passage / mounting-flange join and overhang correction

- The prior 2026-12-18 conical-transition entry below records the intermediate state and is superseded for the current horn/flange junction. The task remains the parameterized integration of the tractrix horn passage with the mounting-flange sub-assembly and removal of the `overhang.jpg` profile defect.
- The flange external slope is now coupled to the placed horn passage's actual outer mouth-land endpoint. At current defaults, that shared endpoint is radius 21.6 mm at global Z=-7.200143 mm; the slope runs directly to radius 32.5 mm at the Z=0 flange datum. The former 0.243 mm axial step at the horn outer edge is eliminated in the parameter contract. The 7.5 mm raster estimate remains separately recorded; visible slope height is calculated (7.200143 mm). A 0.3 mm construction-only overlap root is provisional CAD Boolean allowance, not a physical dimension/tolerance.
- The assembly now exposes `front_horn_flange` as a derived physical-member identity and fuses the editable `MountingFlange` and `TractrixHorn` source BReps into one `FrontHornFlangeIntegral` Part::Feature. The union is required to have positive common volume and one valid solid. The source Bodies remain hidden construction inputs when GUI visibility is available; the derived object is regenerated from builder sources. The aluminium cover remains a separate removable component.
- The three motor screw-seat datums now consume the same derived rim radius/station as the visible slope. Pure-Python tests cover no-lip profile ordering, parameter propagation, stale independent rim override rejection, and screw-seat slope coupling. Headless smoke covers the actual BRep union, flange counterbores, screw/host and screw/cover clearances, assembly save/reopen, exploded-view switching and exploded restore/save/reopen.
- Exact source/test head `725b88e1c96a94ea03355f4e16c7eff8216c2df4` passed Debian Testing / FreeCAD `1.1.3+dfsg-3` run [#50390935895](https://github.com/incus-skills/open-baffle-lab/actions/runs/50390935895). Artifact [#17268795423](https://github.com/incus-skills/open-baffle-lab/actions/runs/50390935895/artifacts/17268795423), SHA-256 `1065064fd13afdb846ed5b2acb622896fde854483124991bf3870efa2988480e`, inspected. The report records 16.849932198 mm³ horn/flange common volume, a 22,601.768069202 mm³ one-solid joined BRep, 27 assembly/persisted members, 24 solid-bearing objects, 20 exploded moves, and passed save/reopen plus exploded detail switching and restore/save/reopen. OCCT inclusion/exclusion residual is 0.001117036 mm³ and retained as a diagnostic, not treated as exact equality.
- Headless FreeCAD has no GUI `ViewObject`; source/derived visibility state is not claimed from this run. No local FreeCAD GUI/Neko observation or physical measurement is claimed. `overhang.jpg` remains a rejected reconstruction, not dimensional evidence. PR #64 remains open/draft/unmerged; no merge or rebase. See `docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-18-overhang-rejection-and-integral-horn-rim.md`.

## 2026-12-18 — FT17H integral conical front transition

- Re-inspected `fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg` as the exposed conical section, corroborated by `fostex_ft17h-ldsound.ru-4.jpg`: the dark conical annulus remains with the main front assembly when the bright annular aluminium cover is removed.
- Registered the feature against the lateral elevation in `fostex_FT17H.png`: Ø65 mm base is drawing-defined; central Ø41.5 mm land is the current provisional mating interface. A 47 px rise at 6.2266 px/mm gives 7.55 mm; the builder uses 7.5 mm as an image-derived estimate, not a drawing callout.
- Added a solid annular-frustum `PartDesign::Revolution` inside the existing `MountingFlange` Body. It overlaps the flange plate through its thickness and is guarded by a one-valid-solid postcondition before the hole features are built. The original flange/shoulder profile is unchanged. The horn tractrix/mouth and the separate aluminium cover are unchanged.
- Added pure-Python tests for both the preserved flange section and new frustum profile, parameter override and invalid height. Exact code/test head `7df579dde54d884db937763055072decb09111b1` passed Debian Testing / FreeCAD 1.1.3+dfsg-3 run [#949](https://github.com/incus-skills/open-baffle-lab/actions/runs/50273576847). All test and CAD smoke steps passed; Devuan-only install was skipped. Artifact #17216895071 (SHA-256 `2df96cea4bed535b2c5c4b1b090928fd54fc460e1e17eef40bf53dd9c5299a4d`) inspected; it contains the new transition sketch/feature, and the assembly report confirms validation, save/reopen and exploded restore/save/reopen.
- The run does not independently report cone volume or flange/horn common volume. The cone-to-flange one-solid union is enforced by the builder; the horn/cone overlap remains a calculated interface, not physical fit evidence. No local GUI/Neko inspection or physical measurement.
- Subsequent commits only updated the continuation record, index, progress trace and component inventory; no CAD source or tests changed after the passing code/test head. PR #64 remains open/draft/unmerged. See `2026-12-18-integral-conical-front-transition.md`.


## 2026-12-17 — FT17H exact-head assembly CI and artifact closure

- Exact PR head `4b4257b800d7943c5b0023ea2c80f9d97a557010` passed Debian Testing / FreeCAD `1.1.3+dfsg-3` run [#49980722868](https://github.com/incus-skills/open-baffle-lab/actions/runs/49980722868). All test/report steps passed; the Devuan-only package-install step was skipped by design.
- Downloaded and inspected artifact [#17081509764](https://github.com/incus-skills/open-baffle-lab/actions/runs/49980722868/artifacts/17081509764), SHA-256 `c97857dd06446c0bcd6999ab92f008584660b25388aecac57bce985ae2ac28f5`. It contains six FCStd documents, five JSON reports, the pinned Debian image manifest and OCCT library inventory.
- Exact-run reports confirm 26 assembly objects and persisted members, 23 solid-bearing objects, 20 complete-driver exploded moves, three independently exploded concealed fasteners, detail switching and save/reopen restoration. The drawing-governed 49.5 mm horn-mouth-to-rear-case distance has zero residual; calculated projection beyond the cover rear reference is 0.1 mm.
- The cover remains a valid one-solid BRep with save/reopen, but its 0.5 mm return is provisional and its underside/seat/bond remain physically unresolved. Other unresolved interfaces remain listed in the assembly report. Headless validation is not local GUI inspection or physical conformance.
- All commits after the passing exact-head run are documentation-only continuation, index, investigation-state and progress updates; no CAD source, tests or workflow changed. PR #64 remains open/draft, with no merge or rebase.
- Local interactive FreeCAD inspection remains unavailable through the current tool connection. Debian is the routine CI default; Devuan remains optional/manual, not a required gate.

## 2026-12-17 — CI runtime default reaffirmed

- Debian Testing is the default CI runtime, using the maintained `ghcr.io/incus-skills/open-baffle-lab/freecad-ci` image with pinned FreeCAD `1.1.3+dfsg-3`. The workflow's `workflow_dispatch` default is `debian` and the push/PR path uses that Debian image unless the optional runtime input explicitly selects Devuan.
- Devuan Freia remains an optional compatibility path, not a required validation gate. Its conditional install step is skipped in normal Debian runs by design. No outstanding Devuan dispatch is implied by a successful default Debian CI run.
- The exact-head Debian Testing push run #49977425809 passed all 15 steps on source head `4e269ba5aa9cda0b6ed27223a190e4face0f21dd`. The subsequent continuation/index commits do not alter CAD source; no new source validation is needed solely to test the same code under a different image.
- Local interactive FreeCAD GUI/Neko inspection remains a separate outstanding observation. PR #64 remains open/draft; no merge or rebase.

## 2026-12-16 — FT17H axial datum CI follow-up

- Exact-head PR run #49896210416 on `e95479589742090afec26ad32da932cd3df2bee4` failed before checkout/FreeCAD setup because the runner's Docker pull of the pinned Devuan Freia image returned `authentication required`. All CAD steps were skipped; this is an infrastructure failure, not a model/test failure. A failed-job rerun was requested.
- Static review caught a report serialization mismatch introduced by metric renaming: the internal dictionary used the new superseded/historical field names, while the JSON export still referenced old names. Corrected the export and set the dimension endpoint identity to `horn_mouth`, per the operator's explicit decision. Active distance residual and historical 0.9 mm difference are now separately named.
- Correction commit: `2175a009fdb3f370513a3a8d55c4aacc921e175c`. Current PR head is this commit. Exact-head CI has not yet appeared; no pass is claimed. See the updated 2026-12-16 drawing-governed axial datum continuation.

## 2026-12-16 — Drawing-governed FT17H horn axial datum

- Operator confirmed that the drawing-defined 49.5 mm horn-mouth-to-rear-case distance governs. With the established cover and rear-case datums, this implies a 0.1 mm horn-mouth projection beyond the cover rear reference face.
- Changed `front_case.horn_protrusion_from_cover` from 1.0 mm / `user_confirmed` to 0.1 mm / `calculated`; the former 1.0 mm value and 0.9 mm difference remain explicitly superseded historical evidence, not active constraints.
- Updated the assembly placement rationale and headless smoke expectations/report keys to test the drawing-governed station and distinguish the active residual from the historical discrepancy. No horn profile, cover geometry, rear-case datum, component ownership or exploded presentation geometry changed.
- Commits: `891aa2e53cc840324246f5d5bf2951dd917d0f9c` (parameter/provenance), `45093d1727d8fbded091ff99a15b8f565162450b` (assembly rationale), `da8a5651c4e7dc55633c719c10d89ef373f389eb` (smoke/report contract), plus this continuation record and index.
- Exact-head FreeCAD 1.1.3 CI and artifact inspection are pending; no pass is claimed. No Neko MCP / FreeCAD RPC or local GUI inspection is available in this session. See `docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-16-drawing-governed-horn-axial-datum.md`.

## 2026-12-15 — FT17H exploded presentation and cover-meridian validation

- Exact-head Devuan Freia / FreeCAD 1.1.3+dfsg-3 run [#49584369400](https://github.com/incus-skills/open-baffle-lab/actions/runs/49584369400) passed on `e3af1e81e94a7f2888d7f7866ffd3ec28f9ff7d7`. The existing complete-driver and motor/phase-plug detail exploded presentations passed placement, object-inventory, BRep-volume, switching, assembled restoration, save/reopen and exploded-reopen restoration checks. Artifact #16901692639 records 26 assembly members, 26 persisted members, 23 solid-bearing objects and 19 moved objects.
- The first run exposed a report-serialization mismatch, not an exploded-view failure. Commit `e3af1e81e94a7f2888d7f7866ffd3ec28f9ff7d7` added the three already-calculated drawing-implied axial metrics to the report; no geometry or assertions changed.
- A subsequent source audit found that the 2-D cover/horn meridian diagnostic still reconstructed an obsolete one-bevel profile. Commit `fa524d496bc06f1744b119a91a1323941ad1f974` changed it to consume the authoritative aluminium-cover builder's actual ten-point section profile and apply the assembly placement once.
- Exact-head run [#49585768959](https://github.com/incus-skills/open-baffle-lab/actions/runs/49585768959) passed on `fa524d496bc06f1744b119a91a1323941ad1f974`. Artifact #16901359128 reports a 2-D meridian minimum of 0.5077651123118974 mm and independent 3-D cover/horn BRep minimum of 0.5077651123118953 mm. Production cover and full-cap candidate coincide; the cover remains one valid solid. The old 1.3373 mm diagnostic result is withdrawn.
- Direct inspection of `fostex_FT17H.png` and calibrated raster registration provisionally favours the 49.5 mm dimension endpoint being the horn-mouth land: the upper central line is approximately 42.19 mm wide versus a 41.6 mm horn-mouth OD, while the lower annular line is approximately 1.36 mm radially wide versus the cover's 1.3 mm provisional land. This is image-derived correspondence, not an explicit drawing label.
- Under that mapping, drawing-implied horn mouth Z=-8.0 mm conflicts with the current assembled Z=-8.9 mm by 0.9 mm. The user-confirmed 1.0 mm projection and the drawing-defined 49.5 mm dimension remain separate constraints. No axial geometry or parameter has been changed.
- No Neko MCP / FreeCAD RPC connection was available; no local GUI exploded-view observation is claimed. PR #64 remains open and draft, stacked on PR #62. See `docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-15-exploded-presentation-exact-head-validation.md`.
- **Next action requiring operator input:** decide whether the 49.5 mm horn-mouth-to-rear-case dimension governs (approximately 0.1 mm projection) or the user-confirmed 1.0 mm horn projection governs with the 0.9 mm drawing discrepancy retained. Do not change axial geometry before that decision.

# Project progress trace

## 2026-12-14 — PCB terminal-feature rotation-centre follow-up

- CI run #570 failed during PCB construction with `NameError: carrier_centre is not defined`. The outline refactor had removed a datum still used by the separately constructed terminal tabs, rivets and retaining-screw reference.
- Restored the shared rotation-centre datum for those features without reintroducing post-construction rotation of the PCB outline. No dimensions or orientation changed. Exact-head validation is pending; relief and assembly checks are not yet passed.

## 2026-12-14 — PCB terminal-edge relief transformation correction

- CI run #565 confirmed the motor, cover and horn/phase-plug stages pass; the top-level assembly failed because the PCB terminal-edge relief was absent at the −Y probe region (full probe intersection, 4.368 mm³).
- Reworked PCB profile construction so the user-confirmed carrier rotation is applied to outline and fillet-reference coordinates before BRep creation. This removes reliance on post-construction TopoShape rotation for the PCB's defining relief. Notch dimensions and the separate terminal/rivet geometry are unchanged.
- Exact-head CI validation is pending; no pass is claimed. Continue to defer exploded-view testing until all assembly tests pass. See `2026-12-14-aluminium-cover-topology-test-correction.md`.

## 2026-12-14 — Aluminium-cover topology test correction

- Corrected FreeCAD CI rerun #565: pure-Python interfaces, motor geometry, aluminium-cover smoke and horn/phase-plug smoke all passed. Top-level assembly smoke now fails at the PCB terminal-edge relief probe (probe volume 4.368 mm³ intersects the carrier at bounds X ±14.6, Y −30 to −22, Z 19–20). Investigate generated PCB outline/rotation and test probe placement before changing geometry; keep exploded-view validation deferred.

- User clarified that the 0.5 mm aluminium cover remains a distinct assembly component specifically so exploded view can displace it and expose the three motor-mounting screws; the assembled position remains registered against the joined horn/flange/bevel structure. Preserve separate cover and screw component identities; do not fuse them into the structure. See `2026-12-14-aluminium-cover-topology-test-correction.md`.

- Replaced the obsolete interpretation of the aluminium cover as the horn/flange structural body with the explicit distinction: joined horn-profile/flange/bevel structure, plus a separate provisional 0.5 mm aluminium cover bonded to it.
- Inspected exact-head FreeCAD CI run #564. The cover smoke produced a valid BRep and passed save/reopen; the generated report recorded two solids. CI failed only because the workflow's independent JSON postcondition still required exactly one solid.
- Updated the cover smoke contract to keep BRep validity, positive volume, 0.5 mm profile offset and save/reopen checks while treating the observed solid count as diagnostic. Updated the workflow gate to require a positive solid count and valid BRep rather than exactly one solid.
- Added continuation trace `2026-12-14-aluminium-cover-topology-test-correction.md` and indexed it.
- Commits: `dc360e0` (smoke contract), `7238c0a` (workflow gate), `410f465` (trace), `ac5c8d1` (trace index).
- Validation boundary: the corrected workflow run was cancelled by a subsequent trace-index commit before completion. No pass is claimed. The joined structural horn/flange/bevel geometry and explicit cover bond-interface validation remain outstanding; exploded-view testing remains deferred until CI passes.

This file is a chronological navigation and continuity record. It is not a substitute for technical documents, issue history or Git history. Append new entries; do not rewrite earlier entries to make the history appear more conclusive.

## 2026-12-01 — Repository initialisation

### Work undertaken

- Established the `incus-skills/open-baffle-lab` repository.
- Added the initial project overview and continuity conventions.
- Recorded the three-way driver concept and staged amplification direction.
- Preserved the origin and scope of the ribbon-tweeter contingency investigation.

### Findings and boundaries

- The local working directory reported by the user, `/var/tmp/open-baffle-lab`, was not mounted or accessible in this session. Its contents have therefore not been migrated or independently inventoried.
- The supplied baffle-geometry note contains a mixture of physical principles, simplified estimates, attributed claims and design recommendations. These need to be separated and tested before they become design constraints.
- The actual physical baffle arrangement and driver layout remain unspecified.

### State changes

- Repository continuity files and initial design-context documents created.
- No acoustic, electrical or mechanical design parameters accepted or changed.
- No simulation or measurement result claimed.

### Outstanding work

- Inventory and migrate the user's existing notes and reference material.
- Review the dipole response and finite-baffle claims in the inherited baffle note.
- Establish whether the drivers share one baffle or occupy separate baffles.
- Define candidate geometry and measurement/simulation conditions.
- Characterise the Beta-12LTA/FT17H transition before deciding whether an alternative tweeter is needed.

### Resume from

- [#1 — Investigate baffle geometry and dipole response](https://github.com/incus-skills/open-baffle-lab/issues/1)
- [#2 — Inventory and migrate the existing research corpus](https://github.com/incus-skills/open-baffle-lab/issues/2)
- [#3 — Characterise Beta-12LTA to FT17H integration](https://github.com/incus-skills/open-baffle-lab/issues/3)

### Relevant documents

- `AGENTS.md`
- `PROJECT-STATE.md`
- `docs/design/three-way-open-baffle.md`
- `docs/design/baffle-geometry.md`


## 2026-12-01 — MFHIS investigation framework and OE documentation orientation

### Framework questions kept distinct

The investigation now explicitly separates two questions:

1. What is the MFHIS investigation framework that allows `open-baffle-lab` to be investigated as a recursive design ecology?
2. What is the role of documentation within the observational ecology (OE) that supports that investigation?

They are connected but must not be collapsed. Neither question currently authorises a repository structure, schemas, templates or fixed document taxonomy. Earlier proposed layers and record types remain provisional interpretations, not established architecture.

### Object of investigation

The object is the evolving ecology of possible open-baffle loudspeaker configurations, the conditions under which they become viable, and the relationships through which they are constituted—not a particular loudspeaker.

Distinguish:
- **Investigation ecology:** evolving field of components, contextual affordances, roles, interfaces, contracts, environment, design parameters, evidence, constraints, uncertainty and possibilities.
- **Design projection:** bounded, provisional reconstruction of that field at a particular time, from a particular observer position and evidential basis.
- **Physical implementation:** material configuration selected from a projection for construction, evaluation or use.

An implementation does not define the ecology. Its measured and practical behaviour supplies further observations and can perturb subsequent investigation.

### Ecological state space and traversal

The domains above are observational distinctions, not fixed subsystems or mandatory document categories. Component affordances acquire design significance contextually through role, interfaces, other components, environment and configuration requirements; suitability is relational rather than an isolated component property.

The initial MFHIS reconstruction gait is:

1. Observer Position
2. Observation
3. Distinction
4. Relation
5. Gradient
6. Topology
7. Pressure
8. Reconstruction
9. Reorientation

This is an investigative discipline, not a project-management sequence or monotonic lifecycle. Traversal may revisit and challenge earlier distinctions and relationships.

Perturbations—such as component discontinuation, alternative drivers, changed room/placement, new measurements, revised acoustic targets or manufacturing constraints—are instruments for exposing dependencies and possibilities. Reconstruction should trace which relationships remain stable, which contracts require reconsideration, and what new configurations become viable.

### Documentation within the OE

Documentation's primary purpose is **reconstructive sufficiency**: preserve enough provenance, distinctions, relationships and traversal lineage to support future re-entry, inspection and challenge.

It should preserve conditions of observation, epistemic status, provenance, materially consequential assumptions, relationships, alternatives, unresolved questions and decision rationale. It should not impose acceptance of prior conclusions.

Provisionally distinguish:
- **Descriptive** records: what was observed or exists.
- **Analytical** records: how observations and relationships were interpreted.
- **Normative** records: conditions explicitly adopted as requirements or contracts.

These functions must not silently collapse. A descriptive record does not become a requirement merely by being documented; an analytical conclusion is not automatically validated; a proposed contract is not an established constraint. Normative authority comes from explicit decision and supporting basis, not document existence.

The OE is not the repository. A Git repository is one possible means of preserving and exposing artifacts and references, and is only a partial representation of the wider ecology.

### Initial investigation principles

- Observation precedes interpretation; distinction precedes classification.
- Relationships are primary investigative objects; affordances are contextual.
- Perturbation exposes dependencies and possibilities.
- Projections remain provisional.
- Lineage and uncertainty remain visible and reconstructable.
- Documentation supports re-entry rather than enforcing prior conclusions.
- Implementation returns observations to the ecology.
- Do not accept. Do not reject. Reconstruct.

### Application to current research

The Alpha-15A/Beta-12LTA/FT17H set is an initial experimental component set for establishing the investigation and modelling process, not the identity of the project or a predetermined production configuration.

Ribbon diaphragm work originated as contingency research prompted by the anticipated Beta-12LTA/FT17H integration challenge. Its subsequent expansion toward a parameterised transducer motor for microphones, headphones and tweeters is exploratory scope expansion, not an adopted open-baffle requirement. Preserve this lineage without treating the extension as settled project scope.

### State changes and boundaries

- Updated `PROJECT-STATE.md` to record this framework-level orientation and current resume point.
- No repository structure, schema, template, component model or fixed record taxonomy was selected.
- No engineering geometry, crossover, component choice or physical implementation decision was changed.
- No simulation or measurement result is claimed.

### Resume from

Continue investigating the two questions separately: the MFHIS framework for recursive ecological investigation, and the role of documentation within the OE. Establish observational discipline and reconstructive requirements before deriving repository representation.

## 2026-12-01 — Resource index and diagram-policy adoption

### Work undertaken

- Reworked the existing `docs/resources.md` into a structured external-resource index, preserving its listed destinations while correcting Markdown, grouping references by purpose and adding provenance and executable-download cautions.
- Added the resource index to the README navigation.
- Adopted Diagram Policy revision 2.2 for diagrams authored or maintained in this repository, with the exact upstream policy and companion skill revisions pinned in `AGENTS.md`.
- Clarified that the policy governs diagram authoring and validation; it does not make diagrams authoritative over evidence or design decisions.

### Findings and boundaries

- Resource destinations were retained from the existing notes; their current availability, integrity, version and technical suitability were not independently verified during this change.
- The zero-byte file `docs/research/alternative-tweeter/gyroid-ribbon-press.md` remains untouched. Its intended content cannot be recovered from the repository state inspected here, so no replacement text was invented.
- No third-party downloads were added to the repository.
- No engineering conclusions, design parameters or system decisions were changed.

### Resume from

- Review the resource links and establish source/version records for any references used in active investigations.
- Recover or recreate the intended content for `gyroid-ribbon-press.md` from the original source material.
- Apply the adopted diagram policy when the first substantive project diagrams are authored.

## 2026-12-01 — Initial continuous-baffle modelling baseline

### New project definition

- The initial complete-system model uses one continuous baffle carrying the Alpha-15A, Beta-12LTA and FT17H.
- The first bass comparison is a flat open-baffle Alpha-15A against a slot-loaded bass variant integrated with the continuous-baffle arrangement.
- The slot-loading topology and geometry remain undefined; no SLOB/ripole/U-frame/H-frame assumptions or dimensions are imported by default.
- Separate baffles and an Alpha-15A H-frame are deferred alternative implementations.

### Work undertaken

- Updated the project-state and three-way system documents to reflect the selected modelling baseline.
- Added a model-baseline document defining comparison cases, modelling sequence, required outputs and unresolved parameters.
- Reframed issue #1 around the continuous-baffle reference and controlled bass-loading comparison.

### Boundaries

- No dimensions, driver coordinates, slot geometry, crossover targets or component values have been selected.
- The historical H-frame/SLOB and T-Bass notes remain research material; their quantitative claims require source and model review before use.
- No simulation or measurement has yet been performed.

### Resume from

Define candidate continuous-baffle dimensions and driver coordinates, then specify the slot-loading topology sufficiently to create a second geometry. Verify solver capability before interpreting results.

### Source-data discrepancy found

- The historical slot-loading note bases its Alpha-15A slot-area rule on Sd ≈ 600 cm² and Xmax ≈ 5 mm.
- The repository's Alpha-15A parameter note lists Sd = 856 cm² and one-way Xmax = 3.8 mm.
- The historical 150–225 cm² slot-area range therefore does not represent one-quarter to one-third of the listed Sd. It is flagged in the model-baseline document and must not be reused without source reconciliation.

### Modelling tool review

- Reviewed the published ElectroacouPy handbook. Its LEM/BEM split, exterior-radiation focus, diffraction evaluation, multi-radiator surface grouping and polar/pressure-field outputs make it a plausible candidate for the flat-baffle model.
- The handbook does not establish correct two-sided open-baffle diaphragm radiation or coupled slot/cavity behaviour for this project. Structural analysis and acoustic interfaces between domains are documented limitations.
- Added a validation-gate assessment. No software was installed and no simulation was run.

### Published geometry reference located

- Martin J. King's revised Part 1 paper documents a 20 in × 38 in baffle with the Alpha-15A centre 10 in above the bottom edge and a Fostex FE103E at 32 in, offset 2 in from centre.
- Recorded this as a reproducible reference geometry only. It is a two-way FE103E/Alpha-15A design and is not adopted as the three-way layout; the Beta-12LTA and FT17H require a new driver-position study.

## 2026-12-01 — Cross-terrain methodology and acoustic interface synthesis

### Work undertaken

- Recorded the comparison between the loudspeaker investigation and an orthogonal MFHIS-aligned LLM pipeline terrain in `docs/interface-contracts-and-subsidiarity.md`.
- Captured the commonality as a shared observational methodology and provisional compartmentalisation strategy, not as evidence that the terrains share an underlying architecture.
- Recorded the relational and bidirectional character of acoustic interfaces, the distinction between a high-level contract and its changing interface state and parameterisation, and the provisional principle of subsidiarity of compensation.
- Added the current implications for investigating TLR and RSR without treating them as settled definitions.

### Findings and boundaries

- The general interface statement is: **the two sources must combine to provide continuous, coherent acoustic reproduction across their shared operating region.** It is independent of a particular passive or active crossover implementation.
- The interface depends on both participating sources and their arrangement. A contract may remain invariant at one abstraction level while the parameterisation changes as either side changes.
- Subsidiarity of compensation proposes addressing requirements at the earliest appropriate physical or architectural level, leaving subsequent levels to handle residual conditions. It is an allocation principle, not an absolute rule that physical intervention is always preferable to electrical compensation.
- The full-range objective (approximately 20 Hz–20 kHz, including relevant harmonic/overtone content and a supertweeter) does not prescribe a fixed driver count. A wide useful midrange bandwidth is a hypothesis to investigate, not an adopted selection rule.
- The cross-terrain compartmentalisation remains provisional and challengeable. No MFHIS definition, repository taxonomy or mandatory workflow was established.
- No driver, crossover, baffle, geometry, electrical parameter or physical implementation was selected or changed. No measurement or simulation result is claimed.

### State changes

- Updated `PROJECT-STATE.md` to preserve the cross-terrain methodological finding and current loudspeaker re-entry point.
- Added the synthesis note and linked it from the project state and README.
- Updated this chronological trace and the changelog.

### Resume from

Clarify the system-level acoustic objective and the behaviour required at driver interfaces before fixing the driver count or selecting a replacement for the unavailable Beta-12LTA. Examine the original three-way arrangement as a historical and modelling reference, then investigate which node capabilities, interface parameterisations and compensation responsibilities change under alternative configurations.

For engineering model work, retain the separate re-entry through [the initial continuous-baffle model baseline](docs/design/initial-model-baseline.md) and [issue #1](https://github.com/incus-skills/open-baffle-lab/issues/1).


## 2026-12-02 — Clarification: segmentation strategy and successive model environment

### Correction to the previous continuation framing

The Beta-12LTA's unavailability was not the point or destination of the example. It was a perturbation selected to prompt the application of the segmentation strategy and expose relationships that had not yet been made sufficiently explicit. The previous re-entry wording, which foregrounded selecting a replacement for the Beta-12LTA, over-narrowed the investigation and is superseded by this clarification.

### Investigative purpose

- Apply the common observational discipline to the loudspeaker terrain in order to make its segmentation analytically useful and its design interfaces active and inspectable.
- Treat drivers and other constituent elements as nodes with contextual capabilities and constraints; treat the design as substantially residing in the relationships and contracts at their interfaces and in the behaviour of the assembled system.
- Establish a structured environment in which successive model projections can be preserved, compared and reconstructed, including the transformations between them.
- Use perturbations to expose dependencies and test the segmentation, not to turn each perturbation into a separate replacement task.

### Perturbations in scope

The Beta-12LTA availability change is one example among several. Others include moving to more capable drivers, H-frame loading, splitting drivers across separate baffles, changing driver count, changing relative geometry, or changing passive/active crossover and amplification mechanisms. These can be examined as related projections of the same evolving investigation; their lineage or divergence should be reconstructed rather than assumed.

### Clarification of practical intent

The user has the original Alpha-15A, Beta-12LTA and FT17H drivers. Building a pair is worthwhile, but it is not the organising goal. The larger goal is to create a structured environment in which successive models become visible and the design relationships and interface contracts can be investigated across them.

### State changes

- Revised the interface/subsidiarity synthesis to describe segmentation as an analytical instrument and successive models as related but independently reconstructable projections.
- Reframed TLR around traceable lineage across model transformations, and RSR around the sufficiency of evidence to reconstruct individual models and the transitions/comparisons between them.
- Corrected the project-state resume point and appended this clarification to the chronological continuation trace.
- No driver, baffle, crossover, amplifier, geometry or physical construction decision was made. No simulation or measurement result is claimed.

### Resume from

Develop the analytical segmentation and the structured model environment. Identify what must remain visible to reconstruct and compare successive projections, without prematurely fixing a repository schema, model sequence or final loudspeaker architecture.


## 2026-12-02 — Investigative sufficiency correction and engineering re-entry

### Methodological correction

The earlier formulation that an investigation should remain open to an exhaustive account of what may be observed was too broad. The investigation itself has an observer position, purpose and scope, and therefore requires a sufficiency constraint. Openness does not impose an obligation to pursue exhaustiveness.

Three useful questions are now distinguished provisionally, without asserting a fixed hierarchy:

- comparison sufficiency: what is required for a particular comparison to be meaningful and what claims it can support;
- reconstructive sufficiency (RSR): what must remain available to reconstruct a relevant projection or transition;
- investigative sufficiency: what is enough for the current traversal to proceed meaningfully.

TLR and RSR remain complementary: lineage and reconstructive availability are different preservation requirements. Neither implies completeness. A bounded comparison may expose a new relationship outside its scope and prompt another traversal without invalidating conclusions that remained within the original boundary.

### Application to engineering work

The investigation should now test this sufficiency discipline in operation rather than expand its methodological specification indefinitely. The engineering direction is to identify the smallest physically meaningful case that can test a solver's representation of open-baffle radiation and finite-baffle effects. A single-driver flat-baffle case may be sufficient for an initial solver validation question; it would not establish complete-system model adequacy or settle the final design.

### State changes and boundaries

- Added [docs/investigation-sufficiency.md](docs/investigation-sufficiency.md) as a provisional working orientation.
- Linked the sufficiency correction from the interface synthesis and project state.
- No sufficiency taxonomy, mandatory checklist or exhaustive preservation requirement was adopted.
- No driver, baffle dimensions, crossover, electrical values or physical architecture were selected.
- No simulation or measurement result is claimed.

### Resume from

Define a bounded solver-validation case using the existing continuous-baffle reference context. Establish what source data, geometry, boundary conditions and solver behaviour are minimally necessary to test the chosen question. Preserve the limits of that test and use its results to decide what must be made explicit next.


## 2026-12-02 — Bounded acoustic solver-validation case

### Work undertaken

- Reviewed the current ElectroacouPy BEM and geometry/meshing documentation against the existing suitability assessment.
- Confirmed documented support for exterior radiation, LEM-derived radiating-element velocities, direction vectors, polar/field evaluation, simplified radiating surfaces and grouped mesh surfaces. The high-level workflow does not document a direct arbitrary surface-velocity setter; resolving whether calibration uses low-level bempp-cl, a synthetic LEM source or measured-acceleration input is now an explicit implementation gate.
- Preserved the key unresolved validation question: whether a single finite-baffle diaphragm can be represented on both faces with the correct normal-velocity sign and phase.
- Added [docs/design/solver-validation-case.md](docs/design/solver-validation-case.md) to define an analytical-radiator check followed by a finite rectangular open-baffle dipole case.
- Linked the bounded case from the model baseline, project state and README.

### Current engineering projection

The published 20 × 38 in MJK geometry and Alpha-15A position 10 in above the bottom edge provide a reproducible reference projection, not an adopted construction geometry. The first open-baffle source is an area-equivalent flat piston surrogate using the repository's recorded Sd value, with prescribed velocity to isolate acoustic radiation from electromechanical modelling.

Baffle thickness remains a parameter requiring an explicit trial value or physical basis. No material or construction thickness has been selected. The actual driver's measured T/S data are not required for the prescribed-velocity solver test; they will be needed for a later voltage-driven driver model.

A geometry sanity calculation gives a 508 × 965.2 mm baffle and driver centre at (254, 254) mm. Using the repository's nominal 385 mm driver outside diameter and 352 mm cut-out gives approximately 61.5 mm basket clearance and 78 mm cut-out land to the left/right/bottom edges. This does not verify mounting-hole or frame interference; actual driver dimensions still need confirmation.

### Boundaries

- No ElectroacouPy installation or execution was performed.
- No CAD geometry or mesh was generated.
- No simulation or measurement result is claimed.
- No crossover, driver coordinate set for the full three-way system, baffle construction or final architecture was selected.

### Resume from

Implement the analytical-radiator validation case in an isolated environment, then test the finite open-baffle source representation. Resolve the two-sided normal-velocity convention before interpreting the dipole polar response. If the BEM interface cannot represent this faithfully, identify the smallest alternative formulation or tool rather than tuning the loudspeaker around the limitation.


### Source inspection correction — ElectroacouPy direct velocity input

Inspection of the current ElectroacouPy source resolved the API uncertainty left by the handbook-only review:

- The lower-level `electroacPy.acousticSim.bem.bem` constructor accepts explicit one-dimensional complex velocity arrays, one per radiating physical surface group.
- The `direction` option is applied by projecting a supplied global direction vector onto each triangle's mesh normal.
- Therefore, if the front and rear diaphragm surface groups have opposite normals, the same global diaphragm-motion vector should create opposite normal-velocity signs. If no direction vectors are supplied, the implementation uses the same normal coefficient on both surfaces.
- The BEM class exposes `solve()` and `getMicPressure()`, allowing complex field-point pressure to be compared with an analytical radiator.

This makes the proposed controlled acoustic validation directly expressible through ElectroacouPy's lower-level API. It remains unexecuted: mesh orientation, sign convention, numerical phase and convergence still require an actual run. Source revisions inspected: `bem.py` blob `92086c1937805126f9da33514a8e0da28f56ce1f`; `loudspeakerSystem.py` blob `10b2a46cd7c7880194c902f244a2132d15b104f2`.


### Mesh interchange constraint

Inspection of ElectroacouPy's geometry loader found that BEM input meshes must be Gmsh MSH v2 ASCII or MED; MSH files are checked for version 2. The proposed mesh-generation path will export MSH 2.2 and retain the physical surface-group identifiers used by the direct BEM constructor. This is an implementation constraint recorded before mesh generation, not a design choice.

## 2026-12-02 — CPU-first acoustic simulation environment

### Work undertaken

- Added the initial Python 3.12 CPU-first environment definition in `containers/acoustic/`.
- Added a Docker image that keeps project geometry, simulation inputs and results outside the image.
- Added a smoke test for the principal package imports and a Gmsh MSH 2.2 sphere mesh round-trip through meshio.
- Added a GitHub Actions workflow that builds and checks the image for relevant pull requests, uses BuildKit caching, uploads the resolved package manifest, and publishes commit-specific and `latest` Docker Hub tags on pushes to `main`.
- Added `docs/simulation-environment.md` and linked it from the README.

### Boundaries and unresolved points

- The direct package versions are pinned, but the current requirements file is not yet a hash-complete transitive lock. Pip resolves transitive dependencies at build time; the resolved package manifest is retained in the image and workflow artifact. The immutable image digest, rather than a mutable tag, is the runtime reproducibility reference.
- The smoke test checks imports and mesh generation/readback only. It does not execute a BEM solve, instantiate the ElectroacouPy model, or validate the acoustic formulation.
- No pulsating-sphere calibration, open-baffle simulation, measurement or design decision has been made.
- The workflow expects repository secrets `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN`.

### Resume from

Run the environment workflow and resolve any package/API compatibility issues it exposes. Once the image passes, implement the pulsating-sphere calibration as a separate, traceable solver-validation case. After the calibration is accepted, add simulation execution and numerical-result artifact retention without coupling case inputs or results to the container image.


## 2026-12-02 — Registry role clarification

### Work undertaken

- Changed routine publication from Docker Hub to GHCR at `ghcr.io/incus-skills/open-baffle-acoustic`, using the repository workflow's `GITHUB_TOKEN` and `packages: write` permission.
- Retained Docker Hub as an optional distribution mirror, manually triggered from `main` only when a concrete need exists. The manual action is opt-in and continues to use the Docker Hub credentials already configured as repository secrets.
- Documented that GHCR remains canonical if the registries diverge, and that periodic mirroring should be introduced only if an actual cadence or retention requirement emerges.

### Boundaries

- No scheduled Docker Hub publication has been introduced.
- No Docker Hub secrets have been removed; they remain available for an intentional mirror and can be removed later if that route is no longer wanted.
- The revised workflow has not yet been verified by a hosted Actions run. GHCR package publication and permissions therefore remain to be confirmed by CI.
- No solver, calibration or acoustic validation work was added.

### Resume from

Run the revised workflow on this pull request. Confirm that the PR build and smoke test pass, then confirm that a push to `main` can publish to GHCR. Only after successful GHCR publication should the Docker Hub credentials be reconsidered for removal or retained as the optional mirror credentials.


### Container runtime dependency follow-up — 2026-12-02

- Hosted smoke testing exposed a further native dependency: Gmsh's Python package could not load `libtk8.6.so`.
- Added Debian's `libtk8.6` runtime package to the image in commit `f95fe88`.
- This is a dependency repair only. It does not change the CPU-first scope or claim acoustic solver validation.
- Re-run the hosted build and smoke test to establish whether this completes the native runtime dependency set. The repeated GUI-library requirements remain a reason to inspect whether the selected Gmsh distribution is unnecessarily coupling headless meshing to Tcl/Tk and X11.


## 2026-12-02 — Headless Gmsh environment revision

### Work undertaken

- Replaced the standard PyPI Gmsh wheel with the Linux no-X wheel from the Gmsh team's official `python-packages-dev-nox` index.
- Pinned the exact currently available no-X wheel version, `5.0.0.dev20261125+nox`, in the direct dependency list and lock.
- Removed the X11, OpenGL and Tcl/Tk runtime package additions from the Dockerfile; retained only the native OpenMP runtime package in the OS layer.
- Kept the existing Gmsh-to-meshio MSH 2.2 smoke-test path unchanged so the environment change is tested against the same mesh operation.
- Documented the version trade-off: the no-X index does not currently offer a 4.15.2 wheel, so this change adopts a pinned Gmsh 5 development snapshot rather than claiming stable-version equivalence.

### Boundaries and verification status

- The Gmsh project recommends the `python-packages-dev-nox` index for Linux systems without X Windows. Its currently listed wheel is a 5.0.0 development snapshot.
- The Dockerfile and dependency files now request that exact version. No hosted image build or smoke-test result has yet been observed for this revision.
- This changes only the environment distribution and version selection. It does not add solver validation, calibration or acoustic claims.
- If the Gmsh 5 snapshot proves incompatible, the next alternative is to integrate the official stable 4.15.2 no-X SDK as a separately versioned native dependency, not to restore GUI libraries by default.

### Resume from

Run the PR workflow and inspect the image build and unchanged smoke test. Treat successful import and mesh generation as evidence for the headless environment path only; keep acoustic solver validation separate.


### Headless Gmsh pin correction — 2026-12-02

- Inspected the full GitHub Actions build log for run 12. The failure occurred during pip dependency resolution, before the image smoke test.
- The no-X package index did not list the pinned `5.0.0.dev20261125+nox`; pip reported available snapshots `5.0.0.dev20261201+nox` and `5.0.0.dev20261202+nox`.
- Updated both the direct dependency list and lock to `gmsh==5.0.0.dev20261202+nox`, the newest snapshot listed by that build.
- This was a stale exact pin, not an X11/native-library failure. The no-X installation approach remains unvalidated until the next build passes package installation and the unchanged mesh smoke test.

## 2026-12-02 — ElectroacouPy Tk runtime dependency

### Hosted failure diagnosis

- Inspected the complete log for workflow run 15. The image build and Python package installation completed, including installation of `gmsh==5.0.0.dev20261202+nox`.
- The smoke test then failed while importing `electroacPy.acousticSim.bem`. Python first executed ElectroacouPy's top-level `__init__.py`, which imported `loudspeakerSystem.py` and then `electroAcousticDriver.py`; the latter imports `tkinter` unconditionally.
- The missing `libtk8.6.so` therefore belongs to ElectroacouPy's current package initialisation path. It is not evidence that the Gmsh no-X wheel requires Tk.

### Change and boundary

- Restored Debian's `libtk8.6` runtime package in the Docker image, allowing apt to resolve its native shared-library dependencies.
- Kept Gmsh on the official no-X package. No display server, OpenGL stack or FLTK runtime is intentionally installed.
- Updated the environment documentation to distinguish Gmsh's headless packaging from ElectroacouPy's Tk import-time requirement.
- Hosted workflow run 16 passed the image build, primary imports, Gmsh MSH 2.2 mesh generation/readback, environment manifest capture and artifact upload.
- This is an environment smoke-test result only. No BEM solve, solver calibration or acoustic validation is claimed.


## 2026-12-02 — PS-1 mesh refinement completed; OB-1 re-entry

### Work undertaken

- Merged PR #10, extending PS-1 to coarse (12.5 mm), medium (8.333 mm) and fine (6.25 mm) target mesh sizes.
- Inspected successful workflow run [#4](https://github.com/incus-skills/open-baffle-lab/actions/runs/46804921448) and its retained artifact.
- Merged PR #11, adding the very-fine 5 mm mesh.
- Inspected successful workflow run [#6](https://github.com/incus-skills/open-baffle-lab/actions/runs/46805523381) and its retained artifact.
- Recorded the four-resolution results and interpretation in [the solver-validation case](docs/design/solver-validation-case.md), proposed in PR #12.

### Observations

| Target size | Triangles | Maximum complex error, 200–1200 Hz |
|---|---:|---:|
| 12.5 mm | 534 | 0.889–1.139% |
| 8.333 mm | 1,142 | 0.413–0.530% |
| 6.25 mm | 2,106 | 0.223–0.287% |
| 5 mm | 3,154 | 0.149–0.191% |

- Error decreased at every frequency and every refinement step.
- Interval-wise observed error-scaling exponents were approximately 1.82–2.13. This is consistent with a roughly second-order trend over the tested meshes, but does not establish asymptotic convergence.
- At 5 mm, BEM magnitude remains approximately 0.13–0.19% below the analytical value; phase error is small.
- Three-point spherical symmetry spread at 5 mm is approximately 0.0003–0.0018%.
- The result supports progression to the finite-dipole case within a bounded validation sequence. It does not validate front/rear diaphragm sign, finite-edge diffraction, the Alpha-15A electromechanical model or the complete loudspeaker.

### Boundaries

- No numerical pass threshold was preselected or introduced.
- No physical baffle thickness, material, final dimensions or driver construction decision has been made.
- The four-mesh trend is evidence of mesh sensitivity reduction, not a universal solver certification.

### Resume from

Proceed to OB-1 in [the bounded solver-validation case](docs/design/solver-validation-case.md): establish a finite rectangular baffle and two-sided diaphragm mesh with separately identifiable physical surface groups; audit face normals and the global-velocity-to-normal-sign mapping before interpreting any acoustic result. Any trial thickness or geometric clearance is a mesh/API fixture only, not a design selection. Keep the free-field, rigid-baffle, single-source scope and retain complex pressure and mesh-refinement evidence. Do not add Alpha-15A electromechanics, crossover, room/floor, slot loading or the full three-way system at this stage.


## 2026-12-02 — OB-1 geometry fixture implemented

### Work undertaken

- Added `validation/open-baffle-geometry/run.py` to generate a finite rectangular reference-baffle mesh with an area-equivalent diaphragm surrogate.
- Added separate physical groups for the front/rear baffle faces, front/rear diaphragm faces, outer perimeter and cylindrical aperture-wall closure.
- Added a triangle-winding audit for one global +Z diaphragm-motion vector; the expected front/rear normal projections are positive/negative.
- Added a CI workflow in the preceding continuity update; this change supplies the script and README paths that workflow invokes.
- Documented the fixture and its interpretation boundary in the solver-validation case and project state.

### Boundaries and verification status

- The 18 mm plate thickness and 25 mm target mesh size are exposed fixture defaults, not construction or convergence decisions.
- The cylindrical aperture-wall group closes the initial geometry fixture; it is not a validated model of the physical cone edge, surround or diaphragm/baffle junction.
- No BEM solve, pressure field, polar response, finite-edge diffraction result or mesh-convergence result is claimed.
- The geometry generator has not yet been executed in this environment; the hosted geometry workflow is the first execution gate.

### Resume from

Run the OB-1 geometry workflow. Inspect the MSH 2.2 artifact, physical-group triangle counts and front/rear normal projections. If the geometry API or orientation audit fails, correct the fixture before introducing any acoustic solve. If it passes, assess whether the aperture-wall closure is adequate for the intended exterior-boundary representation before assigning BEM boundary velocities.


## 2026-12-02 — OB-1 exterior-boundary topology correction

### Observation

- Inspected the retained MSH 2.2 artifact from successful workflow #12, not only its JSON summary.
- The first fixture exported 4,536 triangles in six physical groups. An independent edge-incidence check found 84 open edges, all on the front/rear diaphragm disks.
- Those disk boundary coordinates coincided with the aperture-wall ring, but their node IDs were duplicated. The generated surface collection was therefore not a conformal closed boundary mesh despite the successful normal-sign audit.
- The aperture wall was also an internal piston/baffle interface in the idealised flush-piston projection, not an exterior surface exposed to the acoustic domain. Treating it as a stationary radiating-boundary panel would add an artificial internal surface to the BEM domain.

### Change

- Removed the aperture-wall fixture from the exported physical groups. The external surface now comprises the front and rear baffle planes, each split into stationary and prescribed-velocity regions, and the finite outer perimeter.
- Welded coincident nodes after Gmsh surface meshing so the circular source/stationary seams are shared topologically.
- Added an edge-incidence audit requiring exactly two incident triangles per edge and opposite directed edge use across each shared edge.
- Kept the source groups and global +Z normal-sign audit; no BEM solve or acoustic result is claimed.

### Interpretation boundary

- This is an idealised flush, area-equivalent piston in a rigid finite plate. It does not model a surround, cone rim, clearance gap, leakage, or the physical transition between the Alpha-15A cone and baffle.
- The 18 mm thickness remains a mesh/API fixture parameter, not a design decision.
- The new CI run must establish whether Gmsh's duplicate-node removal and physical-group export produce the intended closed, oriented mesh. Only after that gate should the mesh be imported by ElectroacouPy and used for a controlled two-sided BEM source test.


## 2026-12-02 — OB-1 closed-mesh gate passed; BEM import audit prepared

### Work undertaken

- Confirmed PR #15 merged as `868de13c4e103237d19ac7b1cfa1bd34fd44350b`.
- Confirmed workflow run [#15](https://github.com/incus-skills/open-baffle-lab/actions/runs/46813010459) completed successfully, including image build, geometry generation, topology/normal audit and artifact upload.
- Downloaded and independently inspected the generated MSH 2.2 artifact and its JSON audit.
- Independently parsed the MSH elements and confirmed 4,368 triangles, 6,552 unique edges, exactly two incident triangles per edge, no same-direction shared-edge use, no unreferenced nodes, and only physical groups 1–5.
- Confirmed physical-group counts: front baffle 1,596; rear baffle 1,596; front diaphragm 348; rear diaphragm 348; perimeter 480. The imported artifact excludes the internal aperture wall.
- Added `validation/open-baffle-bem-import/run.py`, its README and a dedicated CI workflow. The test imports the mesh through Bempp, constructs ElectroAcouPy's lower-level BEM wrapper using the two diaphragm groups, and inspects imported normal projections, physical-group identity and source-space membership. It deliberately does not call the acoustic solver.

### Evidence boundary

- The geometry/topology gate is passed for this generated fixture.
- The BEM import/source-space test passed in hosted workflow [#20](https://github.com/incus-skills/open-baffle-lab/actions/runs/46814389450) on the final PR head. The retained artifact confirms the pinned package versions, all five imported physical groups, the two diaphragm source spaces and opposite direction-correction signs. No BEM solve was performed.
- A passing test will establish import and source-space construction for the pinned environment, not pressure, dipole phase, edge diffraction, acoustic accuracy or mesh convergence.
- The 18 mm thickness and 25 mm target mesh size remain fixture values, not design or convergence selections.
- The idealised flush-piston geometry still omits the actual cone contour, surround, rim, clearance gap and leakage.

### Resume from

Run the new OB-1 BEM import workflow. Inspect its JSON artifact and confirm that the pinned ElectroAcouPy/Bempp import preserves all five groups, that the two source spaces contain only groups 3 and 4, and that their direction-correction coefficients have opposite signs for the same global +Z motion. If it passes, review the exact source convention and decide whether the next bounded step should be a pressure solve with a deliberately simple dipole sanity comparison. Do not infer acoustic validity from successful object construction.


### Observed import/source-space result

- Pinned runtime: `electroacPy==2025.7.1`, `bempp-cl==0.4.2`.
- Imported MSH 2.2 mesh: 4,368 triangles; group counts 1,596 / 1,596 / 348 / 348 / 480 for physical groups 1–5.
- Imported front/rear diaphragm normal projections against global +Z: exactly +1 / −1.
- ElectroAcouPy constructed source spaces with 348 elements each, exclusively from groups 3 and 4. Direction-correction coefficients were +1 / −1.
- The full mesh remained the pressure-boundary grid (4,368 elements; 2,186 P1 degrees of freedom). Stationary groups 1, 2 and 5 were not selected as radiating sources.
- The wrapper's additional leading minus sign produced internal GridFunction coefficients −1 / +1. This package-internal algebraic sign is not treated by itself as a physical acoustic phase result.
- The run did not call `solve()` or `getMicPressure()`; no pressure or acoustic response was generated.

### Resume from

PR #16 is open for review. After it is reviewed and merged, the next bounded investigation can exercise a deliberately simple pressure solve and inspect the front/rear complex field and phase relationship before attempting to interpret a dipole polar. Keep that solve separate from any Alpha-15A electromechanical model or design optimisation.


## 2026-12-02 — OB-1 pressure-field symmetry diagnostic prepared

### Work undertaken

- Confirmed PR #16 merged as `ceda697f932a7d761d5e75e7d70bd146c40a86cf`.
- Confirmed merge-triggered workflow [#21](https://github.com/incus-skills/open-baffle-lab/actions/runs/46814940327) passed, including image build, geometry generation, mesh import and source-space construction.
- Added `validation/open-baffle-pressure-field/run.py` and its README.
- Extended the existing OB-1 workflow to run one 200 Hz prescribed-velocity exterior BEM solve after geometry and source-space checks.
- The runner uses the same global +Z velocity vector for the front and rear diaphragm groups; it records the wrapper's internal source coefficients, the per-face complex pressure contributions and their sum.
- Five observation pairs are mirrored about the plate thickness mid-plane at a common 1 m radius and sampled at 0°, 20°, 40°, 60° and 80° from +Z in the x-z plane.
- The runner checks finite complex pressures and source-summation consistency. It reports the front/rear antisymmetry residual, magnitude ratio and phase residual from 180° without imposing an acceptance threshold.

### Evidence boundary

- The pressure solve passed in hosted workflow [#24](https://github.com/incus-skills/open-baffle-lab/actions/runs/46815474418). The BEM solve completed in approximately 100 seconds; the retained JSON/CSV records finite complex pressures, zero reported source-summation discrepancy and a maximum mirrored-pair antisymmetry residual of approximately 2.14e-7.
- A passing execution would establish that this one prescribed-velocity solve completed and returned finite complex samples for the current fixture. It would not establish solver accuracy, finite-edge validation, dipole polar convergence, frequency response, mesh convergence or physical Alpha-15A behaviour.
- Reflection antisymmetry is an expected symmetry diagnostic for the mirrored geometry/source, not a substitute for an analytical finite-baffle reference.
- The 18 mm thickness, 25 mm mesh target, 200 Hz frequency and 1 m observation radius are test parameters, not adopted design values.

### Resume from

Review the pressure runner and inspect the hosted result. Check that both face contributions are finite, the total pressure is their sum, and the complex front/rear mirrored-pair relationship is physically consistent. Inspect the size and angular variation of the antisymmetry residual rather than treating mere execution as validation. If the solve fails, isolate the solver/API or numerical issue before expanding frequency, geometry or driver scope.


### Observed pressure-field result

- The run used `electroacPy==2025.7.1`, `bempp-cl==0.4.2`, 200 Hz, 1 m/s global +Z prescribed velocity, GMRES tolerance `1e-5`, and the 4,368-triangle MSH 2.2 fixture.
- Total complex pressure equalled the sum of the front-face and rear-face source contributions; reported maximum relative summation error was 0.
- Across mirrored observation pairs at 0°, 20°, 40°, 60° and 80°, the maximum normalised antisymmetry residual was approximately 2.14e-7.
- Front/rear magnitude ratios ranged from approximately 0.99999985 to 1.00000001. Maximum phase residual from 180° was approximately 8.9e-6 degrees.
- Front-side pressure magnitudes at 1 m were approximately 21.286, 19.965, 16.200, 10.518 and 3.641 Pa at the five angles.
- Independently re-parsed the retained MSH 2.2 artifact: 4,368 triangles, 6,552 edges, every edge incident to exactly two triangles, no same-direction shared-edge use, no unreferenced nodes, and physical-group counts 1,596 / 1,596 / 348 / 348 / 480.
- These results support the expected reflection-antisymmetric complex field for this idealised symmetric geometry and tested source-sign convention. They do not establish absolute acoustic accuracy, a finite-edge reference, mesh convergence, a frequency response, a converged polar or physical loudspeaker behaviour.

### Resume from

The first pressure-field gate has executed. Review the retained complex field and its symmetry diagnostics. The next useful bounded investigation is to establish numerical sensitivity: compare a second mesh resolution and/or solver tolerance at the same 200 Hz mirrored observation points before interpreting the angular samples as a stable radiation pattern. Keep the idealised geometry and prescribed velocity fixed during that comparison. Do not introduce the Alpha-15A electromechanical model until this acoustic source/mesh sensitivity is better understood.


## 2026-12-02 — OB-1 GMRES convergence and tolerance sensitivity prepared

### Observation prompting the next gate

- The first pressure-field run and its merge-triggered repeat produced finite complex pressure and a maximum mirrored-pair antisymmetry residual of approximately 2.14e-7.
- Inspection of the ElectroAcouPy wrapper showed that its `solve()` method discards the GMRES `info` return value. The initial run therefore did not establish independently that both source solves met the requested tolerance.
- The final callback residual was also not retained by the original runner.

### Work undertaken

- Added temporary instrumentation around the installed ElectroAcouPy BEM module's GMRES reference. It records `info`, iteration count and final callback residual for each source solve, then restores the original function.
- The runner requires `info == 0` for both source solves and retains diagnostics in its JSON output.
- Added a second run at tolerance `1e-6`, compared with the baseline `1e-5`, with geometry, mesh, frequency, medium, velocity and observation points held fixed.
- Added a comparison script to verify those controlled conditions and report absolute/relative complex-field differences and changes in symmetry diagnostics without a predetermined threshold.
- Extended the OB-1 workflow to retain both runs and the comparison output, including on failure.

### Evidence boundary

- The tolerance comparison passed in hosted workflow [#33](https://github.com/incus-skills/open-baffle-lab/actions/runs/46816600967). Both source solves returned `info == 0` at both requested tolerances.
- Bempp's callback residual is retained as emitted by its iteration counter; this runner does not independently normalise it.
- A successful comparison with `info == 0` for both source solves would establish solver convergence status and sensitivity to the requested tolerance for this one mesh/frequency/source case. It would not establish mesh convergence or absolute acoustic accuracy.

### Resume from

Review and run the tolerance-sensitivity PR. Confirm both source solves report `info == 0` at both tolerances, inspect iteration counts and callback residuals, and compare complex pressure changes across all mirrored points and per-face contributions. Only after this should a mesh-resolution perturbation be introduced.


### Observed GMRES tolerance result

- At tolerance `1e-5`, both source solves converged with `info == 0` in 23 iterations; final Bempp callback residuals were 7.60e-6 and 7.65e-6.
- At tolerance `1e-6`, both source solves converged with `info == 0` in 28 iterations; final callback residuals were 9.44e-7 and 9.46e-7.
- Callback residuals are reported as supplied by Bempp's iteration counter and are not independently normalised by this runner.
- Tightening the requested tolerance changed sampled complex pressure by at most approximately 3.12e-5 relative (0.00312%) and 6.27e-4 Pa absolute across total and individual face contributions.
- Maximum antisymmetry residual changed from approximately 2.14e-7 to 1.49e-7. Both runs reported zero source-summation discrepancy.
- This supports low sensitivity of the sampled field to the requested tolerance change on the current mesh. It does not bound mesh discretisation error or establish absolute acoustic accuracy.

### Resume from

The GMRES convergence/tolerance gate has passed. The next bounded perturbation is a second mesh resolution at the same 200 Hz frequency, prescribed global +Z velocity, medium and mirrored observation points. Keep the mesh change isolated; do not infer convergence from the solver-tolerance comparison.


## 2026-12-02 — OB-1 second mesh-resolution comparison prepared

### Observation prompting the next gate

The GMRES status/tolerance comparison passed and was merged as `5f243a8473dd47422a2dc7b17523622245eace30`. Both source solves returned `info == 0` at `1e-5` and `1e-6`; the maximum sampled complex-field change was approximately 3.12e-5 relative. This isolates requested-solver-tolerance sensitivity on the existing 4,368-triangle mesh, but leaves mesh discretisation sensitivity unexamined.

### Work undertaken

- Added a second OB-1 geometry fixture at a 20 mm target mesh size, retaining the 25 mm target mesh as baseline.
- Extended the pressure runner to record the geometry audit's mesh target size and imported physical-group triangle counts, and to check imported group identity/count consistency.
- Added a mesh comparison utility that verifies equal geometry, solver settings, source convention, observation coordinates, group identity and both GMRES convergence statuses.
- Extended the hosted workflow to audit/import the finer mesh, run the same 200 Hz pressure case at the baseline `1e-5` tolerance, compare complex total and per-face fields, and retain both mesh artifacts and diagnostics.

### Evidence boundary

This is one mesh-resolution perturbation. The comparison reports the observed change in a finite set of complex samples; it does not impose a pass threshold and does not establish asymptotic convergence, a discretisation-error bound, finite-edge model validity or absolute acoustic accuracy. The 20 mm target is a test resolution only.

### Resume from

Run the hosted workflow and inspect both geometry audits, source-space import, GMRES diagnostics, mesh counts, physical-group counts and complex-field comparison. Treat the result as mesh-sensitivity evidence. Do not call it mesh convergence or use it to infer the physical Alpha-15A response.


## 2026-12-02 — OB-1 two-resolution mesh-sensitivity result observed

### Execution

PR #19, “Measure OB-1 pressure-field sensitivity to mesh resolution”, was merged as b50d401210c18c9aa277e25122ff777ffcffebe1. Its hosted workflow [#39](https://github.com/incus-skills/open-baffle-lab/actions/runs/46829797546) completed successfully. The run retained the geometry meshes/audits, both BEM imports, baseline and finer pressure results, GMRES diagnostics, and the mesh-comparison JSON in artifact ob-1-mesh-sensitivity-99f653207e73f295fd8263d787eccf4b63fbc4f7.

### Observations

- Baseline 25 mm fixture: 4,368 triangles, 6,552 unique edges. Finer 20 mm fixture: 6,586 triangles, 9,879 unique edges (+50.8% triangles).
- Both meshes had zero open, non-manifold or inconsistently oriented edges. Both retained the same five physical groups and imported normal/source convention.
- Finer-mesh group counts: front baffle 2,472; rear baffle 2,472; front diaphragm 520; rear diaphragm 522; perimeter 600. The diaphragm face meshes are not exactly count-matched, although computed surface areas agree to reported precision and normal projections are +1/−1. Preserve this as a discretisation caveat.
- All four source solves (two per mesh) returned GMRES info == 0 at 1e-5. Each took 23 iterations. Finer-mesh callback residuals were 6.62e-6 and 6.67e-6, as emitted by Bempp's IterationCounter; they are not independently normalised.
- Maximum relative complex-field difference across total pressure and individual face contributions was 0.001623 (0.1623%); maximum absolute difference was 0.03414 Pa.
- Total front-side pressure magnitude increased 0.158–0.162% across the sampled 0–80° angles; corresponding phase changes were approximately −0.0063° to −0.0162°.
- Maximum mirrored antisymmetry residual decreased from 2.14e-7 to 8.15e-8. Source-summation discrepancy was zero in both runs.

### Interpretation boundary

The sampled field shows weak sensitivity to this one mesh-resolution change for the idealised 200 Hz, prescribed-velocity case. Two resolutions do not establish asymptotic convergence, discretisation-error bounds, absolute acoustic accuracy or finite-edge model validity. No pass threshold is adopted. The 20 mm mesh has slightly different front/rear diaphragm triangle counts, so it is not an exactly paired face triangulation despite the low antisymmetry residual.

### Resume from

Treat the two-resolution result as sensitivity evidence, not convergence. Consider whether a third mesh resolution or deliberately paired front/rear diaphragm triangulation would add materially useful evidence before moving toward broader finite-baffle frequency/angle behaviour. Keep the physical Alpha-15A electromechanical model, room/floor, slot loading, crossover and design optimisation outside this gate.


## 2026-12-02 — OB-1 third mesh-resolution sensitivity prepared

### Observation prompting the next gate

The merged two-resolution comparison showed a maximum sampled complex-field difference of approximately 0.1623% between the 25 mm and 20 mm fixtures. This is weak sensitivity evidence for one interval, but it does not show how the observed change behaves under a further refinement. The 20 mm mesh also has 520 front-diaphragm and 522 rear-diaphragm triangles, so its two source surfaces are not exactly count-matched.

### Work prepared

- Added a third geometry fixture with a 16 mm target mesh size, retaining the 25 mm and 20 mm cases.
- Extended the hosted workflow to audit topology/normals, import the BEM source spaces and execute the same 200 Hz prescribed-velocity pressure solve on the third mesh.
- Added comparisons from 25 mm to 16 mm and from 20 mm to 16 mm, with the same controlled geometry, source, medium, solver settings and observation points.
- Kept the comparison threshold-free and retained the triangle-count/triangulation caveat.

### Evidence boundary

The third resolution is intended to reveal whether the observed sampled-field change reduces, remains similar or increases over the next refinement interval. It cannot by itself establish asymptotic convergence, a discretisation-error bound, absolute acoustic accuracy or finite-edge model validity. The 16 mm value is a test resolution only.

### Resume from

Run the hosted workflow and inspect the third geometry audit, BEM import, both source-solve GMRES statuses, complex pressure outputs and the two mesh comparisons. Compare the adjacent 25-to-20 and 20-to-16 changes without imposing a threshold or presuming a convergence rate. Retain all front/rear mesh correspondence caveats. Do not expand to driver electromechanics, room/floor, slot loading or crossover until the result has been interpreted.


## 2026-12-02 — OB-1 three-resolution mesh-sensitivity result observed

### Execution and reproducibility

PR #21, “Add a third OB-1 mesh-resolution sensitivity observation”, was merged as `8e3c9a799401f43c4a3e8c206fdd87961583534f`. Hosted workflow [#43](https://github.com/incus-skills/open-baffle-lab/actions/runs/46848945622) completed successfully. The geometry, BEM import, pressure solve, GMRES diagnostics, three pairwise mesh comparisons and artifact upload all passed. The three archived comparisons were independently rerun with the retained `compare_meshes.py`; their summary values reproduced exactly.

### Observations

- Meshes: 25 mm = 4,368 triangles; 20 mm = 6,586; 16 mm = 9,972. All three are closed two-manifolds with no open, non-manifold or inconsistently oriented shared edges.
- Diaphragm group counts: 25 mm = 348 / 348; 20 mm = 520 / 522; 16 mm = 801 / 801 (front / rear). Front/rear normal projections remain +1 / −1.
- All six source solves returned GMRES `info == 0`. The 16 mm solves each took 22 iterations; callback residuals were 9.668e-6 and 9.667e-6 as emitted by Bempp's iteration counter, not independently normalised. Source-summation discrepancy was zero.
- Maximum relative complex-field difference: 25→20 mm = 0.162278%; 20→16 mm = 0.139239%; 25→16 mm = 0.299438%. Maximum absolute differences were 0.034141 Pa, 0.029726 Pa and 0.063862 Pa respectively.
- The adjacent relative difference decreases by approximately 14.2%. This is a modest observed reduction, not a fitted or asserted convergence rate.

### Front/rear triangulation correspondence observation

An independent coordinate-based audit of the retained MSH 2.2 meshes compared front and rear diaphragm triangles by canonical XY coordinates, ignoring node IDs and triangle winding. Results:
- 25 mm: 348 triangles per face; 1 matching triangle; 43 of 196 unique vertices matched.
- 20 mm: 520 / 522 triangles; 0 matching triangles; 52 of 287 front vertices and 52 of 288 rear vertices matched.
- 16 mm: 801 triangles per face; 1 matching triangle; 66 of 434 unique vertices matched.

Thus equal triangle counts at 25 mm and 16 mm do not mean the face triangulations are paired. A new reproducible correspondence audit is being added to the hosted workflow so this remains visible in future runs. The audit is diagnostic only; it does not impose paired triangulation as a requirement.

### Interpretation boundary

The three-resolution results support weak sensitivity of these sampled complex fields to the tested mesh changes, with a modestly smaller adjacent interval difference. They do not establish asymptotic convergence, an error bound, absolute acoustic accuracy or finite-edge model validity. Independently generated, non-corresponding front/rear face triangulations remain a discretisation variable. No numerical pass threshold is adopted.

### Resume from

Review the new front/rear correspondence audit in CI for all three meshes. Then consider a bounded paired-triangulation perturbation: keep the physical geometry, mesh density, source, medium, frequency, solver and observation points fixed as far as practicable, and compare against the existing independent-face triangulation. First determine whether a controlled paired mesh can be generated without changing the intended boundary geometry. Do not presume paired triangulation is necessary or more accurate, and do not move into driver electromechanics, room/floor, slot loading or crossover yet.


## 2026-12-02 — OB-1 paired diaphragm triangulation experiment prepared

### Observation prompting the investigation

PR #22 merged after workflow #46 passed. The coordinate-based audit is now
reproducible in CI for the 25 mm, 20 mm and 16 mm fixtures. It confirms that
the independently generated front/rear diaphragm meshes are not corresponding
triangulations, including where their triangle counts happen to be equal.

### Work prepared

- Opened [issue #23](https://github.com/incus-skills/open-baffle-lab/issues/23)
  to investigate a paired front/rear mesh while preserving the existing
  independent-face fixtures as the comparison baseline.
- Added an experimental geometry-generator option that copies the front
  diaphragm CAD surface to the rear plane, retaining its in-plane
  parameterisation, then reverses rear triangle winding after meshing.
- Added a strict mode to the correspondence audit so CI can require identical
  front/rear vertex, edge and triangle coordinate sets for the paired fixture.
- Extended the field-comparison utility to compare same-target-size meshes,
  without requiring the comparison mesh to be finer or to contain more
  triangles.
- Extended the hosted workflow to generate, audit, import and solve the paired
  fixture, then compare its sampled complex field with the independent-face
  25 mm baseline.

### Evidence boundary

This is an implementation experiment only. No result yet establishes that
Gmsh's copied-surface construction yields identical triangulations, that the
result remains conformal and correctly oriented, or that the BEM import and
pressure solve succeed. The CI run must establish those conditions before
interpreting the field comparison. No accuracy threshold or preference for
paired triangulation is adopted.

### Resume from

Inspect the paired-fixture CI stages in order: correspondence requirement,
closed topology and normal audit, physical-group/BEM source import, both GMRES
source-solve statuses, and the same-resolution complex-field comparison. If
the copied-surface construction cannot satisfy the geometric and boundary
checks, record the obstacle and stop before treating any pressure difference
as evidence about triangulation correspondence.


## 2026-12-02 — OB-1 paired diaphragm triangulation result

PR #24 merged as `e233018e82ba68fbcbfb61c1be9bc1ee5fadde4a`. Workflow #48
passed the full geometry, correspondence, topology, BEM-import, pressure,
GMRES and comparison sequence.

The copied-surface fixture produced exact front/rear diaphragm coordinate
correspondence: 348 triangles, 196 unique vertices and 543 unique edges
on each face. The full 4,368-triangle exterior mesh was closed and
consistently oriented, with no open or non-manifold edges. All five physical
groups were preserved in BEM import; the two source spaces each contained
348 elements and retained the expected opposite direction projections.

The independent-face and paired fixtures used the same nominal 25 mm target
size, 4,368 total triangles, geometry, 18 mm fixture thickness, prescribed
global +Z velocity of 1 m/s, 200 Hz, medium, GMRES tolerance 1e-5 and
observation points. Both source solves in both runs returned GMRES info=0
in 23 iterations. Callback residuals were Bempp IterationCounter values,
not independently normalised.

Maximum sampled complex-field difference: 0.005621 Pa. Maximum relative
complex-field difference: 0.00028464 (~0.0285%). Source-summation discrepancy
was zero. Maximum mirrored antisymmetry residual was 2.14e-7 for the
independent mesh and 1.56e-8 for the paired mesh.

The copied-surface construction is feasible for this fixture, and the
sampled field is weakly sensitive to this specific triangulation change.
The result does not establish which mesh is more accurate, a discretisation
error bound, asymptotic convergence, or a general need for paired faces.
No numerical acceptance threshold or design choice is adopted.

### Resume from

Consider whether a second paired resolution would materially improve the
investigation by testing the interaction between mesh refinement and
front/rear correspondence. Preserve the independent-face series as the
existing baseline; do not assume pairing is superior. If no useful next
comparison is identified, close issue #23 with this bounded feasibility and
field-sensitivity result and return to the wider OB-1 validation sequence.


## 2026-12-02 — OB-1 second paired-resolution comparison prepared

### Scope

Opened [issue #26](https://github.com/incus-skills/open-baffle-lab/issues/26) to repeat the independent-versus-paired diaphragm triangulation comparison at the existing 20 mm target size. Closed issue #23 as completed after PR #24 established the copied-surface construction and PR #25 recorded the 25 mm comparison.

### Work prepared

- Extended the hosted OB-1 workflow to generate a paired 20 mm fixture using the existing copied-surface option.
- Added strict front/rear vertex, edge and triangle correspondence checking, BEM import/source-space audit, and the same prescribed-velocity pressure solve.
- Compared the paired 20 mm result with the existing independent-face 20 mm result, keeping the original 20 mm geometry/pressure artifacts as the baseline.
- Added paired-20 mm outputs to the retained workflow artifact and documented the experiment boundary in the geometry README.

### Evidence boundary

The workflow has been prepared but has not yet established that the paired 20 mm mesh passes correspondence, topology, source import or solver gates. No pressure comparison result is available yet. Actual mesh element counts may differ even with the same nominal target size. No accuracy reference, numerical threshold or preference for paired triangulation is introduced.

### Resume from

Run the hosted workflow. Inspect the paired 20 mm correspondence and topology reports, physical-group counts, BEM source-space audit, both GMRES source-solve statuses and the same-resolution complex-field comparison. If an upstream gate fails, retain the diagnostic artifact and do not interpret the field comparison. Compare with the 25 mm paired-versus-independent observation only after the 20 mm result is complete; do not infer an asymptotic trend from two triangulation comparisons.


### Workflow sequencing correction — 2026-12-02

The first PR #27 workflow attempt reached the paired 20 mm comparison before the independent-face 20 mm pressure result had been generated. The comparison therefore failed with a missing `artifacts/open-baffle-pressure-field-fine/pressure-field-results.json`. This was an ordering defect: the baseline-producing stage already existed later in the workflow. The paired 20 mm generation/audit/import/solve/compare block has been moved to immediately after the independent 20 mm pressure solve. No baseline substitution or solver change was made. The corrected workflow must run before the comparison can be interpreted.


## 2026-12-02 — OB-1 paired 20 mm comparison completed

PR #27 merged as `bfa00f43b0056997cec306dd1dae940c56be474f`. Corrected workflow #55 passed all geometry, correspondence, topology, BEM-import, pressure, GMRES and comparison stages. The first attempt's missing-baseline failure was a workflow-ordering defect; the paired block was moved after the independent 20 mm pressure solve, preserving the intended same-resolution baseline.

The paired 20 mm diaphragm faces correspond exactly: 520 triangles, 287 unique vertices and 806 unique edges per face. The paired exterior mesh has 6,584 triangles and 9,876 unique edges, with no open, non-manifold or inconsistently oriented shared edges. The independent 20 mm mesh has 6,586 triangles and 9,879 edges; its front/rear diaphragm groups contain 520/522 triangles, compared with 520/520 for the paired fixture. Both passed topology checks. The paired BEM import retained all five physical groups and 520 source-space elements on each face, with expected opposite normal projections.

Both source solves for both meshes returned GMRES info=0 in 23 iterations at tolerance 1e-5. Callback residuals were Bempp IterationCounter values, not independently normalised. Maximum source-summation discrepancy was zero. Maximum mirrored antisymmetry residual was 8.15e-8 for the independent mesh and 2.10e-8 for the paired mesh.

Maximum sampled complex-field difference: 0.000744 Pa absolute and 3.7643e-5 relative (~0.003764%). This is below the 25 mm observation (~0.0285%), but two observations do not establish a resolution trend or accuracy. Actual mesh element counts differ, and neither mesh is a reference solution. No threshold, asymptotic convergence claim, superiority or general pairing requirement is inferred.

Artifact: workflow #55, artifact ID 15615916342 (`ob-1-mesh-sensitivity-538b479293c786920cbb9065b49b61ce36a48bfe`). The retained archive includes the paired geometry, correspondence, topology, BEM-import, pressure and comparison outputs.

### Resume from

The bounded paired-versus-independent comparison at 25 mm and 20 mm is complete. Return to the wider OB-1 validation sequence; do not treat paired triangulation as a selected general requirement. The next investigation should be chosen from the remaining validation uncertainties rather than extending this comparison solely to accumulate resolutions.


## 2026-12-02 — OB-1 calibration observables and observation domain

### Analytical correction

Inspection of the existing pressure-field runner confirmed that it executes one frequency per run (default 200 Hz), at a 1 m radius, with five x-z-plane observation pairs at 0°, 20°, 40°, 60° and 80°. The rear point for each pair is reflected through the plate thickness mid-plane. The driver centre is (254, 254) mm: horizontally centred on the 508 mm plate, but vertically offset on the 965.2 mm plate. The runner has no frequency sweep, sampling grid or peak detector.

The reflection symmetry of the current plate/source/free-field configuration makes front/rear antisymmetry an integrity relationship, not a useful discriminator for in-plane geometry changes that preserve the symmetry. The primary working discriminator is therefore absolute complex front-side pressure over frequency and angle. Rear pressure and the antisymmetry residual remain as integrity observations. The simple c/(2D) estimate is retained only as a characteristic frequency scale; it does not establish a unique on-axis pressure peak or a predictable 10% peak shift.

### Documentation added

- Added [OB-1 calibration observables](docs/design/ob-1-calibration-observables.md), distinguishing the geometry discriminator, derived readouts, symmetry integrity monitor, conditional peak-frequency readout and proposed complex-pressure norm.
- Added [OB-1 observation domain](docs/design/ob-1-observation-domain.md), recording the exact existing mirrored-point construction and separating it from a proposed 50–500 Hz, 1/12-octave frequency-domain calibration grid.
- The proposed global-reference normalisation avoids division by local pressure near nulls; full frequency/angle difference fields remain necessary because a global maximum norm can under-emphasise local structure.
- The 3:1 discrimination factor remains proposed. Numerical variation must be established independently for both reference and perturbed geometries.

### Follow-on investigation

Opened [issue #29](https://github.com/incus-skills/open-baffle-lab/issues/29) for the frequency-sweep implementation and a candidate 10% baffle-height reduction from 965.2 mm to 868.68 mm, holding the remaining physical inputs fixed. This is a controlled investigative probe, not a design selection. No solver, mesh generator, geometry fixture or numerical acceptance threshold was changed in this documentation stage.

### Resume from

Review the documentation PR. The next implementation stage is issue #29: add a reproducible frequency sweep, parameterise the single height perturbation, and establish numerical variation separately for each geometry before evaluating geometry discrimination. Do not assume a stable f_peak exists; determine whether the computed response supports that readout.

## 2026-12-02 — OB-1 frequency-response smoke result

### Executed scope

The hosted smoke workflow completed successfully for the reference 965.2 mm baffle and the candidate 868.68 mm baffle at 200 and 250 Hz. Both geometries used a 508 mm width, fixed diaphragm centre (254, 254) mm, 856 cm² area-equivalent piston, 18 mm trial thickness, 25 mm target mesh size, prescribed global +Z velocity of 1 m/s, the same free-field medium, 1 m observation radius and five angles (0°, 20°, 40°, 60°, 80°).

### Observed field difference

- Reference mesh: 4,368 triangles; reduced-height mesh: 3,980 triangles. Both were generated by the geometry runner, which requires closed two-manifold topology and consistent orientation.
- All BEM source spaces imported successfully. All eight source/frequency GMRES solves (four per geometry) returned info=0, with 23–24 iterations.
- Maximum global-reference-normalised complex front-pressure difference across the ten sampled frequency/angle pairs: 0.0427125 (4.271%), at 250 Hz on-axis; maximum absolute complex difference 1.48188 Pa.
- At 200 Hz the maximum normalised difference was 1.756%; at 250 Hz it was 4.271%. The maximum difference decreased with angle at both sampled frequencies. Magnitude-difference sign changed between the two frequencies; phase differences were approximately 1.60–2.16°.
- Maximum global-scale antisymmetry residuals were 2.24e-8 (reference) and 2.97e-8 (reduced height). Source-summation discrepancy was zero.

### Interpretation boundary

This establishes that the multi-frequency execution and geometry-comparison path runs and that the two tested geometries produce different sampled complex pressure fields under matched nominal conditions. It does not establish a frequency response, a stable peak, a geometry effect independent of mesh presentation, numerical uncertainty, the proposed 3:1 criterion, or absolute acoustic accuracy. The actual element counts and triangulations differ, and numerical variation has not yet been assessed separately for either geometry. The 50–500 Hz band and 1/12-octave grid remain proposed.

### Resume from

Extend the smoke to the declared candidate frequency domain, inspect whether the response contains an identifiable peak, and then establish solver-tolerance and mesh-resolution variation independently for both geometries before interpreting geometry discrimination.


## 2026-12-02 — OB-1 full frequency-domain height-perturbation probe completed

### Execution and retained evidence

PR #31 merged as `62c05a385c4d8f3e37293d2cb79215e17982c0a0`. The full frequency-domain workflow [#1](https://github.com/incus-skills/open-baffle-lab/actions/runs/46923544241) completed successfully. Retained artifact: `15631960431`, `ob-1-frequency-domain-probe-eb5e61288b96b83c48da544b6e1d7daceb3f7a70`.

The run used 41 frequencies from 50 to 500 Hz at the initial 1/12-octave spacing, including the 500 Hz endpoint, and five mirrored front/rear observation pairs at 0°, 20°, 40°, 60° and 80°. Each geometry therefore has 205 complex pressure samples.

### Geometry, import and solver observations

- Reference fixture: 508 × 965.2 mm, 4,368 triangles.
- Candidate fixture: 508 × 868.68 mm, 3,980 triangles.
- Both retain the (254, 254) mm diaphragm centre, 856 cm² area-equivalent piston, 18 mm trial thickness, 25 mm target mesh size, global +Z velocity 1 m/s, 1 m observation radius, rho=1.22 kg/m³, c=343 m/s and exterior BEM.
- Both meshes passed closed two-manifold, consistent-orientation and BEM import/source-space checks. Five physical groups were retained; diaphragm normal projections were +1 / −1.
- All 164 GMRES source solves returned `info == 0` (82 per geometry). Reference iterations ranged 21–33; candidate iterations ranged 20–31. Maximum Bempp callback residuals were 9.948e-6 and 9.905e-6 respectively; these callback values are not independently normalised.
- Source-summation discrepancy was zero. Maximum global-scale mirrored antisymmetry residuals were 5.472e-7 (reference) and 8.122e-8 (candidate).

### Frequency response and geometry comparison

The on-axis pressure magnitude rose at every sampled frequency for both fixtures. Neither sampled response contains an interior local maximum in the 50–500 Hz band. The largest sampled values occur at the 500 Hz endpoint: 85.542 Pa (reference) and 79.420 Pa (candidate). No `f_peak` is identified; the endpoint maximum is not a peak.

Using the global maximum reference pressure (85.542 Pa) as the common normaliser, the maximum sampled complex front-pressure difference is 6.155 Pa, or 7.1948%, at 500 Hz on-axis. The maximum normalised difference by frequency increases from 0.0166% at 50 Hz to 7.1948% at 500 Hz. Maximum normalised differences by angle are 7.1948% (0°), 6.4887% (20°), 4.7505% (40°), 2.7925% (60°) and 0.9124% (80°).

### Interpretation boundary

This is evidence that the two generated fixtures produce different sampled complex pressure fields over the tested frequency/angle domain. It does not isolate geometry effect from mesh presentation: the meshes have different element counts and independently generated triangulations despite sharing the same nominal target size. It does not establish a numerical uncertainty bound, mesh convergence, absolute acoustic accuracy or the proposed 3:1 discrimination criterion. The frequency band and sampling grid remain proposed test conditions. No design or construction selection follows.

### Resume from

Establish frequency-dependent solver-tolerance variation separately for the reference and reduced-height fixtures on their existing meshes and identical observation coordinates. Then assess mesh-resolution variation separately for each geometry. Retain per-frequency/per-angle complex differences and their spatial pattern; do not rely only on one global scalar. Revisit the proposed 3:1 comparison only after these numerical observations are available. The absence of an interior on-axis maximum means no peak-frequency readout should be forced from this band.


## 2026-12-03 — OB-1 full-frequency mesh-resolution sensitivity

### Execution

The matrix workflow generated and solved six meshes: reference and 10%-reduced-height fixtures at 25, 20 and 16 mm target sizes. Each run used the same 41-frequency 50–500 Hz grid, five mirrored observation angles, prescribed global +Z diaphragm velocity of 1 m/s, 1 m observation radius, rho=1.22 kg/m³, c=343 m/s, exterior BEM and requested GMRES tolerance 1e-5.

All six meshes passed closed two-manifold and consistent-orientation audits. All six BEM import audits retained physical groups 1–5, source groups 3/4, expected opposite diaphragm normals, matching velocity-space DOFs and internal source coefficients -1/+1. Each mesh's recorded SHA-256 matched the actual retained MSH file. Every one of the 492 GMRES source solves returned `info == 0` (82 per mesh).

### Mesh and solver observations

| Geometry | Target | Triangles | Group counts (1/2/3/4/5) | Iterations |
|---|---:|---:|---|---:|
| Reference | 25 mm | 4,368 | 1596/1596/348/348/480 | 21–33 |
| Reference | 20 mm | 6,586 | 2472/2472/520/522/600 | 20–33 |
| Reference | 16 mm | 9,972 | 3809/3809/801/801/752 | 20–32 |
| Reduced height | 25 mm | 3,980 | 1418/1418/348/348/448 | 20–31 |
| Reduced height | 20 mm | 5,944 | 2170/2170/522/522/560 | 20–30 |
| Reduced height | 16 mm | 9,064 | 3379/3379/801/801/704 | 19–29 |

The maximum callback values remain Bempp IterationCounter values and are not independently normalised. By mesh, their maxima were 9.9481e-6, 9.9036e-6, 9.9821e-6, 9.9049e-6, 9.8225e-6 and 9.9476e-6 in table order.

### Frequency/angle mesh-resolution comparison

All six pairwise comparisons use one common global scale, 85.5416698 Pa (the reference-height 25 mm sweep's maximum front pressure). The comparator retains each of the 205 complex field differences per pair and per-frequency/per-angle maxima.

| Geometry | Pair | Maximum normalised complex difference | Maximum absolute difference | Location |
|---|---|---:|---:|---|
| Reference | 25→20 mm | 0.12069% | 0.10324 Pa | 475.683 Hz, 0° |
| Reference | 20→16 mm | 0.10099% | 0.08639 Pa | 475.683 Hz, 0° |
| Reference | 25→16 mm | 0.22004% | 0.18822 Pa | 475.683 Hz, 0° |
| Reduced | 25→20 mm | 0.11425% | 0.09773 Pa | 500 Hz, 0° |
| Reduced | 20→16 mm | 0.08865% | 0.07583 Pa | 500 Hz, 0° |
| Reduced | 25→16 mm | 0.20236% | 0.17310 Pa | 500 Hz, 0° |

The maximum adjacent-resolution difference decreases from 25→20 to 20→16 mm for both geometries. This is not evidence of asymptotic convergence or a fitted convergence order. The reference 20 mm mesh has 520/522 front/rear diaphragm triangles; equal target size does not ensure corresponding triangulation.

### Comparison with the candidate geometry effect

The previous 25 mm height-perturbation comparison has a maximum complex front-pressure difference of 7.19478% on the same common scale. At each of 205 frequency/angle samples, the geometry-difference magnitude divided by the largest of the three observed resolution-pair differences for the corresponding geometry is above 3: minimum 3.372 and median 6.937 for the reference resolution sequence; minimum 3.361 and median 6.884 for the reduced-height sequence.

This is a preliminary observed margin against the three-resolution spread, not a declaration that the proposed 3:1 discrimination criterion passes. The geometry comparison at 25 mm uses independently generated meshes with different counts (4,368 and 3,980 triangles). The resolution sequences do not quantify same-target alternative triangulations or total numerical uncertainty. The prior solver-tolerance differences (0.0160750% reference, 0.0157561% reduced) are smaller than the measured resolution spread, but neither quantity bounds all numerical/model effects.

### Interpretation boundary and resume point

The candidate 10% height reduction remains an investigative probe, not a design choice. The current evidence shows a geometry-associated field difference larger than the observed three-resolution variation at every sampled point, but mesh-construction sensitivity remains unmeasured over the full band and the geometry comparison remains confounded by different triangulations. No acceptance threshold, convergence claim, error bound, absolute accuracy or design decision follows.

Next: test same-geometry mesh-construction sensitivity over the full frequency grid, ideally comparing independent and paired diaphragm triangulation at a fixed target size while preserving all other inputs and observations. Do not silently treat the measured resolution spread as the complete numerical uncertainty envelope.


## 2026-12-03 — OB-1 full-frequency mesh-construction sensitivity and combined comparison

### Hosted execution

PR #37's push workflow [#47027238800](https://github.com/incus-skills/open-baffle-lab/actions/runs/47027238800) and pull-request workflow [#47027262341](https://github.com/incus-skills/open-baffle-lab/actions/runs/47027262341) both completed successfully. Each run executed four 41-frequency sweeps (reference/reduced geometry × independent/paired diaphragm construction) and the comparison job. Retained comparison artifact: 15682807445.

All four meshes passed closed two-manifold and consistent-orientation audits. BEM imports preserved the expected five physical groups and the diaphragm source groups with the expected normal/source coefficient convention. All 328 GMRES source solves returned info == 0 (82 per sweep). Iteration ranges were 21–33 for both reference runs and 20–31 for both reduced-height runs.

### Construction sensitivity

| Geometry | Construction | Total triangles | Diaphragm correspondence |
|---|---|---:|---|
| Reference, 965.2 mm | Independent | 4,368 | Measured; not paired |
| Reference, 965.2 mm | Paired | 4,368 | Exact: 348 triangles, 196 vertices, 543 edges per face |
| Reduced, 868.68 mm | Independent | 3,980 | Measured; not paired |
| Reduced, 868.68 mm | Paired | 3,980 | Exact: 348 triangles, 196 vertices, 543 edges per face |

The maximum independent/paired complex front-pressure difference was 0.023871% (0.020419 Pa) for the reference geometry at 500 Hz on-axis, and 0.022879% (0.019571 Pa) for the reduced geometry at 448.985 Hz on-axis. This is a small observed sensitivity for the one tested construction change at 25 mm; it does not establish superiority or a general paired-mesh requirement.

### Geometry-difference stability across construction modes

The independent/independent geometry comparison has a maximum complex difference of 7.19478% (6.154537 Pa), at 500 Hz on-axis. Recomputing the geometry difference using paired/paired fields gives 7.19474% (6.154502 Pa) at the same sample. Across all 205 frequency/angle samples, the relative complex discrepancy between the independent-mode and paired-mode geometry-difference fields ranges from 0.0053% to 0.0820%, with median 0.0333%. The sign of the magnitude change is the same for all 205 samples.

This is evidence that the geometry-difference pattern is stable across the two tested mesh-construction modes. It does not prove that other construction modes, resolutions or geometry representations behave identically.

### Combined observed numerical-variation comparison

At each frequency/angle sample, the observed comparison envelope was taken as the maximum of:
- the three resolution-pair differences within each geometry (25→20, 20→16 and 25→16 mm);
- independent-versus-paired construction difference within each geometry at 25 mm;
- the 1e-5 versus 1e-6 solver-tolerance difference within each geometry.

All values use the common 85.5416698 Pa reference scale. Comparing the geometry-associated complex difference against that pointwise maximum gives:

| Geometry comparison construction | Minimum ratio | Median | Maximum | Samples below 3 |
|---|---:|---:|---:|---:|
| Independent / independent | 3.361 | 6.884 | 40.383 | 0 / 205 |
| Paired / paired | 3.363 | 6.886 | 40.397 | 0 / 205 |

The smallest ratio is at 50 Hz and 80°. It is governed by the measured resolution spread; construction and tolerance differences are smaller at that sample. The proposed 3:1 comparison is not adopted as an acceptance threshold, and these ratios do not constitute a formal uncertainty bound. They describe the margin against the finite set of numerical variations actually measured.

### Interpretation boundary and resume point

For this idealised finite-plate / area-equivalent flush-piston model, the candidate 10% height perturbation produces a sampled complex-field difference that is larger than the observed solver-tolerance, three-resolution and 25 mm construction variations at all 205 samples. The geometry-difference pattern is also highly stable between the two tested construction modes.

This does not establish absolute acoustic accuracy, asymptotic convergence, an error bound or physical-baffle behaviour. The model still excludes the physical cone/surround, floor/room, slot/cavity, H-frame, split-baffle and driver electromechanics. The construction-by-resolution interaction at 20/16 mm remains unmeasured. No design dimension, mesh size, construction mode or numerical acceptance threshold is selected.

Resume by deciding whether the remaining construction-by-resolution interaction would materially improve the current bounded reconstruction. Do not assume it is mandatory; the present evidence is sufficient to describe the tested geometry effect relative to the measured envelope, with the stated limits.


## 2026-12-03 — Tiered acoustic validation workflow proposal

### Change

A focused CI change is proposed in PR #38, stacked on the current OB-1 mesh-construction investigation branch. Routine pull requests retain the two-frequency OB-1 smoke test and the independent pulsating-sphere calibration test. The full-frequency geometry probe, six-sweep resolution study, four-sweep construction study and extended geometry diagnostic become manually dispatched workflows. Their source scripts, matrices and retained artifacts are not removed.

The smoke workflow's path filters are narrowed to Python validation sources, acoustic-container inputs and its own workflow definition. Documentation-only edits no longer trigger an acoustic solve. Full-study feature-branch push triggers are removed so a push followed by a pull request does not execute the same matrix twice.

### Evidence and limits

The smoke test exercises geometry generation for the reference and reduced-height fixtures, BEM import/source-space audit, two representative frequencies (200 and 250 Hz), and complex-field comparison. It is an implementation regression, not a substitute for the 41-frequency investigation, resolution sensitivity, construction sensitivity or complete numerical-uncertainty assessment. The pulsating-sphere calibration workflow is unchanged.

### Resume point

Review PR #38 and its workflow trigger diff. After it is accepted and merged, dispatch the relevant full study explicitly when a change requires that evidence. Do not interpret the smoke check as validating a full investigation.


## 2026-12-03 — OB-1 merge and investigation checkpoint

### Repository state

- PR #37, full-frequency mesh-construction sensitivity, was squash-merged as `1b572f3db8d996f357f50a4fa23d31b613791dfd`.
- PR #38, tiered acoustic validation workflows, was squash-merged as `680791b522d51a74f940053e565702efef979407`.
- The stacked branches were reconciled with the post-#35 `main` history before their respective merges.
- The PR #38 smoke workflow passed on its reconciled head: [run #47045087609](https://github.com/incus-skills/open-baffle-lab/actions/runs/47045087609).
- No pull requests remain open at this checkpoint.

### Interpretation and sufficiency

The current OB-1 numerical comparison includes tolerance, three-resolution and 25 mm construction observations. The height-perturbation complex-field difference exceeds the largest measured numerical variation at all 205 samples for both independent/independent and paired/paired geometry comparisons. This is an observed margin against the finite tested comparisons, not a formal uncertainty bound, a pass of an adopted 3:1 rule, or absolute validation.

Construction-by-resolution interaction at 20/16 mm remains unmeasured. It is not treated as a mandatory next experiment: the current bounded reconstruction is sufficient to describe the geometry-associated effect within the tested idealised model and declared observation domain. Reopen that question only if a concrete reconstruction need or later observation makes it material.

### CI execution mode

Routine pull requests now run the bounded OB-1 two-frequency smoke test for relevant source/environment changes. The pulsating-sphere regression remains separate. Full-frequency geometry, mesh-resolution and mesh-construction studies and extended geometry diagnostics are manually dispatched when their evidence is needed. The smoke test is not a substitute for those studies.

### Issue housekeeping and resume point

The completed bounded issues #26, #29, #34 and #36 are closed with their results and limits recorded in the issue threads. The next engineering traversal should return to the wider investigation rather than extend the OB-1 numerical matrix by default. A useful next question is how to carry the validated-within-scope OB-1 finite-plate result into the continuous-baffle model, while keeping the current piston surrogate distinct from the physical Alpha-15A cone/surround and preserving the unresolved slot-loading and driver-integration boundaries.


## 2026-12-03 — Alpha-15A driver-source model evidence audit

### Repository and source review

Re-entered the project using AGENTS.md, PROJECT-STATE.md, the latest progress entry, issue #1 and the initial continuous-baffle baseline. Confirmed the OB-1 checkpoint remains scoped to an idealised rigid finite plate and area-equivalent flush piston with prescribed velocity. No physical driver source model had been validated.

Reviewed the repository's Alpha-15A parameter transcription, the historical H-frame/slot-loading note and the initial-model baseline. Checked the reproduced Eminence datasheet and the DATS pair report against the external source records. The manufacturer catalogue projection supplies a complete small-signal T/S set, including Sd 856.3 cm², one-way Xmax 3.8 mm, Mms 59 g, Cms 0.25 mm/N, Bl 7.7 Tm, Re 5.88 ohm and Le 0.84 mH. The reported DATS pair supplies per-unit Fs, Qms, Qes, Qts, Re and sensitivity at 125 Hz, but not a complete per-unit model. The pair's identity relative to the physical project drivers is not established.

The 97 dB datasheet average sensitivity, 94.3 dB database figure and 92.5 dB DATS-pair sensitivity at 125 Hz have different or unresolved measurement definitions and must remain distinct. The historical slot note's Sd approximately 600 cm² and Xmax approximately 5 mm conflict with the currently cited manufacturer values and remain unusable as design inputs until their provenance is reconstructed.

### Documentation change

Added [Alpha-15A driver-source model — evidence and first formulation](docs/design/alpha-15a-source-model.md). It records source provenance, separate catalogue and DATS projections, derived consistency checks, the linear free-air electromechanical equations, mapping to an acoustic surface velocity, limitations and missing evidence. Updated project state and the initial-model baseline cross-reference.

### Interpretation and resume point

The catalogue T/S set is the first executable small-signal baseline, not a measurement of the user's physical driver(s). The DATS pair is an incomplete independent observation and must not be merged with catalogue values without an explicitly labelled hybrid projection. The OB-1 piston surrogate remains distinct from the physical cone/surround and the electromechanical source.

Next: inspect the exact pinned electroacPy 2025.7.1 LEM and LEM-to-BEM code, verify parameter units/conventions and determine whether acoustic radiation loading feeds back into the mechanical model. Then run a bounded catalogue-nominal free-air diagnostic for impedance, displacement, velocity and acceleration. No slot, T-Bass, room/floor, crossover, amplifier output impedance or full-system model is included at this stage.

### 2026-12-03 follow-up — pinned LEM execution and coupling audit

The new diagnostic ran successfully in the existing acoustic-environment pull-request workflow:
- Workflow run #21: https://github.com/incus-skills/open-baffle-lab/actions/runs/47084781767
- Diagnostic artifact ID: 15707719506 (package/source audit, results JSON and frequency-response CSV)
- Installed package: electroacPy 2025.7.1; Python 3.12.16; NumPy 1.26.4; SciPy 1.15.3.
- 241 logarithmically spaced frequencies, 10 Hz–1 kHz; ideal 1.0 V input normalisation; no enclosure or BEM solve.
- Maximum relative difference from independent equations: input impedance 0; velocity 3.23e-16; displacement 4.40e-16; acceleration 3.56e-16; volume velocity 4.22e-16.
- Package-derived values: Rms 2.124798 N·s/m (derived from rounded catalogue Mms/Cms/Qms), Fs 41.4404 Hz, Qms 7.23, Qes 1.52353, Qts 1.25837, Vas 263.112 L using rho=1.22 kg/m³ and c=343 m/s. Area-equivalent radius 165.097 mm; Sd×Xmax 325.394 cm³. These modest differences from catalogue Fs/Q/Vas follow from recomputation from rounded primitive inputs and the selected medium.
- Maximum displacement on the sampled grid was 0.4445 mm per unit input at 34.81 Hz. This is only a transfer-function diagnostic, not an amplifier or operating-level recommendation.

The installed source audit's nine implementation checks all passed. It confirms the package's LEM-to-BEM relationship is one-way: BEM is solved with unit surface velocity and the driver LEM velocity is applied in post-processing. The LEM velocity expression excludes the separately calculated radiation impedance, and the BEM solve does not feed its acoustic loading back into the driver model. Therefore the package does not provide a fully coupled voltage-driven finite-baffle driver model through this path.

The diagnostic validates package execution and equation consistency only. It does not validate catalogue data against a physical unit, cone/surround radiation, finite-baffle loading feedback, BEM field accuracy, excursion at a real amplifier output, thermal behaviour or crossover integration. The 1 V input is a normalisation. No design decision follows.

Resume point: decide whether a free-air LEM source multiplied by the BEM unit-velocity transfer is sufficient for the next comparison purpose. If not, specify the physical-driver evidence or radiation-feedback coupling needed; do not infer that a larger BEM sweep will resolve a source-model limitation.


### Continuity status

PR #39 remains open and unmerged: https://github.com/incus-skills/open-baffle-lab/pull/39. Its pinned-package LEM diagnostic passed in workflow run #21. The issue #1 continuity thread now records the source-data separation, package coupling boundary, result summary and review state.


## 2026-12-03 — Measurement and model-correspondence methodology initiated

### Purpose and documentation

Added [Measurement, characterisation and model correspondence methodology](docs/design/measurement-and-characterisation-methodology.md) as an initial working procedure. Its purpose is to create a transparent, revisable link between each simulation projection and the physical configuration it represents, then return physical observations to subsequent model reconstruction. It is not presented as a fixed laboratory standard.

The document distinguishes calibration, component/configuration characterisation and as-built conformance/system verification. It records the intended measurement chain, driver electrical/electromechanical and acoustic characterisation, baffle/loading observations, crossover integration, as-built system measurements, model-to-measurement correspondence, evidence preservation and methodological revision. It also makes explicit that stronger laboratory practices should be introduced where they provide a practical evidential advantage, not imposed as blanket prerequisites.

### Current planned measurement path

- REW on Linux is the intended environment for electrical impedance and T/S-related measurements, with a suitable two-channel interface arrangement and calibrated non-inductive sense resistor still to be established and checked.
- A free-air Alpha-15A impedance trace and a second added-mass or suitably characterised sealed-volume measurement are planned. Raw traces and extraction/correction choices are to be retained; no undocumented Mmd convention is adopted.
- OpenRefMic v2 with REW is the intended acoustic measurement setup. It is not an electrical impedance fixture, and its individual correction data and complete acquisition path will need to be preserved.
- No physical driver or loudspeaker conformance measurements have yet been made under this plan.

### Continuity correction and resume point

The earlier progress entry described PR #39 as open at that checkpoint. PR #39 was subsequently merged as `0110117b5332388019c565d51e0697e882dcd58e`; the main-branch project state and Alpha-15A source-model note contain its accepted evidence boundary. PR #41, concerning the sphere-calibration stage, was subsequently superseded and closed after its work was carried forward into PR #43. PR #43 was merged as `5419cbdc04af15d3517d4deafb6567cb98660f34`; its successful smoke run does not by itself establish finite-plate impedance accuracy or resolve the catalogue air-load convention.

Next: use the merged methodology as a connected, revisable procedure rather than a laboratory-standard specification. Continue the radiation-impedance investigation by running the opt-in 41-point 50–500 Hz characterisation, then assess impedance-specific mesh/tolerance sensitivity on a small representative subset. Preserve the distinction between convention-independent extraction and any later interpretation relative to catalogue Mms. Physical measurement details should be refined when the actual fixture and measurement session are established.


## 2026-12-03 — OB-1 generalised radiation impedance: sphere calibration and first finite-plate extraction

### Boundary-pressure integration and analytical calibration

Added a shared P1 boundary-pressure integration helper and a pulsating-sphere calibration. The helper evaluates P1 pressure at triangle centroids, integrates over selected physical groups, weights by the prescribed motion shape, and audits triangle winding against Bempp normals. The sphere uses uniform outward radial motion; the OB-1 piston uses the global translation shape n_z. These are distinct motion fields, and the sphere calibration validates the integration sign/units rather than finite-plate geometry.

The 50 mm sphere mesh contained 1,142 triangles; its faceted area was about 0.54% below the analytical area. Four GMRES solves at 200, 400, 800 and 1,200 Hz converged (11 iterations each). Numerical radiation resistance was positive at every frequency. The maximum relative complex-impedance difference from the analytical sphere expression was 0.7463% at 200 Hz; the other differences were 0.7238%, 0.6592% and 0.5981%. This is a one-mesh, one-tolerance observation; geometry and BEM contributions have not been separated.

### OB-1 extraction

Applied the integration to the summed boundary-pressure fields from the two independent diaphragm source solves, over physical groups 3 and 4, with the global translation shape n_z. The reference fixture was 508 × 965.2 mm, 18 mm trial thickness, 25 mm target mesh, and diaphragm centre (254, 254) mm. The mesh contained 4,368 triangles; 696 diaphragm triangles were integrated across both faces.

At 200 Hz, Zrad = 4.363872 + j35.622428 N·s/m. At 250 Hz, Zrad = 12.014520 + j46.739155 N·s/m. All four source solves converged (23–24 GMRES iterations); normal orientation residual was zero and the real part was positive at both frequencies. The integrated two-face area was 0.17056214 m², approximately 0.41% below 2Sd.

### Catalogue LEM comparison and interpretation

Retained the free-air catalogue LEM as baseline and evaluated raw Zrad direct addition as an explicitly uncorrected diagnostic. Catalogue Mms is stated to include air load; the reference impedance convention is unresolved, so the direct-addition result may double-count part of the loading and is not a physically reconciled Alpha-15A prediction. The two-frequency diagnostic changed velocity, displacement and scaled pressure magnitudes by about 33.8% at 200 Hz and 35.1% at 250 Hz. These figures show the numerical significance of the raw impedance in this scalar equation, not the physical driver's true loading correction.

### CI and next evidence

PR #43 smoke workflow run #25 (run ID 47101929365) completed successfully and now retains the sphere mesh/results, OB-1 mesh/audit, impedance extraction, LEM comparison and pressure outputs. Routine PR CI remains a two-frequency smoke. An opt-in manual workflow-dispatch input exposes a 41-point logarithmic 50–500 Hz radiation-impedance characterisation; that full sweep has not yet been run. No impedance-specific mesh/tolerance sensitivity study has been run.

Next: review PR #43; run the opt-in frequency characterisation when useful; assess impedance-specific numerical sensitivity on a small representative subset; continue investigating the catalogue Mms reference convention before treating any coupled LEM projection as physically reconciled. No physical measurements, absolute finite-plate accuracy, design selection, crossover or amplifier decision is introduced.


## 2026-12-03 — Merge radiation-impedance extraction and retire predecessor PR

PR #43 was squash-merged as `5419cbdc04af15d3517d4deafb6567cb98660f34` after the latest pull-request smoke workflow (run 47103293481) completed successfully. PR #41 was closed as superseded; the sphere integration helper and four-frequency analytical calibration are included in #43, so no separate implementation branch is left open.

The Actions history was checked for the opt-in 41-point 50–500 Hz workflow-dispatch characterisation. No such completed run was found. The successful run was a pull-request smoke and did not execute the full sweep. The sweep remains the next numerical observation; impedance-specific mesh/tolerance sensitivity is also outstanding. No physical measurement or new design decision was introduced.


## 2026-12-03 — OB-1 full-frequency radiation-impedance characterisation

### Work undertaken

- Enabled and ran the opt-in 41-point logarithmic 50–500 Hz radiation-impedance characterisation in workflow run [47120648681](https://github.com/incus-skills/open-baffle-lab/actions/runs/47120648681), commit `85997790203ffba26a1470d1f1efb7749ee62014`.
- Inspected the retained artifact, including the full complex impedance results, mesh, geometry audit, LEM/pressure diagnostics and solver records.
- Added the full sweep observations and their limits to [the OB-1 radiation-impedance validation record](docs/validation/ob1-radiation-impedance.md).
- Added an opt-in workflow path and comparison script for a bounded impedance-specific mesh/tolerance study. This is a proposed executable study in the review branch; it has not yet run.

### Observations

- All 82 source solves converged at the requested GMRES tolerance 1e-5; iteration counts ranged from 21 to 33 and the largest final callback residual was 9.9548e-6.
- The real part of the extracted impedance was positive at all 41 frequencies.
- Im(Zrad)/omega rose from 23.3808 g at 50 Hz to a sampled maximum of 29.7593 g at 250.5936 Hz, then fell to 13.9714 g at 500 Hz.
- Radiation resistance rose from 0.01035 to 65.71995 N·s/m over the same interval. It remains distinct from the reactive-mass interpretation.
- The effective reactive mass is frequency-dependent over this interval; neither sweep endpoint establishes an asymptotic mass.

### Boundaries

- One 25 mm mesh and one solver tolerance were used for the full sweep. Impedance-specific mesh and tolerance effects remain unmeasured.
- The result remains the idealised rigid finite plate and area-equivalent flush piston. It is not a physical Alpha-15A loading measurement or absolute finite-plate accuracy claim.
- Catalogue Mms includes air load, but the corresponding reference impedance convention remains unresolved. Raw-Zrad direct addition remains an uncorrected diagnostic.
- No physical measurements, design decisions, crossover decisions or amplifier operating points follow.

### Resume from

Review and run the opt-in sensitivity study introduced in the current branch: 25/20/16 mm target meshes at 50, 250.5936168 and 500 Hz, plus a 1e-6 tolerance case on the 25 mm mesh. The baseline is rerun in the same job. Inspect complex impedance, real/imaginary differences and Im(Zrad)/omega without imposing an acceptance threshold. Reorient based on the observed variation before deciding whether further numerical work is useful.

## 2026-12-03 — OB-1 radiation-impedance sensitivity study completed

- PR #44 was merged and the manual sensitivity workflow completed in run [47138794822](https://github.com/incus-skills/open-baffle-lab/actions/runs/47138794822), commit `0999f8c8d39c8fd84a5925cb08c5f73a87db1f50`.
- All 24 BEM source solves converged across the 25/20/16 mm mesh comparisons and the 1e-6 tolerance case, at 50, 250.5936 and 500 Hz.
- Maximum relative complex-impedance differences from the same-run 25 mm / 1e-5 baseline were 0.2414% (20 mm), 0.4123% (16 mm) and 0.006423% (tighter tolerance). The maximum effective-reactive-mass difference was 0.1181 g (16 mm mesh).
- These are finite sampled comparisons, not formal error bounds, asymptotic convergence or absolute finite-plate accuracy. Mesh/tolerance interaction was not tested. The extracted impedance remains an idealised OB-1 acoustic-load observable, not a physical Alpha-15A loading measurement.

## 2026-12-03 — Driver-model parameterisation direction

### Work undertaken

- Added [driver models and parameter provenance](docs/design/driver-models-and-parameter-provenance.md) to record a common modelling direction supporting idealised synthetic archetypes, real drivers with published data, and the currently specified physical drivers with provisional gaps.
- Separated driver electromechanical properties from the frequency-dependent acoustic radiation load, and recorded why coupling must account for the acoustic reference condition represented by a sourced driver parameter set.
- Distinguished sourced, measured, derived, provisional, unknown and not-applicable parameter states; retained the difference between a deliberately synthetic value and a provisional placeholder for missing real-driver data.
- Described calculation-local execution dependencies so unresolved parameters do not become a global pipeline gate. Execution, parameter validation and predictive correspondence remain distinct.
- Linked the new note from the initial model baseline, measurement methodology, README and project state.

### Boundaries

- This is an architectural/documentation direction, not an implemented software schema or coupled solver.
- No idealised parameter values, complete Beta-12LTA/FT17H parameter inventory, physical measurements or new driver/design choices were introduced.
- The Alpha-15A mass/reference convention remains unresolved and visible; no reference-load correction was adopted.

### Resume from

Use the parameter-set distinctions when the next driver-model or coupled-system calculation is selected. Identify its actual parameter dependencies and permit declared provisional scenarios where useful; do not wait for unrelated missing parameters or imply that executable results are validated.


## 2026-12-03 — Dependency-aware parameter derivation and output qualification

### Architectural refinement

Extended the driver-model parameterisation direction to treat derived values and model outputs as nodes in a dependency graph, rather than relying on a static parameter/provenance table alone. Each run should retain the exact input versions, evidence, transformations, assumptions and model configuration used; the report is a run-specific view of the dependency closure, not the authoritative store of provenance.

Qualification propagates through every dependency used by an output. Thus an output depending on provisional (C_{ms})—including derived resonance or system-Q results and coupled LEM outputs—must retain that qualification. Outputs whose calculations do not use (C_{ms}) need not inherit it. A conservative summary can surface the most cautionary dependency, but sourced, measured and derived are not a linear ranking of evidence quality and should not be collapsed into one status.

When an input changes, dependent derived values and outputs become stale relative to the new parameter set and require recomputation. The prior run remains reproducible against its original inputs. A derived value based on a measurement remains derived, with measured evidence in its lineage; it is not relabelled as a direct measurement. An effective reactive-mass quantity derived from \\(Z_{\\mathrm{rad}}(f)\\) is not automatically driver moving mass \\(M_{ms}\\).

### Sequencing and boundaries

The initial working path is the currently specified Alpha-15A, Beta-12LTA and FT17H with available evidence and explicitly provisional scenarios for gaps. The architecture remains open to idealised synthetic archetypes and other real drivers with published data, without requiring those parameter sets to be populated first.

This remains a documentation/architecture refinement. No dependency engine, automatic invalidation/recomputation, run-report schema or qualification algorithm was implemented; no driver values, physical measurements or design choices were added.

Resume by applying the dependency and qualification distinctions to the first concrete driver or coupled-system calculation, then refine the graph granularity and report fields from the actual dependencies exposed.


## 2026-12-04 — FT17H parameter and model-input inventory

### Work undertaken

- Added a preliminary FT17H parameter record alongside the existing published impedance chart record, preserving the distinction between direct cursor transcription, pixel-digitised magnitude and approximate phase extraction.
- Inventoried the five pending chart groups: frequency response, magnitude/phase, harmonic distortion, group delay, and burst-decay/sonogram.
- Identified currently unknown parameter domains and chart-specific acquisition/interpretation questions without filling gaps with guessed values.
- Recorded how separately named provisional scenarios may be introduced only when a calculation requires an explicit assumption, with dependency-specific qualification and preserved run lineage.
- Linked the parameter record from the published-chart index and project navigation/state.

### Boundaries

- The five additional chart groups have not been inspected or digitised in this work unit.
- No new FT17H numerical parameter, fitted electrical/acoustic model, physical measurement or calibration claim was introduced.
- Existing impedance digitisation and provisional phase trace were not changed.
- No crossover, equalisation, attenuation, delay, amplifier or driver-selection decision follows.

### Resume from

Capture and inspect the five original FT17H chart images individually. Establish axes, units, scales, legends and visible measurement conditions before deciding whether each supports qualitative transcription or numerical digitisation. Revisit the existing impedance phase trace against its original image separately.


## 2026-12-04 — Capture Fostex FT17H primary specifications and response graph

### Work undertaken

- Inspected Fostex's current FT17H product page, owner manual and April 2024 Speaker Components catalogue.
- Added a separate manufacturer-source record with the published nominal specifications, the response/impedance graph source URL, graph axes and angular traces, and source-specific interpretation boundaries.
- Captured the product-page graph as a distinct source image (50 Hz–50 kHz, approximately 60–120 dB, 0°/30°/60° response traces and a 4–64 Ω impedance scale). The graph has not yet been digitised; its measurement conditions are not established from the image.
- Preserved the current product page/manual's 30 W music-input statement separately from the 2024 catalogue's 10 W rated-input statement. They have not been treated as interchangeable.
- Updated the FT17H parameter inventory and published-chart index so manufacturer data, third-party chart observations and unknowns remain distinct.

### Boundaries

- No manufacturer graph pixel digitisation or fitted curve was performed in this work unit.
- The five additional third-party chart groups remain pending; the existing third-party LIMP impedance CSV and approximate phase trace were not changed.
- No project physical measurement, complex acoustic transfer function, phase reference, crossover, power-limit conclusion or driver-selection decision is established.
- The manufacturer graph does not provide a full three-dimensional directivity field or the installed response of the project system.

### Resume from

Digitise the Fostex manufacturer graph as its own source dataset, retaining 0°, 30°, 60° and impedance traces separately. Inspect the April 2024 catalogue graph as a separate edition before deciding whether it duplicates the product-page graph. Then resume the five third-party chart captures without merging source layers.

## 2026-12-04 — Initial baffle placement and listening reference

### Work undertaken

- Added [initial baffle placement and listening reference](docs/design/initial-baffle-placement-and-listening-reference.md) to preserve the current physical placement hypotheses, seated listening reference, listener-distance parameter and anticipated baffle stock information.
- Recorded the Beta-12LTA physical centre at 1,020 mm nominal height, with a 960–1,070 mm estimated observation-height interval derived from the supplied 6-foot listener / Stressless Large mid-recline context.
- Recorded the Alpha-15A floor-interaction objective without selecting its height, and left FT17H placement open relative to the Beta-12LTA.
- Made listener distance an explicit free-field observation parameter without inventing a numerical value; separated it from toe-in and from later room/environment parameters.
- Recorded hardwood plywood 2,440 × 1,220 × 18 mm as nominal anticipated stock information, explicitly not hard constraints or final baffle dimensions/thickness.
- Linked the record from project navigation and current project state.

### Boundaries

- No baffle dimensions, driver coordinates beyond the Beta vertical reference, horizontal symmetry arrangement, toe-in, listener distance, final material thickness or room configuration was selected.
- Ear-height and stock dimensions remain approximate / nominal, not measured constraints.
- No acoustic placement simulation or physical measurement was performed. The existing three-driver exploratory sweep did not include baffle placement or coherent acoustic summation.

### Resume from

Parameterise the loudspeaker, observation and environmental geometries separately. When useful, select a provisional listener-distance value for finite-distance free-field observations and compare it as an observation variable; investigate Alpha floor interaction and FT17H/Beta relative placement without treating the current reference as an optimum.

## 2026-12-04 — Separate intended baffle surface from physical construction

### Work undertaken

- Extended the initial placement reference and baffle-geometry note with a parameterisation that describes the intended mounting surface independently of its physical realisation.
- Carried the same distinction into `docs/design/driver-models-and-parameter-provenance.md`, where target-surface geometry and physical realisation are represented as acoustic-environment parameters rather than intrinsic driver parameters.
- Defined the flat continuous-baffle reference as the planar, zero-curvature case.
- Recorded how a curved target can locate driver mounting references and provide nominal local surface orientations, while keeping driver-axis orientation independently adjustable.
- Distinguished a continuously curved single baffle from separate planar panels approximating the same target surface.

### Findings and boundaries

- The two construction approaches may approximate the same intended surface but are not assumed acoustically equivalent: panel edges, seams, gaps, finite thickness, supports and front/rear interactions remain distinct.
- No curve family, radius, control points, panel count, panel angles or construction method has been selected.
- The initial flat continuous baffle remains the reference; curved and faceted configurations are future geometry perturbations.
- No simulation, measurement or physical design decision was made.

### Resume from

Retain the target-surface representation when defining the initial geometry parameters. Select a concrete curve/profile representation only when a bounded comparison requires it, and preserve the distinction between target geometry, driver-axis orientation and physical construction.


## 2026-12-04 — Paired-microphone acoustic measurement possibilities

### Work undertaken

- Extended the working measurement methodology to describe a possible second OpenRefMic v2 as a distinct measurement capability, without making a pair a build requirement.
- Recorded near-field mode compensation as one candidate arrangement, including its two-position geometry, simultaneous time-domain subtraction, spacing-related response correction and the distinction between the published implementation's reported performance and an unvalidated OpenRefMic implementation.
- Corrected the source lineage: Reinhold Lutz authored the 2023 audioXpress mode-compensation article; Struck and Temme are cited there for a related but distinct “Simulated Free Field Measurements” reference.
- Preserved other candidate uses: microphone-unit comparison and substitution, simultaneous on-/off-axis or listening-position observations, simultaneous observations of different drivers, and comparisons along a listening direction for curved or segmented baffles.
- Updated project state and retained the distinction between candidate configurations, their dependencies and any future laboratory requirements.

### Findings and boundaries

- Agreement between microphones is useful comparative evidence, not proof of absolute correctness. Substitution can expose relative differences but does not establish absolute SPL calibration.
- Mode compensation is not simply subtraction followed by an FFT: microphone spacing creates a frequency-dependent response, and the cited implementation uses compensation/correction processing. Its reported performance is not attributed to an OpenRefMic pair.
- Simultaneous spatial/source observations are not interchangeable with the near-field mode-compensation geometry and do not constitute a complete polar or system measurement by themselves.
- No second microphone, circuit, fixture, processing implementation, calibration method, acquisition workflow or acceptance criterion was selected.
- No hardware was built and no acoustic measurement or validation was performed.

### Resume from

When the first OpenRefMic v2 design and acquisition path are established, examine whether two units and a synchronous multi-input interface are worthwhile. Keep the mode-compensation, unit-comparison, spatial-observation and multi-source configurations distinct, and only then decide which require further circuit or processing investigation.

## 2026-12-04 — Requirement fulfilment across project boundaries

### Work undertaken

- Extended the paired-microphone documentation with a general distinction between the context in which a requirement originates and the project, configuration or combination of resources whose affordances may fulfil it.
- Applied the distinction to the relationship between the loudspeaker investigation and OpenRefMic v2, without transferring the loudspeaker investigation's full measurement requirements into the microphone project's scope.
- Recorded that capabilities may be distributed across hardware, acquisition interfaces, software, fixtures and other projects, and that later reuse does not retroactively redefine a project's original purpose.

### Findings and boundaries

- Requirement origin and fulfilment are related but need not be co-located.
- Fulfilment may be partial or distributed. The relationship should make visible what is supported, what remains unsupported, and what constraints or dependencies the selected affordances introduce.
- An available capability is not itself a requirement, and partial fulfilment should not be represented as complete.
- This is a working architectural distinction, not a fixed project taxonomy, schema or mandatory documentation procedure.
- No hardware, measurement, implementation or design decision was introduced.

### Resume from

When a requirement is assigned to a project or configuration, retain its originating context and examine whether the selected affordances meet it fully, partly or not at all. Revisit the relationship if the project boundary, configuration or available capabilities change.


## 2026-12-04 — Alpha-15A motion observation and control possibilities

### Work undertaken

- Recorded Alpha-15A motion control as an additional, non-sequential system-level projection alongside the existing T-Bass/hybrid and active-crossover possibilities.
- Distinguished closed-loop motion control from T-Bass loading/amplification and from active crossover: it concerns feedback from the driver's mechanical motion, not bass loading or band allocation.
- Added MEMS accelerometer-based motion observation as a possible extension to the measurement regime, at the same exploratory level as the paired-microphone possibilities.
- Kept mechanical observation, microphone-based acoustic observation and closed-loop control distinct, while allowing a future synchronous acquisition arrangement to relate them.

### Findings and boundaries

- An accelerometer measures local acceleration; it does not directly provide complete diaphragm motion, displacement, volume velocity or acoustic output.
- Sensor mounting, mass, location, orientation, calibration, bandwidth, noise and synchronous acquisition may affect both the observation and the system being observed.
- Feedback feasibility depends on the complete sensor/controller/driver/amplifier loop, including force authority, excursion and thermal limits, nonlinearities, delay, bandwidth and stability. Published `BL` or `Qts` alone does not establish suitability.
- No accelerometer, mounting, acquisition path, controller, control law, amplifier arrangement, bandwidth, performance benefit or implementation was selected. No measurement, simulation or validation was performed.
- The proposal is specific to the Alpha-15A; no corresponding tweeter implementation is currently proposed.

### Resume from

If useful, first investigate a non-feedback Alpha-15A motion-observation arrangement and its measurement disturbance and calibration requirements. Consider closed-loop control separately, only after the driver's motion, force limits, amplifier interface and candidate loop dynamics can be characterised.


## 2026-12-04 — Separate system characterisation, driver diagnostics and motion control

### PR #51 amendment

Refined the Alpha-15A motion-observation record to distinguish three purposes:

- routine system characterisation of the assembled loudspeaker, including acoustic and electrical observations;
- occasional driver-level mechanical diagnostics, used to answer focused questions about motion in the assembled context;
- active motion feedback, where sensing participates in a controller that modifies amplifier drive.

The diagnostic sensor is now described by a technology-neutral interface contract rather than a selected sensor: compatible single-ended or balanced voltage output to an audio-interface line input; defined sensitivity in mV/g or mV/(m/s²); and a contact or non-contact coupling method that does not materially perturb the observed motion. Magnet/adhesive mounting and optical sensing are examples only. The record notes that reduced mechanical activity is not proof of negligible acoustic output, and that motion diagnostics do not replace acoustic characterisation or conventional T/S extraction.

The routine measurement regime does not require an accelerometer or other motion sensor. Mode compensation remains within system-level acoustic characterisation. No sensor, mount, acquisition hardware, controller, control law, measurement procedure or performance claim has been selected or validated.

### Resume from

Review the amended [PR #51](https://github.com/incus-skills/open-baffle-lab/pull/51). The documentation change is ready for review; it has not been merged.


## 2026-12-04 — MFHIS application and upward recursive generation

### Work undertaken

- Recorded that applying MFHIS in the open-baffle project includes applying it recursively to the project's own documentation. Documentation participates in the observational ecology by preserving and exposing the conditions for observation, challenge, reconstruction and reorientation.
- Added a provisional methodological synthesis distinguishing the terrain under investigation from observation of the methodology's application and adequacy within that terrain, while retaining their recursive relationship.
- Preserved AOR, TLR, RSS and RSR as related to the common observational concern of how an observer observes, preserves and allows for reconstruction. No new definitions or mandatory sequence were imposed.
- Distinguished downward recursion into finer examination within a terrain from upward generative recursion, through which bounded terrain observations can contribute to wider methodological understanding and other, potentially orthogonal, applications.
- Recorded that upward contribution is not automatic generalisation: provenance, observer position, conditions, evidence, reasoning and limitations must remain available for examination in another terrain.
- Recorded collection and coherent separation as preceding categorisation; loci as provisional observational collections of recurring organisational features rather than ontology; and pattern language as something that may develop from observed relationships.
- Extended the interface-contract synthesis to distinguish interface relocation from contract redefinition and to separate contract continuity, lineage continuity and behavioural continuity.

### Findings and boundaries

- The open-baffle terrain is both an application of MFHIS and a source of observations through which the observational discipline can be examined and elaborated.
- A bounded investigation can contribute upward without exhaustively pursuing every implication within its originating terrain.
- Similarity of terminology or apparent correspondence across terrains does not establish equivalence or universal generality.
- No EOP ontology, canonical loci taxonomy, universal pattern language, project-wide record schema, repository architecture or mandatory recursive workflow was established.
- No loudspeaker design, physical implementation, measurement or simulation decision was changed.

### Resume from

Use the new [MFHIS application and recursive-generation synthesis](docs/mfhis-application-and-recursive-generation.md) as a provisional load-bearing orientation. Continue collecting and coherently separating observations from distinct terrains before imposing a shared categorisation. When a candidate cross-terrain contribution is made, preserve its originating context and examine the correspondence in the receiving terrain rather than assuming transfer.

## 2026-12-04 — Candidate AI skills and the OE resource relationship

### Work undertaken

- Added an explicitly open boundary between methodological observations/domain applications and AI skill stabilisation.
- Distinguished emergence of a candidate skill from the separate decision to stabilise, maintain or publish it. Recurrence, naming, a locus, a pattern, a methodological distinction or a successful domain application alone does not establish that a skill is warranted.
- Related the project's developing understanding to the current `oe-skills` distinctions among methodological context, developing pattern language, terrain and provisional instruments, without treating that repository as the owner of every OE/MFHIS-related skill or as a mandatory project dependency.
- Preserved the unresolved relationship between skills as perturbation instruments and skills as importable interpretive structures that bias agent trajectories toward deterministic-enough outcomes.
- Distinguished terrain-local use, rebinding, extension and upward contribution to shared resources; retained provenance and transfer limitations.
- Kept profiles conceptually distinct from skills as possible compositions of capabilities and obligations for particular observer positions or operational contexts.
- Preserved as open the scope relationship between general OE/MFHIS resources, domain- and project-local skills, and possible terrain-independent resources.

### Findings and boundaries

- Loci, patterns, methodological distinctions, domain applications and candidate skills may each become locally stabilised, but they are not mandatory stages in a pipeline or automatic warrants for further encapsulation.
- A candidate skill may be investigated without being published. Its identifiable contribution, contextual applicability, distinctiveness, provenance and observable adequacy may inform judgement, without constituting a fixed or exhaustive set of acceptance criteria.
- Skill encapsulation is a possible stabilisation where an identifiable agent-facing contribution can be observed; recurrence alone is insufficient.
- The scope and generality of a resource should be discovered through application rather than assigned in advance.
- The compatibility between perturbation instruments and interpretive structures remains a productive question, not an established equivalence or replacement definition.
- No skill catalogue, lifecycle, profile schema, repository dependency, central ownership model, universal skill taxonomy, publication criterion or new project-local skill was established. No open-baffle AI skill or profile system was created. No change was made to `oe-skills`.

### Resume from

Continue observing the boundary between methodological observations, patterns, instruments, capabilities, skills and profiles through actual applications. Preserve local context and provenance; examine proposed transfer in the receiving terrain. Do not turn the open questions into a skill architecture until application provides grounds for further stabilisation.

## 2026-12-04 — Recursive re-entry, coherent separation and component-production discontinuity

### Work undertaken

- Extended the MFHIS application synthesis to record RSR as preserving the opportunity for recursive re-entry and traversal, rather than only acting as an end-of-traversal sufficiency check.
- Applied coherent separation to the project state space: distinctions, relationships, asymmetries, differentials of magnitude and directions of travel maintain differentiated observer positions without treating the elements as isolated compartments.
- Distinguished local stabilisation from exhaustion. A traversal may locally stabilise when no further relevant distinction is apparent from the current observer position and scope; re-entry becomes available when perturbation changes the system, relationships, evidence or observer position sufficiently for further distinctions to become apparent. Change alone need not trigger re-entry.
- Recorded that TLR collection itself reveals terrain requirements by exposing what evidence permits, conceals or leaves confounded. Competing Beta-12LTA datasets and comparative microphone observations illustrate why apparent completeness or agreement does not establish sufficiency.
- Clarified that where preserved lineage and evidence do not support a reconstruction required for a particular purpose, the local investigation is responsible for acquiring further observations appropriate to the unresolved question. Physical measurement of the actual drivers is a possible response, not a universal mandatory next step.
- Recorded component availability and production discontinuity as a further perturbation. Existing measurements remain evidence about the particular units and conditions characterised; they do not establish the properties or behavioural equivalence of a future production batch.
- Captured the project context of a prospective customised Eminence production run with a minimum order quantity of 50, while leaving the eventual specification, tolerances, batch variation and production evidence unestablished.
- Distinguished contract continuity, lineage continuity and behavioural continuity in the context of a customised successor. A new component projection may preserve a relationship definition while changing its parameterisation and behaviour; equivalence requires observation.

### Findings and boundaries

- RSR is treated as an opportunity for re-entry and traversal, not a terminal completeness gate.
- The absence of further apparent distinctions is local to observer position, purpose, scope and available evidence, not an absolute declaration that the terrain is exhausted.
- Perturbation reopens traversal only when it changes what becomes observable or relevant; not every change necessarily does so.
- Sufficiency remains purpose- and component-identity-dependent. No fixed sufficiency taxonomy, universal stopping rule, production specification, batch-equivalence claim, measurement procedure or loudspeaker design decision was established.

### Resume from

Continue the FT17H and driver evidence work while preserving source identity, acquisition conditions, transformations and unresolved confounders. When physical measurements of the project drivers become available, use them as new observations that may challenge or extend existing parameterisations. Treat any customised Beta-12LTA production as a distinct component projection until its specification and behaviour are evidenced. Revisit the interface contracts only where observations show that their required relationship or adequacy needs revision.

## 2026-12-04 — FT17H published chart evidence and continuity reconciliation

### Work undertaken

- Reconciled the FT17H parameter/model-input inventory with the chart records now present in the published-measurement workstream.
- Distinguished source-image capture, visual inspection, digitisation and acceptance of a quantitative observable as separate states.
- Recorded the ARTA spectrum-magnitude chart as digitised to 120 interpolated samples, retaining its stated dB re 20 µPa reference and unknown microphone/calibration/geometry conditions.
- Recorded the ARTA magnitude/phase chart as having 66 visible magnitude samples above its 100 dB display floor; quantitative phase extraction remains unaccepted, with the 20.1 Hz / 146.5° cursor transcription retained as a direct source observation.
- Recorded the supplied ARTA harmonic-distortion chart as captured and inspected, with D2/D3/D4 digitisation still pending and the numeric test level unknown.
- Renamed the empty phase column in the magnitude/phase CSV to `phase_deg_not_extracted` so its schema does not imply that phase digitisation has occurred.
- Updated the FT17H published-chart index, per-driver continuity record and project-state summary to match these evidence states.

### Findings and boundaries

- The Fostex manufacturer graph, independent LIMP impedance chart and separate ARTA charts remain distinct source layers; none silently overwrites another.
- The two ARTA magnitude charts use different stated references: dB re 20 µPa and dB re 20 µPa/V. Their absolute levels must not be combined or compared until the measurement scaling and conditions are established.
- 1/12-octave CSV sampling of 1/6-octave-smoothed displays remains an interpolated representation of rendered traces, not independent measurement resolution.
- The harmonic-distortion screenshot visibly identifies D2, D3 and D4 curves, but “à niveau moyen +” does not establish a numeric test level.
- Direct public image URLs have not yet been established for the supplied ARTA screenshots. The article URL is retained as a general retrieval route; recorded checksums identify the supplied attachments but cannot reconstruct them. Source-image recoverability therefore remains an open issue, not a resolved one.
- Group delay and burst-decay/sonogram images remain to be supplied and inspected.
- No image digitisation was independently numerically validated in this continuity-only pass. No physical FT17H measurement, fitted model, crossover or design decision is established.

### State changes

- Updated `parameter-record.md`, the published-chart index, the per-driver README, the magnitude/phase record and its CSV header, and the FT17H section of `PROJECT-STATE.md`.
- No rebase or merge with `main` was performed. The branch remains 34 commits ahead and 5 behind at the time of this entry; preserve its investigation history and reconcile the five mainline commits separately before PR integration.

### Resume from

- Digitise the already captured harmonic-distortion chart, retaining each harmonic order and the unknown numeric test level.
- Obtain and inspect the group-delay and burst-decay/sonogram images.
- Establish recoverable source-image URLs or accessible archival artifacts for the supplied ARTA screenshots.
- Audit the LIMP phase and ARTA magnitude/phase extraction against their source images before accepting quantitative phase data.
- Before opening a PR, reconcile the branch with current `main` without discarding the chart-capture history, then review the parameter and project continuity records again.


## 2026-12-05 — FT17H image-set inspection and measurement-regime requirements perturbation

- Completed qualitative inspection of the supplied group-delay, burst-decay and sonogram images and created separate records for each representation. This completes visual coverage of the published third-party FT17H chart set; it does not complete quantitative digitisation or recover the native acquisition data.
- Added the group-delay cursor transcription (20.1 Hz / 4.626 ms) while keeping the author's approximately 0.4 ms conclusion distinct from our observation of the full curve.
- Recorded the burst-decay waterfall's visible 2.78 ms gating annotation and period extent, and the sonogram's period and logarithmic intensity/colour scales. Their common acquisition/processing relationship remains unestablished.
- Rechecked harmonic-distortion cursor values against their separate axes: 70.13 dB is consistent with the 70 dB magnitude-axis floor; D3 = 110.80562% exceeds the displayed 100% distortion-axis maximum. The D3 value remains transcribed and unresolved.
- Recorded that the FT17H article page has no identified downloadable numerical exports, while the author reportedly supplies `.ZMA`/`.FRD` files for some other drivers. This is a publication availability finding, not proof that the original acquisition data no longer exists.
- Added native-data preservation, machine-readable export and interoperability as candidate affordances for the project's top-level measurement-regime design. No equipment, software, format or procedure has been selected.
- Added interpretation-source distinctions (author's conclusion, our observation from a source representation, our independent measurement) to the general methodology.
- Recorded image-processing-assisted trace geometry recovery as investigated, not adopted. Direct visual digitisation remains the method used in the present FT17H work.
- No physical FT17H measurement, full harmonic/group-delay digitisation, sonogram matrix extraction, calibration claim, fitted model or design decision was introduced.

### Source-image recovery follow-up

- Located and inspected eight `ob_`-prefixed JPG files in the user's Library, representing seven distinct chart images across the FT17H third-party chart set.
- Verified that the two distortion filenames are byte-identical and calculated SHA-256 hashes for all seven distinct files.
- Added `source-image-inventory.md` and linked the image identities/checksums from the FT17H README and the group-delay, burst-decay and sonogram records.
- Reconciled the FT17H parameter inventory: group-delay, burst-decay and sonogram images are captured and qualitatively inspected, not pending capture.
- The image bytes remain in the user's Library and have not yet been committed to the repository. The inventory is an identity bridge, not an archive; a project-controlled archival copy remains outstanding.
- No native ARTA/LIMP numerical exports were recovered, and no additional digitisation or physical measurement was introduced.

### Continuity

Next: complete the file-by-file reconciliation map for the six mainline commits against this branch before further broad documentation consolidation. Then review the updated FT17H records and the measurement-regime capability-design addition. Archive the seven identified JPGs in a durable project-controlled store when a suitable binary transfer path is available. Do not begin equipment selection until the top-level requirements have developed sufficiently to evaluate candidate affordances.


## 2026-12-05 — FT17H published chart images committed and embedded

### Work undertaken

- Committed the seven distinct original published chart JPGs under `docs/measurements/published-driver-charts/fostex-ft17h/source-images/` in commit `b715840`.
- Verified the committed image bytes against the SHA-256 identities previously calculated from the recovered Library copies; all seven expected hashes match.
- Embedded each image in its corresponding FT17H record: LIMP impedance, ARTA spectrum magnitude, ARTA magnitude/phase, harmonic distortion, group delay, burst decay and sonogram.
- Updated the source-image inventory and directory README to describe repository availability rather than pending archival.
- Reconciled the FT17H overview and parameter record so source-image recovery is no longer described as outstanding.

### Evidence boundaries

- The seven JPGs are original published chart representations, not native ARTA/LIMP numerical acquisition files.
- Existing CSVs remain chart-derived digitisation outputs; no new trace digitisation or quantitative extraction was performed in this work.
- The three additional `tp` images were datasheet crops (driver photograph, T/S graph/parameters, crossover/dimensions) and were excluded because no current record references them.
- The duplicate distortion JPG was not committed because it was byte-identical to the retained image.
- No physical FT17H measurement, calibration claim, fitted model, crossover conclusion or design decision was introduced.

### Continuity

Audit existing digitisations against the now-embedded source images where useful, retaining the current distinction between image inspection, digitised observations and accepted quantitative data. Continue to seek native numerical exports without treating their absence from the article page as proof that the original data no longer exists.

## 2026-12-10 — Agent ingress, FT17H reconstruction strategy and capability discovery integrated

- Merged PR #58, establishing the expanded repository agent-ingress/continuation guidance and the FT17H CAD reconstruction workspace. Recorded the user's revolved-profile macro as a workflow experiment with limited FreeCAD shape-validity observations, not as the adopted reconstruction method.
- Added the evidence-led, component-oriented FT17H modelling strategy. The constrained mounting flange is the proposed first implementation target; horn/cage construction and internal geometry remain unresolved. No new component-oriented CAD implementation, physical measurement or disassembly was performed.
- Merged PR #60, adding the provisional external capability/affordance discovery catalogue and its first FreeCAD Scripts source record. Resolved its README overlap with the newly merged #58 contribution while retaining both navigation changes and preserving the separate role of the general resources index.
- Merged PR #56, adding flat configuration-level geometry composition over the parameterised geometry model. The model uses peer component and relationship collections and preserves unresolved relations; it does not introduce a scene graph, CAD, BEM or a selected physical design.
- PR #56 validation on head 3f754857ed286d43567d00e5982eade4b04c6bd1 reported 66 unit tests passed, Python byte-compilation passed and existing example JSON validation passed. The branch was cleanly mergeable against the updated main when integrated.
- Squash merge commits: #58 `8204f04e7fd1c0263f7fe85d27e244b7b2131e5f`; #60 `489120012d0a9477e0608bd8367b79a732289afa`; #56 `cd938f3f6ccfa6f26466244e69b888899bf455cb`.

### Resume from

- Continue the FT17H reconstruction from the drawing/evidence review and constrained mounting-flange model; do not begin with the unresolved horn/cage or internal passage.
- Exercise the configuration composition model against additional configuration cases only where they expose a concrete invariant or missing relationship; do not prematurely harden its vocabulary.
- Reconcile the outstanding #46 Beta-12LTA source-record and #48 exploratory-sweep branches separately, preserving their source and workflow histories rather than resolving conflicts by wholesale side selection.

## 2026-12-10 — Beta-12LTA source record integrated

- Integrated the separate-source Beta-12LTA record from PR #46 after reconciling its older shared-file changes with the current project state.
- Preserved the Eminence American Standard Series datasheet and the 2008 diyAudio two-unit average as independent preliminary parameter projections; their discrepancies are recorded without attributing a cause or assuming unit/revision identity.
- Integrated the bounded derivation comparison: forum Cms conditionally derived from Vas/Sd under declared medium assumptions, Mms derived from Fs/Cms, Rms derived for both sets, and Qes-implied Bl retained as a consistency diagnostic.
- Preserved the shared (Z_e=R_e) low-frequency LEM approximation and the deliberate omission of Le from both Beta comparisons. No datasheet Le is silently imported into the forum projection.
- No physical-unit measurement, complete frequency-dependent forum model, OB-1 radiation-load coupling, alignment, crossover or design decision was introduced.

### Resume from

Use the datasheet and forum-average projections separately for bounded exploratory modelling. If frequency-dependent electrical response is required for the forum projection, obtain an independently supported Le or define a named hybrid sensitivity scenario. Compare both published projections with future per-unit measurements without overwriting either source.

## 2026-12-10 — Three-driver exploratory sweep integrated

- Integrated PR #48 after reconciling its old branch with current main. Preserved the workflow, script and documentation as a distinct preliminary exploratory model.
- The sweep carries the Alpha-15A catalogue free-air LEM, the separate Beta-12LTA datasheet and forum-average reduced LEM projections, and the FT17H manufacturer range plus third-party LIMP impedance digitisation. The Beta projections use a common explicit (Z_e=R_e) approximation; the forum (L_e) remains unknown.
- The 301-point logarithmic 20 Hz–50 kHz sweep uses an ideal 1 V transfer-function normalisation and records complex electrical impedance, velocity, displacement and volume velocity, plus FT17H impedance interpolation and source/provisional range flags.
- Corrected relative documentation links and added the preliminary Beta source record to the workflow path filters.
- On the reconciled head, GitHub Actions completed successfully: the pinned acoustic image built, the sweep ran, and the CSV/JSON outputs were retained as artifacts. The parameterised-baffle model tests also passed.
- The sweep remains a preliminary free-air LEM/source-range comparison, not a predictive three-way acoustic model. No baffle transfer, OB-1 radiation feedback, coherent acoustic summation, crossover, room/floor model, physical-unit measurement or design decision was introduced.

### Resume from

Use the retained run artifacts to inspect the numerical outputs and check that their provenance and qualifications remain clear. Any extension to acoustic summation requires separately grounded driver phase/time references, driver geometry, baffle/environment transfer and physical measurement correspondence. Do not reinterpret source-range intersections as crossover recommendations.


## 2026-12-10 — FT17H source review and constrained flange macro

### Work undertaken

- Recovered and inspected the original `fostex_FT17H.png` dimension drawing from the user's Library (1385 × 583 px). The source image remains in the Library and is not copied into the repository.
- Reconfirmed the drawing-stated flange plan: Ø87 mm outer diameter; four Ø4.5 mm holes; Ø76 mm pitch circle.
- Calculated the diagonal hole centres as (±26.8700577, ±26.8700577) mm from the PCD and visible 45° phase.
- Retained the flange-front-face datum at Z=0, with positive Z rearwards.
- Kept the 3.0 mm flange thickness as a raster-derived provisional Pad length, not a drawing dimension.
- Authored `build_ft17h_mounting_flange.FCMacro` using a native Sketcher profile and PartDesign Pad. The sketch contains the outer boundary, a construction PCD and four outer hole circles with dimensional constraints.
- Excluded the three inner fixing features, horn/cage, rear housing and internal mechanism from this first flange model.
- Audited the live `main` tree and found the CAD workspace introduced by merged PR #58 absent. Restored the 21 original CAD methodology, FT17H reconstruction and image-registration artifacts from the exact PR #58 merge tree on the new investigation branch.

### Validation boundaries

- The macro has not yet been executed in FreeCAD 1.1.3.
- No Sketcher solver result, Pad recompute, shape validity, topology, save/reopen persistence or drawing overlay is claimed.
- No physical flange thickness measurement or physical conformance result is claimed.
- The spreadsheet and object metadata in the macro preserve evidence status; they do not make the raster-derived thickness dimensioned.

### Resume from

Run the new flange macro in FreeCAD 1.1.3. Inspect full constraint status, Pad validity, one-solid topology, hole positions, bounding box and analytical volume comparison. Save to an explicit path, close/reopen, then compare the front orthographic projection with the original drawing. Record CAD validity and reconstruction correspondence separately.


## 2026-12-10 — FT17H image evidence and placeholder-led reconstruction

- Reconciled the original technical drawing with the oblique assembled photograph `fostex_ft17h-ldsound.ru-1.jpg` and isolated phase-plug photograph `fostex_ft17h-phase-plug.jpg` (both remain in the user's Library, not Git).
- Recorded the distinction between the Ø44 mm ID / Ø65 mm OD aluminium cover, the raised horn-mouth rim, the recessed acoustic passage and the phase-plug assembly. The horn-mouth rim is proud of the cover; the cover ID is not established as the acoustic mouth.
- Recorded the user's 11.5 mm combined cover/flange axial stack and a provisional drawing-scale flange estimate near 4 mm. The 3.0 mm macro Pad is not changed until the cover bevel and axial measurement datums are reconciled.
- Preserved the user-observed cylindrical counterbores and non-tapered screw heads as separate from drawing-defined Ø4.5 mm through holes. Counterbore diameter/depth remain unresolved.
- Corrected the status of earlier raster estimates: Ø16.8 mm phase-plug boundary, Ø19.2 mm throat boundary and Ø43 mm apparent mouth are not accepted dimensions. The latter may be the cover's Ø44 mm ID. The ~11.8 mm circular-tractrix depth is conditional on unconfirmed boundaries; the area-equivalent-annulus result is not a valid horn-depth estimate.
- Formalised the placeholder principle: represent supported features with editable provisional parameters rather than omit them; preserve provenance, uncertainty and dependencies; propagate status; use unresolved parameters to generate a measurement list.
- Recorded the separate phase-plug bullet, three supports and carrier/ring as component features for the next parametric FreeCAD implementation.
- User has executed the constrained flange macro in FreeCAD 1.1.3; reported sketch constraint, Pad validity, one-solid topology and analytical volume agreement are recorded in the investigation history. This is limited CAD validity, not physical conformance.
- Added the [image-evidence and placeholder-led continuation trace](docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-10-image-evidence-and-placeholder-modelling.md) and updated the investigation state, model-input inventory, measurement plan and driver record.

### Resume from

Create the phase-plug assembly as a separate parametric FreeCAD component: bullet, three supports and carrier/ring must remain separately identifiable. Start with explicitly provisional editable dimensions where required to instantiate geometry; do not present scaffold values as measurements. Place it provisionally relative to an independently represented horn throat, then derive the annular passage. Keep the stock horn-wall profile unresolved and compare a tractrix candidate only as an alternative. The next deliverable should include a measurement register generated from the unresolved model parameters. Do not alter the flange Pad thickness until the 11.5 mm stack and cover/bevel axial datums are reconciled.


### Phase-plug placeholder implementation authored

- Added `build_ft17h_phase_plug_placeholders.FCMacro`, creating separate PartDesign Bodies for the bullet, three-support spider and carrier/ring.
- Added evidence properties and a spreadsheet parameter register. The macro constants drive the generated features; spreadsheet cells are annotations, not live expressions.
- Numeric geometry defaults are explicitly labelled **model scaffold only**, not measured or image-estimated physical dimensions. The macro is authored but has not been executed in FreeCAD 1.1.3.
- Added [phase-plug placeholder model record](docs/cad/drivers/fostex-ft17h/phase-plug-placeholder-model.md), linked it from the FT17H driver record, and updated investigation state and continuation trace.

### Resume from

Execute `build_ft17h_phase_plug_placeholders.FCMacro` in FreeCAD 1.1.3. Inspect the bullet Revolution, support Pad, carrier Pad, evidence properties and spreadsheet; check shape validity and one-solid topology per Body. Save to an explicit path and perform a close/reopen check. Then compare component topology and relative proportions with the isolated phase-plug and installed photographs. Do not interpret the scaffold dimensions as physical estimates; replace them only after defensible image registration or physical measurement.


### Phase-plug macro executed — first approximation

- User reports that `build_ft17h_phase_plug_placeholders.FCMacro` runs successfully and generates a good first approximation of the phase plug, supporting ring and arms.
- This validates the usefulness of the initial component decomposition and placeholder scaffold as a geometric starting point.
- It does not validate the numeric scaffold defaults as physical dimensions; those remain explicitly scaffold-only.
- Updated the phase-plug model record, investigation state, PROJECT-STATE and continuation trace with the execution feedback.

### Resume from

Compare the generated phase-plug assembly visually against `fostex_ft17h-phase-plug.jpg` and the installed-unit photograph. Capture a front and axonometric view. Identify specific differences in bullet contour, support geometry and carrier ring; refine only the relevant parameters, upgrading status only where image registration or physical measurement supports it. After that, position the phase plug relative to an independently reconstructed throat and derive the annular passage.


### 2026-12-10 — FT17H drive-unit registration

- Recorded the user-identified correspondence between the three fixing holes on the bare drive with phase plug and the three hidden front-case fixing locations.
- Recorded the companion bare-drive-without-phase-plug photograph as evidence for the dome/carrier registration indentation and nominal 16 mm voice-coil gap.
- Added a reference-only FreeCAD registration macro and specification. The prior ~7.1 mm inner pattern radius remains image-derived; the 16 mm reference requires explicit pixel-edge selection; indentation and drive-unit envelope diameters remain unresolved.
- Updated the phase-plug model record, investigation state, measurement plan, driver index and continuation trace.
- Macro execution, image-coordinate digitisation, local-scale calculation and three-hole registration residual assessment remain pending.


- User executed the drive-unit registration macro successfully in FreeCAD; reported two concentric dotted circles and three equally spaced fixing markers. Source defines three concentric construction circles (Ø16 mm nominal reference, Ø22 mm indentation scaffold, Ø50 mm envelope scaffold), so the difference in visible-circle count remains to be checked. No image calibration or physical dimensions are validated by this execution.


## 2026-12-11 — FT17H component-oriented assembly

- Retrieved and inspected the original orthogonal technical drawing and existing phase-plug photographs; treated front and side views as complementary constraints.
- Added `build_ft17h_component_assembly.FCMacro` to PR #62. It creates separate flange and aluminium-cover PartDesign solids, external front-case/rear-housing surfaces, phase-plug bullet/support/carrier objects, and distinct references for the central three-feature pattern (~7.1 mm radius), driver-to-horn screw pattern (~24.7 mm radius) and horn-mouth rim.
- Corrected the cover interpretation: Ø65 OD, Ø41.5 ID, 7.1 mm axial section height; 0.8 mm is the upper bevel's axial height. The 1.3 mm radial run and 1.3 mm top-land width are provisional raster readings. Removed the rejected trapezoidal cover macro.
- Recorded the Ø41.5 mm flange aperture as a provisional interface assumption, not a separate drawing callout. Kept unestablished wall thickness, horn passage, dome and motor internals out of the model.
- Preserved the 0.3 mm closure discrepancy between the drawing-stated 49.5 mm overall depth and current provisional axial stations (49.2 mm); did not force closure by changing a stated dimension.
- Python syntax checked outside FreeCAD. FreeCAD 1.1.3 execution and geometric comparison remain pending. PR #62 remains draft pending user execution and drawing-overlay inspection.


## 2026-12-14 — FT17H terminal carrier outline and male spade geometry refinement

- Re-inspected the Library terminal photograph, engineering drawing and current assembly screenshot. The photograph is low-resolution (176 × 78 pixels) and supports qualitative topology only: a shaped carrier with a central terminal-edge relief, two separate terminal attachments and a central retaining screw.
- Retained the user-confirmed 180° in-plane carrier rotation so the PCB, tabs, rivets and retaining-screw reference turn together and the tabs face outward. Added a provisional rounded carrier outline with a central terminal-facing relief (8.5 × 1.4 mm, 0.35 mm corner radius); these are image-derived construction placeholders, not calibrated dimensions.
- Made the male flat quick-connect spade-tab construction more explicit: 4 mm riveted land, tapered shoulder, constant-width 3 mm blade, 45° side bend, 35° outward top splay, editable shoulder/tip parameters, and separate provisional rivet shank/head geometry. The 3 mm and 4 mm widths and bend/splay angles retain user-confirmed status; sheet gauge, stamped contour, rivet dimensions and mating receptacle fit remain provisional/unresolved.
- The first BRep notch test used a point-in-solid predicate and failed to detect the expected relief. Replaced it with a probe-solid common-volume test; exact-head CI is still pending.
- The prior exact-head CI run #49281765381 passed for source head c7748c7add2a5631e17f81fa44f4734e67521723 and its artifact recorded the 0.8 mm planar horn-mouth annulus and 1.0 mm projection beyond the cover rear/underside face. The user's latest observation says these are not visibly apparent. The intended cover face for the 1 mm projection remains ambiguous; do not move axial geometry until the visible datum is confirmed. The 50.4 mm assembled mouth-to-rear-case distance versus 49.5 mm drawing datum (0.9 mm discrepancy) remains unresolved.
- Current branch source/test head at the time of this record: 719e5d42de28e905046a41886d637f7532867e1f. Exact-head workflows #49284859214 and #49284849202 were in progress; no pass is claimed. PR #64 remains open, draft and unmerged.
- Added the [terminal carrier outline and male spade geometry continuation record](docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-14-terminal-carrier-outline-and-spade-geometry.md) and updated the continuation index and component inventory.

### Resume from

Inspect exact-head Devuan Freia / FreeCAD 1.1.3 CI and the BRep notch/rivet/tab checks. Then confirm which aluminium-cover face defines the 1 mm horn projection, preferably from a current side-elevation FreeCAD screenshot. Only then change horn/cover axial placement; preserve the 49.5 mm drawing datum and document any conflict.


### Follow-on validation and display refinement

- The terminal-facing PCB relief's BRep common-volume probe passed in the pinned FreeCAD smoke run; the same run then exposed an unbound rivet-head parameter in the builder. Bound the resolved head diameter/height before construction in commit `d447fbcdb0adfcf1ca119d2e7f93b57399128072`.
- The existing 0.8 mm horn-mouth annular BRep face was previously verified by exact-head CI. Added a contrasting GUI face colour to make that real planar land more legible without changing geometry in commit `d5f8514dabfbcfb8fb48854433c679b025305c57`.
- Latest exact-source run #49285327422 for `d5f8514dabfbcfb8fb48854433c679b025305c57` was in progress at the last poll; no green result is claimed.
- The user's report that the 1 mm horn/cover difference is not visible remains unresolved. The current 1 mm parameter is measured from the cover rear/underside face; confirm whether the intended reference is that face or the opposite visible face before changing horn placement. Preserve the 49.5 mm drawing datum and the existing 0.9 mm discrepancy.


### PCB/terminal rotation defect identified and corrected

- The pinned FreeCAD BRep test found the central PCB relief still on the wrong edge at source head `d447fbcdb0adfcf1ca119d2e7f93b57399128072`. The probe volume was 4.368 mm³, demonstrating that the 180° transformation had not reached the shape.
- Root cause: the builder called `TopoShape.rotate()` without consuming its returned shape. Added a compatibility helper that accepts either a returned transformed shape or an in-place mutation, and applied it to the PCB, attachment lands, blades, fused tabs and rivets.
- Correction: `4146a9be9cd008d1cc889b31d051536ed422798d`. Exact-head push workflow #49285601914 was in progress at the last poll; no pass is claimed.
- Updated the [terminal carrier continuation record](docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-14-terminal-carrier-outline-and-spade-geometry.md) and continuation index. The 1 mm horn projection face datum remains to be confirmed.

## 2026-12-17 — Debian-default CI runtime validation follow-up

- Exact-head Debian-default PR run #49951273363 successfully pulled and started the pinned GHCR image and reported FreeCAD 1.1.3+dfsg-3. The pure-Python suite passed (59 tests, 2 subtests); motor, aluminium-cover and horn/phase-plug smoke tests passed. The top-level assembly smoke script also reported PASS, including its save/reopen stage.
- The job failed only in the workflow's post-smoke JSON assertion: the assertion referenced a retired report key. The current report exports the historical discrepancy as `superseded_user_confirmed_vs_drawing_protrusion_difference_mm`. Corrected the workflow to use that exact schema key in commit e58ef313405211f376dba54fcc530c1822802810; no geometry or report semantics changed.
- Fresh exact-head Debian validation is pending, including the report-only cover-interface BRep diagnostic. Devuan manual-dispatch validation is still outstanding. See [Debian-default CI runtime continuation](docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-17-ci-runtime-migration.md).

## 2026-12-17 — Debian-default FreeCAD CI exact-head validation passed

- PR #64 exact-head run [#49951532720](https://github.com/incus-skills/open-baffle-lab/actions/runs/49951532720) passed every step on Debian Testing / FreeCAD 1.1.3+dfsg-3, including 59 pure-Python tests, motor/cover/horn smoke tests, top-level assembly, report-only cover-interface diagnostic and artifact upload.
- Downloaded and inspected artifact #17069087664 (SHA-256 `8289af63fd9372d1068de564e0e5016bd4c87ca83e6ab733486d152eee4b634d`). Assembly report records 26 objects/26 persisted members, 23 solid-bearing objects, 19 exploded moves, successful detail switching and assembled/exploded save-reopen restoration. The drawing-governed 49.5 mm horn-mouth-to-rear-case distance has zero residual and implies 0.1 mm mouth projection.
- Cover diagnostic BReps and save/reopen are valid, but measured common volumes between production cover, envelope and candidate profiles are diagnostic intersections only. No fit/collision acceptance criteria exist; cap closure and intended bond/mating faces remain unresolved. 0.5 mm wall remains provisional. No production geometry changed.
- PR #64 remains open/draft, stacked on the front-case scaffold base; compare shows 764 commits ahead / 0 behind. Devuan alternative was not manually dispatched because no workflow-dispatch action is available through the connected GitHub interface. Local GUI/Neko inspection remains outstanding.
- Next bounded action: resolve drawing-defined cover mating/bond surfaces and cap topology before production geometry changes. See [CI runtime migration continuation](docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-17-ci-runtime-migration.md).


## 2026-12-17 — FT17H cover annular closure and interface evidence

- Re-inspected the aluminium-cover builder and the source drawing. The current builder already closes its revolved section at the inner radius with a 0.5 mm axial return. This is existing CAD topology, not evidence that the physical part has a 0.5 mm wall or that the underside bond face is correct.
- The full-cap diagnostic candidate duplicates the production builder's section/offset/closure algorithm; matching BRep volume (~1976.181 mm³) proves implementation parity only, not independent drawing conformance. The thin-wall strip remains an incomplete diagnostic candidate.
- Latest successful Debian artifact #17070370871 from run #49952125947 reports ~14.220 mm³ cover/horn-passage common volume and zero cover/flange common volume with near-zero separation. These are geometric relations only; no interface acceptance criteria exist.
- Updated report-only diagnostic in 8046c21beb3516046395293e4ee6f9c63bac10a3 to record the builder's inner closure and disclose candidate dependence. Updated aluminium-cover-section.md in 9974d11be1d8a26aaa82899d09deb92ce16d91b3. No production builder or geometry changed. Consulted Skillselion FreeCAD Scripts skill plus geometry/shapes and scripting-fundamentals references.
- Exact-head Debian run #49952836894 is pending at container initialization. Devuan manual dispatch and local FreeCAD GUI/Neko inspection remain unavailable.
- Next: verify #49952836894 and inspect its report/artifact. Then seek source/physical evidence for the actual underside bond face and horn interface rather than inventing closure geometry. See the CI runtime migration continuation.

## 2026-12-17 — Cover annular closure diagnostic clarification passed

- Exact-head Debian run [#49952836894](https://github.com/incus-skills/open-baffle-lab/actions/runs/49952836894) passed after diagnostic-only clarification commit 8046c21beb3516046395293e4ee6f9c63bac10a3. All geometry and report steps plus artifact upload passed.
- Artifact #17069109422 (digest sha256:bb27cdbd212e07bdb19ce2b1b1f0cddfeaecce00c56bac9ad97351d25a63a73c) inspected; save/reopen passed. It explicitly records the builder's inner annular closure at radius 20.75 mm, Z=-0.5 to 0, with 0.5 mm still provisional, and marks the full-cap candidate as not independent.
- Cover/horn passage common volume remains ~14.220 mm³; cover/flange common volume is zero with near-zero distance. Neither relationship has an accepted physical interface criterion. No production geometry changed.
- Current branch head before this final record update: 109159477e97d60580ce596fff26866c0e5a0ed2. PR #64 remains open/draft, stacked 772 commits ahead / 0 behind its scaffold base. Devuan manual dispatch and local FreeCAD GUI/Neko inspection remain outstanding.
- Next action is evidence-gated: obtain a dimensioned/physical source for the cover underside and horn mating/bond surfaces before changing the production builder. See the 2026-12-17 CI runtime migration continuation.

## 2026-12-17 — FT17H aluminium-cover teardown-photo evidence

- Inspected the original Library drawing `fostex_FT17H.png` and teardown photos `fostex_ft17h-ldsound.ru-3.jpg`, `fostex_ft17h-ldsound.ru-4.jpg` and `fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg` at native resolution; exact SHA-256 values and source roles are recorded in the new continuation.
- Direct observation: a separate bright annular metal component is shown loose in the teardown views and installed around the central horn opening in an assembled view. With it removed, three internal fixing positions are exposed, distinct from the four outer flange fasteners. This supports the cover's separate physical identity and broad role over the internal fixing region.
- The images do not expose a calibrated edge-on or underside section. They do not establish the seat, attachment method, sheet-versus-machined construction, wall thickness or underside topology. No pixel-derived dimensions were promoted. The 0.5 mm cover return remains provisional.
- Corrected two stale documentation statements that still described the former 1.0 mm horn projection as active. The component inventory and assembly architecture now state the operator-approved 49.5 mm horn-mouth-to-rear-case datum and 0.1 mm calculated projection; 1.0 mm remains superseded history only.
- Updated `aluminium-cover-section.md`, `freecad/assembly/component-inventory.md` and `freecad/assembly/README.md`; added continuation `2026-12-17-cover-teardown-photo-evidence.md`. No production builder, parameter, test or geometry changed.
- Exact pre-documentation head `fc8b6d3250a9f1580a83fc58ace356934eea0434` passed Debian Testing / FreeCAD 1.1.3+dfsg-3 run [#49953108866](https://github.com/incus-skills/open-baffle-lab/actions/runs/49953108866). Artifact #17068794387 (digest sha256:f12556ea8976a2f97f84ead6cc70af7ae1f8a4987e015b15035cac61c7c1b58e) was downloaded and inspected; component/assembly/cover reports passed save/reopen and assembled/exploded persistence checks. Cover/horn BRep common volume remains ~14.220 mm³ and is not accepted as a physical bond/fit result.
- PR #64 was open/draft, 775 commits ahead and 0 behind its scaffold base at the inspected head. No local GUI/Neko observation or Devuan manual-dispatch result is claimed.
- Next: validate the final documentation head, then seek an edge-on/underside photograph, manufacturer section or physical measurement of the loose annulus and seat before any cover-builder change.

## 2026-12-17 — Cover teardown evidence exact-head validation passed

- Exact documentation head `eaf84727c5f068e6d6bad709e0d56dfdf8cb820a` passed Debian Testing / FreeCAD 1.1.3+dfsg-3 run [#49965736200](https://github.com/incus-skills/open-baffle-lab/actions/runs/49965736200). Every job step passed.
- Artifact #17075794057 (sha256:21cf778993941bd5ba8f6bde4a72fd538dbf73b77b12d26ce9e3b14b538bb6ce) downloaded and inspected. Motor, cover, horn/phase-plug, assembly and cover-interface reports passed; save/reopen passed. The assembly confirms 49.5 mm horn-mouth-to-rear-case distance, 0.1 mm calculated projection, 19 exploded moves and exploded restoration persistence.
- Six documentation-only commits followed code-validation head fc8b6d3250a9f1580a83fc58ace356934eea0434. No builder, test, workflow or geometry source changed. The detailed commit identities and artifact evidence are in `2026-12-17-cover-teardown-photo-evidence.md`.
- PR #64 remains open/draft and stacked; no merge. Local GUI/Neko and Devuan manual dispatch remain unverified.
- Next: obtain underside/edge-on or physical evidence of the annular cover and seat before changing its builder.


## 2026-12-18 — Cone-recessed motor fastener interface

- Implemented the user-confirmed ownership boundary: axial cylindrical head counterbores in the front-case cone; blind threaded-pilot representations in the motor front plate; rearward (+Z) screw shanks entering those receivers.
- The flange builder consumes the motor builder's screw centres and provisional head dimensions. The motor builder no longer cuts screw-head counterbores. The driver derives screw placement and under-head length from the cone-surface station, motor-front placement and pilot engagement depth.
- Current calculated cone-surface station at the 24.7 mm screw radius is approximately -4.9787 mm in the flange-local datum. Current provisional thread-pilot inputs are Ø2.05 mm × 2.5 mm engagement; installed under-head length calculates to approximately 16.48 mm at the current motor-front datum. These are construction candidates, not confirmed hardware dimensions or validated material engagement.
- Added source tests and a dated continuation trace. Exact-head Debian Testing / FreeCAD 1.1.3 validation and the full-assembly BRep report remain required. Aluminium-cover clearance has not yet been accepted; inspect the report for cover/head interference before treating the stack as fit-validated.
- PR #64 remains open and unmerged. No local GUI/Neko validation is claimed.

See `docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-18-cone-recessed-motor-fastener-interface.md`.
