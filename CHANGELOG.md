# Changelog

Durable changes to project artefacts and technical state. Session-by-session activity belongs in `PROGRESS.md`.

## 2026-12-01

- Initial repository structure and project continuity documents established.
- Recorded the three-way Alpha-15A / Beta-12LTA / FT17H concept and staged amplification intent.
- Recorded ribbon-tweeter fabrication as a contingency research branch originating from the anticipated Beta-12LTA/FT17H integration challenge; broader parametric motor work remains exploratory.
- Structured `docs/resources.md` as an external-resource index with provenance, verification and redistribution cautions; linked it from the README.
- Adopted the pinned Diagram Policy revision 2.2 for repository diagrams in `AGENTS.md`.
- Selected one continuous baffle carrying all three drivers as the initial modelling arrangement; documented flat-baffle and slot-loaded bass comparison cases, with separate baffles and an Alpha-15A H-frame deferred.
- Added `docs/design/initial-model-baseline.md` to define the first modelling sequence, required outputs and unresolved parameters.
- Flagged the mismatch between historical Alpha-15A slot-loading calculations (Sd ≈ 600 cm², Xmax ≈ 5 mm) and the repository parameter note (Sd = 856 cm², Xmax = 3.8 mm); historical slot-area recommendations are not accepted as model inputs.
- Added a documentation-based ElectroacouPy BEM suitability assessment and explicit validation gates for open-baffle two-sided radiation, finite-thickness edges, phase-coherent multi-driver summation and slot/cavity coupling.
- Recorded Martin J. King's 20 in × 38 in Alpha-15A open-baffle geometry as a published reference case, explicitly not as the selected three-way dimensions or driver layout.
- Added `docs/interface-contracts-and-subsidiarity.md` to preserve the provisional cross-terrain methodological finding, relational acoustic interface abstraction, subsidiarity of compensation and TLR/RSR questions.
- Updated `PROJECT-STATE.md`, `PROGRESS.md` and README navigation to make the new synthesis and re-entry point discoverable.
- Clarified that the Beta-12LTA availability change is an illustrative perturbation for exposing the segmentation strategy, not the organising replacement-driver task; recorded the broader goal of a structured environment for successive, comparable model projections and interface investigation.

- Added a provisional investigative-sufficiency note distinguishing comparison, reconstructive and investigative sufficiency; clarified that bounded comparison is not exhaustive investigation and that sufficiency is purpose-dependent and revisable.
- Added a bounded acoustic solver-validation case separating analytical radiator validation from finite open-baffle dipole validation; updated the ElectroacouPy assessment with current documentation findings and linked the engineering re-entry.

## 2026-12-02

- Added a CPU-first Python 3.12 acoustic simulation container definition with ElectroacouPy, Bempp-cl, NumPy, SciPy, Numba, meshio and Gmsh.
- Added an environment smoke test covering package imports and Gmsh MSH 2.2 mesh generation/readback through meshio; this is not a BEM calibration or open-baffle validation.
- Added a GitHub Actions workflow that builds and tests the image on relevant pull requests, uses BuildKit layer caching, retains the resolved package manifest, and publishes commit-tagged and `latest` Docker Hub images from pushes to `main`.
- Documented the distinction between direct dependency pins and the still-pending hash-complete transitive lock; each built image records its resolved package set and should be referenced by immutable digest for subsequent simulation runs.
- Revised the registry arrangement: GHCR is now the canonical registry, published from `main` using the workflow's `GITHUB_TOKEN`; Docker Hub is an optional manually triggered mirror for a concrete distribution need.
- Replaced the graphics-enabled PyPI Gmsh wheel with the pinned Linux no-X wheel from Gmsh's official development package index. The selected no-X index currently supplies a Gmsh 5.0.0 development snapshot.
- Corrected the no-X Gmsh pin after the first hosted build showed that the previously selected 25 November snapshot was no longer listed; updated to the 2 December snapshot.
- The next hosted smoke test showed that Gmsh's no-X package was loading, but importing ElectroacouPy failed because its top-level initialisation imports `tkinter` and the image lacked `libtk8.6.so`. This is an ElectroacouPy import-time dependency, not a Gmsh dependency.
- Restored Debian's minimal `libtk8.6` runtime package to satisfy that import path and its apt-managed shared-library dependencies. The Gmsh no-X wheel remains in use; no display server, OpenGL stack or FLTK runtime is intentionally added.


## 2026-12-02 — OB-1 geometry fixture

- Added an executable finite-baffle mesh/API fixture with distinct front/rear diaphragm and stationary baffle physical groups and finite outer perimeter.
- Excluded the internal cylindrical piston/baffle interface from the exported exterior acoustic boundary; welded coincident diaphragm/baffle seam nodes.
- Added closed two-manifold edge-incidence and orientation checks before the generated-mesh normal-sign audit for common global diaphragm motion. The fixture remains an idealised geometry/API case, not an acoustic validation or a selected construction geometry.


## 2026-12-02 — OB-1 BEM import fixture

- Added a controlled ElectroAcouPy/Bempp import and source-space audit for the closed OB-1 MSH 2.2 fixture. It checks physical-group preservation, imported normal orientation, diaphragm source-space membership and direction-projection coefficients without executing a BEM solve.
- Extended the existing OB-1 CI workflow to run the import audit and retain its JSON artifact. This is an API/source-convention gate only; it does not claim pressure-field or acoustic validation.


## 2026-12-02 — OB-1 pressure-field diagnostic

- Added a one-frequency prescribed-velocity exterior BEM solve for the idealised finite-baffle piston fixture.
- Added complex front/rear mirrored-point samples, individual source contributions, source-summation checks and reflection-antisymmetry diagnostics.
- Extended the existing OB-1 CI workflow to execute the solve and retain its outputs. No acoustic acceptance threshold or design conclusion is introduced.


## 2026-12-02 — OB-1 GMRES convergence diagnostics

- Extended the pressure-field runner to retain the GMRES convergence status and callback residual diagnostics for each diaphragm source solve.
- Added a controlled comparison between requested tolerances of 1e-5 and 1e-6 on the same mesh and observation set. The comparison reports complex field differences without adopting an acceptance threshold.


## 2026-12-02 — OB-1 mesh-resolution sensitivity diagnostic

- Added a second geometry fixture at a 20 mm target mesh size while retaining the 25 mm target mesh as baseline.
- Extended the pressure result record with mesh target size and physical-group triangle counts.
- Added a controlled complex-field comparison across mesh resolutions and extended CI to audit/import both meshes, solve the same pressure case and retain the comparison artifacts.
- No numerical acceptance threshold, convergence claim or design selection is introduced.


## 2026-12-02 — Record OB-1 two-resolution mesh-sensitivity observation

- Recorded the successful 25 mm / 20 mm mesh comparison, topology/import audits and GMRES convergence diagnostics in the OB-1 validation documentation.
- Recorded the observed complex-field difference (maximum 0.1623% relative; 0.03414 Pa absolute) and the front/rear diaphragm triangle-count mismatch in the finer fixture.
- Preserved the boundary that two resolutions provide sensitivity evidence only, not asymptotic convergence or absolute acoustic validation.


## 2026-12-02 — OB-1 third mesh-resolution sensitivity

- Added a 16 mm test-resolution fixture to the OB-1 hosted workflow, with geometry/topology, BEM import and pressure-field checks.
- Added comparisons against both the 25 mm baseline and adjacent 20 mm fixture to expose the observed field change over a third resolution.
- No convergence claim, numerical acceptance threshold or design selection is introduced.


## 2026-12-02 — OB-1 front/rear mesh correspondence diagnostic

- Added a coordinate-based audit of front/rear diaphragm vertex, edge and triangle correspondence, independent of Gmsh node IDs and triangle winding.
- Extended the hosted OB-1 workflow to retain correspondence reports for all three mesh resolutions.
- Recorded that equal front/rear triangle counts at 25 mm and 16 mm do not imply paired triangulations; no paired-mesh requirement or accuracy claim is introduced.


## 2026-12-02 — OB-1 paired diaphragm mesh experiment

- Added an experimental copied-surface geometry mode intended to produce corresponding front/rear diaphragm triangulations while retaining the existing independent-face fixture.
- Added an optional strict correspondence requirement and a same-target-size complex-field comparison mode.
- Extended the hosted workflow to audit, import and solve the paired fixture before comparing it with the independent-face baseline.
- No paired-mesh requirement, accuracy claim, numerical threshold or design selection is introduced.


## 2026-12-02 — OB-1 paired diaphragm triangulation result

- Confirmed that copying/translating the front diaphragm CAD surface and reversing rear element winding produces exactly corresponding front/rear vertex, edge and triangle sets for the 25 mm fixture.
- Confirmed the resulting exterior mesh remains closed and consistently oriented and imports with the expected physical groups and source-space normal signs.
- Compared independent-face and paired meshes at the same nominal resolution and controlled 200 Hz source/medium/solver/observation conditions. Maximum sampled relative complex-field difference was approximately 0.0285%.
- Recorded this as feasibility and weak sampled-field sensitivity only; no accuracy, convergence, superiority, threshold or general requirement is inferred.


## 2026-12-02 — OB-1 paired 20 mm comparison workflow

- Extended the OB-1 hosted workflow to generate and audit a paired diaphragm mesh at the existing 20 mm target size, import its BEM source spaces, run the prescribed-velocity pressure case and compare it with the independent-face 20 mm baseline.
- Retained the paired 20 mm geometry, import and pressure outputs in the workflow artifact.
- No solver model, physical geometry, numerical threshold or design selection changed.


### 2026-12-02 — OB-1 paired 20 mm workflow ordering correction

- Moved the paired 20 mm comparison sequence after generation of its independent-face 20 mm baseline, preventing a premature missing-result-file failure.
- Preserved the intended same-resolution comparison; no solver or physical-model changes.


## 2026-12-02 — OB-1 paired 20 mm triangulation comparison result

- Recorded the second same-target-size independent-versus-paired diaphragm comparison, including exact 520-triangle/287-vertex/806-edge correspondence per paired face, closed topology, physical-group/source-space import and successful GMRES statuses.
- Recorded actual total mesh counts (6,586 independent; 6,584 paired) and the independent fixture's 520/522 front/rear diaphragm element mismatch.
- Recorded maximum sampled complex-field difference of 0.000744 Pa and 0.003764% relative, compared with approximately 0.0285% at 25 mm.
- Preserved the interpretation boundary: two observations do not establish a resolution trend, accuracy, superiority or a general paired-mesh requirement. No numerical threshold or design choice was introduced.


## 2026-12-02 — OB-1 calibration observables and observation domain

- Added an analytical note identifying front/rear antisymmetry as an integrity property of the current reflection-symmetric free-field fixture, not a discriminator for symmetry-preserving in-plane baffle changes.
- Established absolute complex front-side pressure over frequency and angle as the working primary geometry-discrimination quantity; retained rear pressure and antisymmetry as integrity observations.
- Documented the exact existing 1 m mirrored observation-point construction and distinguished the current one-frequency diagnostic from a proposed frequency-domain observation grid.
- Recorded peak frequency as a conditional derived readout rather than assuming a unique maximum from c/(2D).
- Opened issue #29 for frequency-sweep implementation and a controlled candidate baffle-height perturbation. No solver, geometry, mesh or acceptance-threshold change was made.

## 2026-12-02 — OB-1 frequency-response implementation

- Added multi-frequency pressure extraction and per-frequency complex front/rear observations while preserving the single-frequency default.
- Added global-reference-scale antisymmetry monitoring alongside the existing local-normalised residual.
- Parameterised baffle height as an explicit geometry fixture input and added a controlled reference-versus-height-perturbation comparison utility.
- Added a separate CI smoke workflow for two frequencies on the reference and candidate reduced-height geometries. This is an implementation smoke test, not the full calibration sweep or a numerical discrimination result.

- Added full frequency-domain GMRES tolerance-sensitivity comparison for OB-1, retaining per-frequency/per-angle complex field differences, matching the geometry-comparison global normalisation, and verifying identical mesh content separately for both geometries.


## 2026-12-03 — OB-1 full-frequency mesh-resolution sensitivity

- Added a six-sweep matrix for reference and reduced-height OB-1 fixtures at 25/20/16 mm target mesh sizes, including geometry/topology, BEM import/source-space, normal and GMRES status checks.
- Added a dependency-free comparator retaining all 205 complex frequency/angle differences for each of six resolution-pair comparisons, with one common reference pressure scale.
- Recorded the first full-frequency mesh-resolution observations and their limits in the pressure-field README, project state and progress log. All 492 GMRES solves passed; the initial hosted comparator failure was an undeclared NumPy dependency, not a solver failure.
- Preserved the distinction between observed geometry-associated difference and complete geometry discrimination: same-target alternative mesh construction and other numerical/model variations remain unquantified. No convergence, error-bound, acceptance or design claim was adopted.


## 2026-12-03 — OB-1 full-frequency mesh-construction sensitivity

- Added and hosted the four-sweep independent-versus-paired diaphragm construction comparison for both OB-1 geometry fixtures at a fixed 25 mm target size.
- Retained topology, normal, correspondence, BEM import, source-solve and full complex-field comparison evidence; all 328 GMRES solves and both hosted comparison workflows passed.
- Recorded the small observed construction sensitivity and the stability of the reference-to-reduced geometry-difference field across independent/independent and paired/paired construction.
- Compared the geometry-associated difference pointwise against the measured resolution, construction and solver-tolerance variations. Preserved this as an observed margin, not an adopted 3:1 acceptance threshold or a total uncertainty bound.
- No baffle geometry, mesh resolution, mesh construction, solver threshold or design decision was selected.


## 2026-12-03 — Tier acoustic CI by validation purpose

- Kept the bounded two-frequency OB-1 geometry/source/import/field smoke test on relevant pull requests while narrowing its path filters to Python and environment inputs, so README-only edits do not start acoustic solves.
- Moved the full-frequency geometry probe, six-sweep mesh-resolution study, four-sweep mesh-construction study and extended geometry diagnostic to manual dispatch. Their full matrices and artifacts remain available on the selected investigation branch.
- Removed feature-branch push triggers from the full studies to prevent duplicate push and pull-request matrix execution; documented the distinction between smoke evidence and full investigative evidence.
- Kept the independent pulsating-sphere calibration pull-request workflow unchanged.


## 2026-12-03 — Merge OB-1 construction sensitivity and tier acoustic CI

- Merged the full-frequency independent-versus-paired mesh-construction comparison for both OB-1 geometry fixtures. The observed construction sensitivity and geometry-difference stability are recorded with the tested scope and limits.
- Adopted the tiered acoustic CI implementation: bounded OB-1 smoke validation on relevant pull requests, unchanged separate pulsating-sphere regression, and manual dispatch for full-frequency geometry, resolution, construction and extended geometry studies.
- No baffle geometry, mesh resolution, construction mode, numerical acceptance threshold or loudspeaker design decision was selected.


## 2026-12-03 — Alpha-15A driver-source model evidence basis

- Added a provenance-separated Alpha-15A source-model note distinguishing the manufacturer catalogue T/S projection, the incomplete DATS measurements reported for two units, and future measurements of the actual project driver(s).
- Recorded the unresolved sensitivity-definition discrepancy (97 dB catalogue average, 94.3 dB database figure and 92.5 dB pair measurement at 125 Hz) and retained the historical slot-note Sd/Xmax discrepancy without adopting slot dimensions.
- Documented a first linear free-air electromechanical formulation, the uniform-piston acoustic velocity mapping, derived parameter consistency checks and the limitations of one-way LEM-to-BEM coupling pending inspection of the pinned package.
- Updated project state, progress trace and the initial continuous-baffle baseline cross-reference. No physical driver measurement, simulation, baffle, loading, crossover or amplifier decision was made.

### Alpha-15A source-model diagnostic — 2026-12-03

- Executed the catalogue-nominal free-air LEM diagnostic with the pinned electroacPy 2025.7.1 package in the existing acoustic-environment CI workflow; independent-equation differences were at floating-point precision.
- Captured exact installed source hashes and verified the one-way LEM-to-BEM transfer path. The package's BEM radiation solution does not feed acoustic radiation impedance back into the LEM driver velocity.
- Recorded package-derived T/S consistency differences and the limitation that this remains a free-air small-signal source projection, not a physical-unit or fully coupled voltage-driven baffle model.


## 2026-12-03 — Initial measurement and model-correspondence methodology

- Added a provisional methodology connecting simulation projections to the physical driver, baffle/loading and assembled loudspeaker configurations they represent, and returning measured observations to subsequent model reconstruction.
- Distinguished calibration, characterisation and as-built conformance/system verification; documented prospective electrical impedance/T/S and acoustic measurement paths, correspondence records, evidence preservation and revisable method development.
- Recorded REW electrical measurements and OpenRefMic v2 acoustic measurements as intended future practice, not completed measurements or a fixed laboratory standard.
- Linked the methodology from the README and project state. No physical measurement, calibration claim, model validation or design decision was introduced.


## 2026-12-03 — Generalised radiation-impedance extraction

- Added a reusable P1 boundary-pressure integration helper with motion-shape weighting and triangle/Bempp normal-orientation checks.
- Added an analytical pulsating-sphere calibration at four frequencies; all solves converged, with a maximum relative complex-impedance difference of 0.7463% on one faceted mesh.
- Added the first OB-1 rigid-translation radiation-impedance extraction by summing the two source boundary-pressure fields and integrating groups 3/4 against n_z.
- Added free-air catalogue LEM baseline and explicitly uncorrected raw-Zrad direct-addition diagnostics, retaining complex velocity, displacement, Xmax ratio and scaled observation-point pressure.
- Added an opt-in manual 41-point 50–500 Hz radiation-impedance sweep while retaining two-frequency PR smoke CI.
- Recorded that catalogue Mms includes air load and that no reference convention has yet been established; direct addition is not a reconciled physical-driver prediction.
- Added the validation record and linked it from README, project state and the Alpha-15A source-model note. No physical measurement, finite-plate accuracy claim or design decision was introduced.


## 2026-12-03 — OB-1 full-frequency impedance characterisation and sensitivity workflow

- Recorded the completed 41-point 50–500 Hz OB-1 radiation-impedance sweep, including its 82 converged source solves and the frequency-dependent effective reactive-mass observation.
- Added an opt-in three-frequency impedance sensitivity workflow covering 25/20/16 mm mesh targets and a 1e-6 solver-tolerance comparison on the 25 mm mesh; the baseline is rerun within the same job.
- Added a comparison utility reporting complex impedance, real/imaginary differences and effective-reactive-mass changes without imposing an acceptance threshold.
- Updated the OB-1 validation record and project continuity state. The sensitivity workflow has not yet been executed; no numerical sensitivity result or physical-driver loading conclusion is claimed.

## 2026-12-03 — Complete OB-1 radiation-impedance sensitivity study

- Executed the PR #44 sensitivity workflow across three mesh resolutions and a tighter solver tolerance at three representative frequencies; all 24 source solves converged.
- Recorded the finite complex-impedance and effective-reactive-mass differences in the OB-1 validation record. No formal error bound, asymptotic convergence or absolute accuracy claim was made.

## 2026-12-03 — Driver-model parameterisation direction

- Added a driver-model and parameter-provenance note supporting idealised synthetic archetypes, real drivers with published data, and the currently specified drivers with explicitly provisional gaps.
- Distinguished driver electromechanical properties from environment-dependent radiation loading, including the need to represent the acoustic reference condition when coupling sourced driver parameters to a target baffle.
- Recorded parameter epistemic states and calculation-local execution dependencies; no global completeness gate, machine-readable schema, idealised values, new driver selection or coupled solver was introduced.
- Linked the note from the initial model baseline, measurement methodology, README and project state.


## 2026-12-03 — Dependency-aware driver parameter provenance

- Extended the driver-model note with dependency-graph derivations, run-specific provenance snapshots, stale-result/recomputation lineage and conservative output qualification propagation.
- Distinguished evidence origin, derivation, assumptions, uncertainty, execution, validation and predictive correspondence rather than imposing a single ordinal status.
- Recorded the initial sequencing around the currently specified physical drivers, while retaining support for idealised archetypes and other published real drivers.
- Updated project state and progress continuity. No dependency engine, run-report schema, physical measurement or design decision was introduced.


## 2026-12-04 — FT17H preliminary parameter evidence record

- Added a provenance-separated FT17H parameter and model-input inventory, linked to the existing impedance source record and pending chart capture register.
- Preserved unknown values as unknown; documented a separate provisional-scenario mechanism for calculations that genuinely require assumed inputs.
- Recorded chart-specific conditions and dependency/qualification boundaries for response, phase, distortion, group-delay and decay observations.
- No additional chart was digitised, no physical measurement or fitted model was added, and no design decision was made.


## 2026-12-04 — Fostex FT17H manufacturer source capture

- Added a primary-source record for Fostex FT17H specifications and the manufacturer's response/impedance graph, linked separately from the existing independent LIMP measurement record.
- Recorded current product-page/manual specifications and the April 2024 catalogue as distinct source editions, retaining the 30 W music-input and 10 W rated-input statements without reconciling their different rating descriptions.
- Updated the parameter inventory and project continuity state to distinguish sourced nominal values, a manufacturer graph not yet digitised, pending independent charts and unknown model inputs.
- No graph digitisation, physical measurement, fitted model or design decision was introduced.

## 2026-12-04 — Initial baffle placement and listening reference

- Added a provisional record of Beta-12LTA seated-ear-height reference, Alpha-15A floor-interaction objective, unresolved FT17H placement, listener-distance observation parameter and estimated listening-height interval.
- Recorded anticipated hardwood plywood stock dimensions as nominal information rather than hard constraints or final baffle dimensions/thickness.
- Separated loudspeaker, observation and environmental geometry; no final placement, baffle or room design was selected.

## 2026-12-04 — Intended baffle surface parameterisation

- Documented the target baffle mounting surface independently of physical construction: the flat continuous-baffle reference is the planar, zero-curvature case; curved profiles can define driver mounting locations and nominal local surface orientations.
- Distinguished continuous curved-baffle realisation from faceted separate panels approximating the same target, while retaining their different edge, seam, thickness, support and acoustic-interaction properties.
- Kept driver-axis orientation independently adjustable and left curve family, radius, segmentation and construction method unresolved.


## 2026-12-04 — Paired-microphone acoustic measurement possibilities

- Extended the measurement methodology and project state with candidate dual-microphone arrangements: near-field mode compensation, unit comparison/substitution, simultaneous spatial observations, multi-driver observations and curved/segmented-baffle listening-direction comparisons.
- Recorded the distinction between the Reinhold Lutz mode-compensation article and the related Struck–Temme reference it cites, together with implementation-specific correction and performance boundaries.
- Kept the second microphone, synchronous interface, compensation processing, calibration arrangements and any laboratory requirements unresolved. No hardware, measurement or validation was introduced.

## 2026-12-04 — Requirement fulfilment across project boundaries

- Documented that requirements may originate in one investigative context and be fulfilled wholly or partly by affordances provided by another project, configuration or combination of resources.
- Applied the distinction to the loudspeaker investigation and OpenRefMic v2 without making the microphone project responsible for the full loudspeaker measurement chain.
- Preserved the need to record supported and unsupported aspects, plus constraints and dependencies, without imposing a fixed project taxonomy or schema.


## 2026-12-04 — Alpha-15A motion observation and control possibilities

- Recorded Alpha-15A motion feedback as an additional non-sequential system-level projection, distinct from T-Bass loading/amplification and active crossover.
- Extended the measurement methodology with optional MEMS accelerometer-based mechanical observation, distinct from microphone-based acoustic observation and from closed-loop control.
- Preserved feasibility dependencies and unresolved sensor, acquisition, controller and driver-limit questions. No implementation, measurement, simulation, validation or performance claim was introduced.


## 2026-12-04 — Distinguish system characterisation, driver diagnostics and motion control

- Refined the Alpha-15A motion-observation possibility into three distinct purposes: routine system characterisation, occasional driver-level diagnostics and active motion feedback.
- Removed motion sensing from the proposed routine measurement regime. Paired-microphone mode compensation remains a candidate within acoustic system characterisation.
- Defined a technology-neutral diagnostic interface: compatible single-ended or balanced voltage output to an audio-interface line input, stated calibrated sensitivity, and a coupling method that does not materially perturb the observed motion. Piezoelectric, MEMS, capacitive and optical realisations remain open.
- Recorded the limits of motion-based crossover checks and driver screening: mechanical observations do not establish acoustic attenuation and do not replace conventional T/S characterisation.
- No sensor, mounting, acquisition hardware, controller, procedure or performance claim was selected or validated.


## 2026-12-04 — MFHIS application and recursive-generation orientation

- Added a provisional synthesis of MFHIS application within the open-baffle terrain, including recursive application to the project's own documentation and the relationship between terrain investigation and observation of methodological adequacy.
- Distinguished downward recursive investigation within a terrain from upward generative contributions to wider methodological understanding and orthogonal applications. Upward contribution is explicitly not automatic generalisation.
- Recorded the shared observational concern of AOR, TLR, RSS and RSR without imposing new definitions or a mandatory sequence.
- Preserved collection and coherent separation before categorisation, loci as provisional observational collections rather than ontology, and the possible emergence of a pattern language from observed relationships.
- Extended interface-contract documentation to distinguish interface relocation from contract redefinition and contract, lineage and behavioural continuity.
- No universal ontology, canonical loci taxonomy, fixed record schema, repository architecture, engineering decision or physical implementation was established.

## 2026-12-04 — Candidate AI skills and OE resource relationship

- Added a provisional discussion distinguishing candidate skill emergence from the separate decision to stabilise and publish a skill.
- Related the open-baffle project's methodological application to the current `oe-skills` distinctions among EOP context, pattern language, terrain and provisional instruments, without asserting central ownership or mandatory repository dependency.
- Preserved the open relationship between skills as perturbation instruments and as importable interpretive structures; distinguished terrain-local resources, rebinding, extension, upward contribution and profiles.
- No skill, profile schema, catalogue, lifecycle or repository architecture was established.



## 2026-12-04 — Preserve open methodological boundary around AI skills

- Extended the MFHIS application record to distinguish candidate-skill emergence from stabilisation and publication, and to keep the threshold for skill encapsulation open.
- Recorded the provisional relationship between general OE/MFHIS resources, oe-skills instruments and project-/domain-local resources without establishing a dependency or distribution hierarchy.
- Preserved the unresolved relationship between perturbation instruments and importable interpretive structures, and the distinction between skills and profiles.
- No skill architecture, taxonomy, publication criterion, project-local skill or oe-skills change was introduced.


## 2026-12-04 — Recursive re-entry and component-production continuity

- Extended the MFHIS application synthesis to distinguish local traversal stabilisation from exhaustion and to describe renewed traversal through perturbations that make further distinctions apparent.
- Recorded coherent separation as maintaining the distinctions, relationships, asymmetries, magnitude differences and directions of travel needed for differentiated observer positions and recursive re-entry.
- Clarified that TLR collection can reveal the terrain's reconstructive requirements and confounders, and that local evidence acquisition is responsive to the reconstruction question rather than a universal checklist.
- Documented component-production discontinuity: evidence about measured units does not establish the properties of a future or customised batch; contract, lineage and behavioural continuity remain distinct.
- Recorded the prospective customised Beta-12LTA production context and MOQ 50 without asserting an established production specification, batch equivalence or design decision.

## 2026-12-04 — FT17H published chart evidence and continuity reconciliation

- Updated the FT17H parameter inventory and project-state continuity summary to reflect the two separately digitised ARTA magnitude observations, the unaccepted phase extraction, and the captured-but-not-digitised harmonic-distortion chart.
- Renamed the empty magnitude/phase CSV field to `phase_deg_not_extracted` to avoid implying a completed phase digitisation.
- Recorded source-image recoverability as unresolved where only a checksum and article-level retrieval route are currently available.
- Preserved the distinction between manufacturer data, independent LIMP data and the separate ARTA chart observations. No physical characterisation, fitted model, calibration claim or design decision was introduced.


## 2026-12-05 — FT17H published chart inspection and measurement-regime evidence requirements

- Added separate qualitative records for the supplied group-delay, burst-decay and sonogram images; updated the FT17H inventory to distinguish image inspection from numerical extraction.
- Added the harmonic-distortion cursor/axis discrepancy and corrected the interpretation of the 70.13 dB magnitude cursor against the displayed 70 dB axis floor.
- Recorded the absence of identified FT17H numerical downloads, contrasted with the author's reported `.ZMA`/`.FRD` downloads for other drivers, without claiming the original acquisition data no longer exists.
- Added interpretation provenance and candidate native-data/export/interoperability affordances to the measurement methodology. Began framing the project's own measurement regime as a capability-oriented design, not an equipment selection or fixed procedure.
- Recorded the alternative image-processing-assisted trace-recovery method as investigated, not adopted.
- No physical FT17H measurement, quantitative extraction of the newly inspected images, calibration claim, fitted model or design decision was introduced.

## 2026-12-05 — FT17H source-image recovery and identity inventory

- Located eight `ob_`-prefixed JPG files in the user's Library, representing seven distinct chart images across the FT17H third-party chart set.
- Verified the two distortion-image filenames are byte-identical and recorded SHA-256 identities and common 1200 × 749 dimensions in `source-image-inventory.md`.
- Updated the FT17H README, group-delay, burst-decay and sonogram records, and parameter inventory to distinguish recoverable Library copies from repository-archived source artifacts.
- The JPG bytes remain in the user's Library and have not yet been committed to the repository; the inventory is an identity bridge, not a substitute for archival. No native numerical exports or new quantitative extraction were obtained.


## 2026-12-05 — FT17H published chart images committed and embedded

- Committed seven distinct original published chart JPGs under the FT17H `source-images/` directory and verified their SHA-256 hashes against the recovered Library copies.
- Embedded each image in its corresponding impedance, spectrum magnitude, magnitude/phase, harmonic-distortion, group-delay, burst-decay or sonogram record.
- Updated the source-image inventory, directory README, FT17H overview, parameter record and project continuity state to reflect repository archival.
- Excluded the three unreferenced datasheet crops and the byte-identical duplicate distortion image.
- No native ARTA/LIMP numerical exports, new digitisation, physical measurement, calibration claim, fitted model or design decision was introduced.

## 2026-12-10 — Agent ingress, FT17H CAD strategy, capability catalogue and configuration composition

- Added repository agent-ingress and continuation guidance and a provisional FT17H CAD reconstruction workspace with an evidence-led, component-oriented modelling strategy. Preserved the earlier revolved-envelope macro as a workflow experiment with limited shape-validity evidence.
- Added a provisional external capability-discovery catalogue, distinguishing source identity, capabilities, inferred affordances, potential applications, access mechanisms and local evaluation.
- Added flat configuration-level composition over the parameterised baffle geometry model, with explicit component and relationship records and validation tests.
- Updated project-state and progress continuity at integration. No physical FT17H reconstruction, new CAD implementation, acoustic simulation validation or design selection is claimed.

## 2026-12-10 — Beta-12LTA preliminary source record integrated

- Added the separate-source Beta-12LTA record for the Eminence datasheet and reported diyAudio two-unit average, including source limitations and unresolved unit/revision identity.
- Preserved conditional Cms/Mms/Rms derivations, Qes-based Bl consistency checks and the bounded shared-(Z_e=R_e) low-frequency LEM comparison.
- Kept the forum Le unknown and did not create a hybrid parameter set. No physical-unit measurement, acoustic coupling, alignment, crossover or design decision was introduced.

## 2026-12-10 — Three-driver exploratory sweep integrated

- Added a reproducible preliminary 301-point three-driver frequency sweep and a pinned-container GitHub Actions workflow with retained CSV/JSON outputs.
- Preserved Alpha-15A, separate Beta-12LTA source projections and FT17H source evidence as distinct model inputs. Corrected documentation links and added the Beta preliminary source record to workflow triggers.
- Recorded the limits: free-air LEM/source-range comparison only; no baffle transfer, OB-1 feedback, acoustic summation, crossover, physical-unit validation or design decision.
