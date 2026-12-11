# Project state

_Last updated: 2026-12-06_

## Purpose

Develop and document an open-baffle loudspeaker investigation as an evolving observational and design ecology. The object of investigation is not a particular loudspeaker configuration, but the field of possible configurations, the conditions under which they become viable, and the relationships through which they are constituted.

Preserve the provenance, distinctions, relationships and reasoning needed to reconstruct the investigation and re-enter it across sessions. Physical loudspeakers are material implementations of selected, provisional design projections; their behaviour contributes further observations to subsequent investigation.

## Investigation framework — current orientation

The MFHIS investigation framework and the role of documentation within the OE are two distinct but connected questions. Both are under development. This orientation records the current understanding; it does not establish a repository architecture, fixed ontology, schema, document taxonomy or mandatory workflow.

### Object of investigation

Distinguish three objects:

- **Investigation ecology:** the evolving field of components, contextual affordances, roles, interfaces, contracts, environment, design parameters, evidence, constraints, uncertainty and possibilities.
- **Design projection:** a bounded, provisional reconstruction of that ecology at a particular point in the investigation, from a particular observer position and evidential basis.
- **Physical implementation:** a material configuration selected from a projection for construction, evaluation or use.

An implementation does not define or exhaust the ecology. It creates new conditions and observations that may perturb later traversals.

### Ecological state space

Components, affordances, roles, interfaces, contracts, environment, design parameters, evidence, constraints and uncertainty are currently useful observational distinctions. They are not established independent subsystems, fixed architectural layers or mandatory document categories.

A component's affordances acquire design significance in context: through its assigned role, interfaces, other components, environment and the requirements of a particular configuration. Component suitability is therefore relational, not an isolated intrinsic judgement.

### Recursive traversal

The initial MFHIS investigation discipline is the reconstruction gait:

1. Observer Position
2. Observation
3. Distinction
4. Relation
5. Gradient
6. Topology
7. Pressure
8. Reconstruction
9. Reorientation

This is an investigative discipline, not a project-management sequence or a monotonic lifecycle. Traversals may revisit and challenge earlier distinctions and relationships.

Perturbations include changed components, availability, room or placement conditions, acoustic targets, measurements, manufacturing constraints and newly visible possibilities. A perturbation is an investigative instrument: trace which dependencies and relationships it exposes, which remain stable, and which require reconstruction.

A projection is provisional and bounded. Selection for implementation does not make it permanently authoritative. Physical implementation returns measured and practical observations to the ecology.

### Documentation within the OE

The primary role of documentation is reconstructive sufficiency: preserve enough provenance, distinctions, relationships and traversal lineage to enable future re-entry, inspection and challenge.

Documentation should support reconstruction rather than impose acceptance of previous conclusions. Preserve the conditions of observation; distinguish observation from inference; retain the provenance and epistemic status of evidence; record relationships and dependencies; and preserve materially consequential assumptions, alternatives, unresolved questions and reasons for decisions.

Three documentation functions are provisionally distinguished:

- **Descriptive:** records what was observed or what exists.
- **Analytical:** records interpretation of observations and relationships.
- **Normative:** records conditions explicitly adopted as requirements or contracts.

These functions must not silently collapse into one another. A descriptive record does not become a requirement merely by being documented; an analytical conclusion is not automatically validated; a proposed contract is not an established constraint. Normative authority derives from an explicit decision and its basis, not merely from the existence of a document.

The OE is not the repository. A Git repository may preserve and expose artifacts and references, but it is only one representation of parts of the wider ecology.

### Measurement evidence, acquisition and representation

Evidence provenance is determined by an artifact's role in the observation process, not by its file format.

For externally published measurements where original numerical observations are unavailable, the published chart or image is the source artifact from which digitised values are reconstructed. The lineage is:

`Published chart → digitisation → extracted data → derived representations`

For project measurements, acquired measurement data is the primary source evidence and first source of truth. Its acquisition record preserves the measurement process and conditions, including equipment, calibration, configuration and procedure. Subsequent transformations produce derived data, and visualisations are projections of acquired or transformed data for declared observational purposes:

`Physical system → measurement process → acquired data → transformations → visualisations`

The distinction is not between image files and numerical files. An image produced by an instrument as a native acquisition artifact may itself be primary acquired evidence. Conversely, a numerical dataset reconstructed from a published chart is derived evidence. Classify artifacts by how they came to exist and their relationship to the acquisition, not by extension or appearance.

Preserve primary observations independently of their representations. A representation's provenance must trace to its source acquisition data and the transformations and conditions used to generate it; it must not substitute for that source. Where practicable, another investigator should be able to regenerate a visualisation from the acquired data and recorded transformations without requiring the original generated plot. Preserve native acquisition artifacts where available, alongside sufficient measurement records to reconstruct how the observation was obtained.

Keep observations, transformations, visualisations and interpretations distinguishable. A visualisation may support inspection and communication, but it does not become a new originating observation merely because it is the form in which an investigator views the data. These principles apply across measurement domains, not only loudspeaker acoustics.

### Cross-terrain methodology and interface investigation

A comparison with an orthogonal MFHIS-aligned LLM pipeline terrain has exposed a useful methodological result: a common observational discipline can make different terrains tractable to a broadly similar segmentation strategy without implying that they share an underlying architecture. Here segmentation is an analytical instrument for making elements, relationships, interfaces, contracts, mechanisms and system behaviour visible. The segments remain provisional observational distinctions and must remain open to challenge by observations from either terrain. The objective is to build a structured environment in which successive model projections and the transformations between them remain visible and reconstructable.

For the loudspeaker terrain, the current acoustic objective is to reproduce as much as practicable of the human audible range (approximately 20 Hz–20 kHz), including relevant harmonic and overtone content, with a supertweeter included. The number of drivers is not predetermined. The Alpha-15A / Beta-12LTA / FT17H set is one initial experimental projection, not the identity of the investigation. The unavailability of the Beta-12LTA was used as a perturbation to expose dependencies; it is not the organising problem or the goal of the work. Other useful perturbations include more capable drivers, H-frame loading, split-baffle arrangements, changes in driver count and alternative crossover mechanisms. The user has the original drivers, and building a pair remains worthwhile, but the larger goal is a structured investigative environment in which successive models can be made visible, compared and reconstructed.

A useful general interface statement is: **the two sources must combine to provide continuous, coherent acoustic reproduction across their shared operating region.** This describes required interface behaviour without prescribing passive crossover, active crossover, DSP, physical geometry or another implementation.

The interface is relational and bidirectional. Its actual state and the parameterisation required to realise a contract depend on both participating sources and their arrangement. A contract may remain invariant at one level of abstraction while its parameterisation changes when either source or the arrangement changes.

A provisional principle of **subsidiarity of compensation** has also emerged: seek to satisfy requirements at the earliest appropriate level of physical and architectural organisation, so subsequent levels address only residual conditions that cannot adequately be resolved upstream. This suggests investigating driver capability, orientation, spacing, baffle geometry and acoustic loading before assigning every mismatch to electrical compensation. It is an allocation principle, not an absolute preference for physical over electrical intervention; trade-offs and recursive interactions remain open.

See [Interface contracts, cross-terrain observation and subsidiarity](docs/interface-contracts-and-subsidiarity.md) for the fuller provisional synthesis and open questions.

### Initial investigation principles

- Observation precedes interpretation.
- Distinction precedes classification.
- Relationships are primary investigative objects.
- Affordances are contextual.
- Perturbation exposes dependencies and possibilities.
- Projections remain provisional.
- Lineage and uncertainty remain visible and reconstructable.
- Documentation supports re-entry rather than enforcing prior conclusions.
- Implementation returns observations to the ecology.
- Do not accept. Do not reject. Reconstruct.

These are framework-level principles under investigation, not yet a repository specification.

## Current system concept

The initial experimental component set is a three-way system:

| Band     | Driver              | Current experimental role        |
| -------- | ------------------- | -------------------------------- |
| Bass     | Eminence Alpha-15A  | Open-baffle low-frequency driver |
| Midrange | Eminence Beta-12LTA | Midrange                         |
| Treble   | Fostex FT17H        | Horn tweeter                     |

This component set is an initial means of investigating the ecology and establishing the modelling, measurement and reconstruction process. It is not the identity of the project or a predetermined production configuration. The wider objective does not prescribe three drivers; alternative components and driver counts may produce other projections while preserving, revising or replacing relevant relationships and contracts. The Beta-12LTA's unavailability is a perturbation to this initial projection and its dependencies, not by itself a refutation of the wider objective.

### Initial physical arrangement

The initial model uses **one continuous baffle carrying all three drivers**. This is the reference arrangement for the first complete-system model; dimensions, outline, driver coordinates, orientation and mounting details remain to be established.

The initial bass comparison considers:

- a conventional flat open-baffle mounting for the Alpha-15A; and
- a slot-loaded bass variant integrated with the continuous-baffle concept.

The exact slot-loading topology and geometry are not yet defined. Do not silently equate this variant with an H-frame or assume the dimensions and behaviour in historical notes apply.

Separate baffles and an Alpha-15A H-frame are alternative implementations to revisit after the initial continuous-baffle model is understood. They are not part of the first reference geometry.

## Intended development stages

1. **Initial:** passive three-way crossover, driven by an EL34 push-pull amplifier (approximately 34 W is the working estimate, not a verified amplifier specification).
2. **Hybrid:** Alpha-15A on a dedicated T-Bass transformer/network and TPA3255 amplifier; EL34 continues to drive Beta-12LTA and FT17H through a passive network.
3. **Active:** independently amplified drivers with active crossover, potentially DSP-based.

These stages describe an intended progression. The T-Bass topology, amplifier interfaces, loading, crossover alignments and acoustic performance are not yet validated. They are possible development projections, not mandatory lifecycle stages.

## Research lineage

### Baffle and crossover integration

Baffle geometry is being considered as an acoustic part of the system, not merely a mechanical mounting panel. The investigation should explore the diminishing returns of baffle width, height and driver coordinates in relation to frequency range, radiation, room, placement and crossover demands. Geometry and driver integration should be evaluated before assuming the crossover must correct their behaviour. No preferred dimensions or optimum have been established.

The Alpha-15A/Beta-12LTA integration and Beta-12LTA/FT17H transition are important initial investigations. Characteristic dipole behaviour, finite-baffle diffraction, driver directivity, relative acoustic centres, phase and off-axis integration need to be examined together.

### Alternative tweeter and transducer exploration

Ribbon diaphragm fabrication research originated as a contingency investigation prompted by anticipated difficulty integrating the Beta-12LTA with the FT17H. It is not a predetermined replacement decision. The FT17H transition should first be characterised in frequency response, directivity, vertical spacing/lobing, phase/time alignment, distortion and listening evaluation.

The ribbon branch includes diaphragm pressing and material/pattern exploration. The broader idea of a parameterised transducer motor applicable to microphones, headphones and loudspeaker tweeters is exploratory scope expansion, not an established requirement for this open-baffle investigation. Preserve its lineage from the original integration question and distinguish the extension from any adopted requirement.

## Modelling direction

The contemplated toolchain includes driver/electrical models, CAD geometry, Gmsh meshing and BEM acoustic radiation analysis. Hornresp may be useful for suitable one-dimensional driver/loading investigations but is not a general arbitrary-baffle diffraction solver. Any proposed solver workflow must be checked against its actual support for two-sided dipole radiators, finite-thickness baffles, edges and multiple radiating surfaces.

Modelling should support iterative perturbation and comparison, including parameter sweeps and the identification of diminishing returns. Loudspeaker radiation and room/placement effects should remain distinguishable so that their interactions can be investigated without conflating intrinsic system behaviour with a particular listening environment.

The first complete-system model should establish the continuous flat-baffle reference before adding slot-loading complexity. Keep the driver models, baffle geometry, slot geometry, crossover network and room/boundary conditions separately identifiable so that their effects can be compared.

No simulation pipeline or model has yet been declared validated by this repository initialisation.

### Measurement, characterisation and model correspondence

An initial, revisable [measurement and characterisation methodology](docs/design/measurement-and-characterisation-methodology.md) now records the intended relationship between model projections, physical configurations, measurement chains and as-built loudspeaker observations. Its purpose is to connect simulation to the physical system represented and return observations to subsequent model reconstruction; it is not a fixed laboratory standard. Calibration, component characterisation and as-built system conformance remain distinct activities. The current REW electrical impedance/T-S plan and intended OpenRefMic v2 acoustic measurement setup are prospective, not completed measurements. More formal calibration and uncertainty practices may be introduced where experience shows they are useful or necessary.

## Evidence status

- The existing working directory reportedly contains research notes, driver data, PDFs, software references and ribbon fabrication material.
- Those local files have not been migrated or inspected in this session; the repository corpus inventory remains preliminary and is not a file-by-file reconciliation with that directory.
- The repository contains the previously missing EnABL, whizzer-treatment and ribbon-press notes reported in the initial local inventory. Their presence does not establish technical correctness, provenance or applicability to this system.
- The inherited baffle-geometry and other historical working notes contain hypotheses and claims that require technical review. They are not accepted design specifications.
- No physical prototype measurements or validated acoustic simulation results are recorded here.

## Active work

- Develop the MFHIS investigation framework for treating open-baffle-lab as a recursive design ecology.
- Clarify the role and reconstructive requirements of documentation within the OE.
- Continue the baffle geometry, dipole-response and driver-integration investigations without prematurely fixing dimensions or crossover targets.
- Inventory and migrate the existing research corpus with provenance.
- Clarify the system-level acoustic objective and the behaviour required at driver interfaces before treating the initial three-way component set as fixed.
- Examine the Beta-12LTA's role and dependencies as a concrete perturbation of the initial projection; do not select a replacement solely by nominal frequency range.
- Establish a reproducible continuous-baffle reference model.
- Define the Alpha-15A slot-loading variant sufficiently to model it as a controlled comparison.
- Establish candidate dimensions and driver coordinates without assuming them from inherited simplified estimates.
- Check that the modelling workflow represents two-sided radiation, finite baffle geometry and any slot/cavity surfaces adequately.
- Characterise driver integration before committing crossover targets or topology.

## Decisions and boundaries

### Initial modelling decisions

- **Initial model arrangement:** one continuous baffle carrying Alpha-15A, Beta-12LTA and FT17H.
- **Initial bass comparison:** flat open-baffle Alpha-15A versus a not-yet-specified slot-loaded bass variant.
- **Deferred alternatives:** separate baffles and an Alpha-15A H-frame.

These are modelling-baseline decisions, not a final construction commitment. No final baffle dimensions, driver coordinates, slot geometry, crossover frequency/alignment, driver polarity, component values, amplifier connection topology or ribbon replacement decision is established.

No repository structure, component schema, configuration model, document templates or fixed record taxonomy is established by the current MFHIS/OE discussion. Earlier proposed layers and record types remain provisional interpretations, not accepted architecture.

## Resume point

Continue investigating the relationship between the MFHIS observational discipline and the role of documentation within the OE, keeping them distinct and open to challenge. The cross-terrain comparison and the provisional acoustic interface/subsidiarity findings are recorded in [the interface and subsidiarity note](docs/interface-contracts-and-subsidiarity.md); do not treat its segmentation or propositions as settled definitions.

For the loudspeaker terrain, develop the segmentation strategy and the structured environment for successive models. Make the nodes, contextual affordances, interfaces, contracts, mechanisms, observations and model transformations visible enough to compare alternative projections. The Beta-12LTA availability change was an illustrative perturbation, not a replacement-driver task. Treat driver upgrades, H-frame and split-baffle arrangements, different driver counts and crossover implementations as further possible perturbations of the same investigation. Building a pair with the existing drivers remains worthwhile, but construction is one possible outcome rather than the project's organising goal.

### Engineering model re-entry

Start with [the initial continuous-baffle model baseline](docs/design/initial-model-baseline.md) and [issue #1](https://github.com/incus-skills/open-baffle-lab/issues/1). Establish geometry and model capability before selecting dimensions or crossover order.

## Sufficiency and bounded continuation

The investigation itself requires a sufficiency constraint. Openness to observation is not an obligation to pursue an exhaustive account of everything that may become observable. Sufficiency is relative to observer position and purpose: enough must remain visible or available for the current traversal to proceed meaningfully, while unexamined terrain remains unclaimed rather than declared irrelevant.

Keep three questions provisionally distinct without treating them as a fixed hierarchy:

- **Comparison sufficiency:** what is required to make a particular comparison meaningful and to bound the claims it supports.
- **Reconstructive sufficiency (RSR):** what must remain available to reconstruct a relevant projection or transition.
- **Investigative sufficiency:** what is enough for the current traversal to proceed meaningfully.

TLR and RSR remain complementary preservation pressures: lineage records how a projection became possible; RSR preserves what is needed to reconstruct it. Neither means preserving everything. Their relationship to the three sufficiency questions remains open to examination in operation.

The current engineering application should likewise be bounded. The immediate aim is to identify a smallest physically meaningful simulation/solver-validation case, not to model every possible architecture or to declare the full three-way system ready. See [the investigative sufficiency note](docs/investigation-sufficiency.md) and [the initial continuous-baffle model baseline](docs/design/initial-model-baseline.md).

### Engineering validation re-entry

The bounded solver-validation sequence is recorded in [the open-baffle solver validation case](docs/design/solver-validation-case.md). The analytical closed-radiator stage, PS-1, has now executed at four mesh resolutions. Its results show steadily decreasing complex-pressure error (0.149–0.191% at the finest 5 mm target mesh), a roughly second-order observed refinement trend over the tested interval, and very small rotational spread. This supports proceeding to OB-1 within the tested closed-sphere scope; it is not universal solver acceptance or validation of open-baffle radiation.

OB-1 is now represented by an initial geometry/API fixture in `validation/open-baffle-geometry/`. It uses the published 20 × 38 in / Alpha-15A position projection and an 856 cm² area-equivalent circular piston surrogate. A trial 18 mm plate thickness is exposed as a parameter only; no baffle thickness or construction material is selected. The exported acoustic boundary keeps front/rear stationary baffle faces, front/rear diaphragm faces and the outer perimeter in separate physical groups. Inspection showed that the cylindrical aperture wall is an internal piston/baffle interface rather than an exterior acoustic surface, so it is omitted from the exported physical groups. Coincident nodes at the circular diaphragm/baffle seams are welded, and the complete exported surface mesh is audited for closed edge incidence and consistent orientation.

The geometry CI gate now generates the MSH 2.2 mesh, verifies that its exported surface is a closed, consistently oriented two-manifold, and checks triangle winding. For one global +Z diaphragm-motion vector, the intended front/rear normal projections are positive/negative. The fixture is an idealised flush piston with no explicit surround, cone rim, clearance gap or leakage path. No BEM solve is included yet. Even a passing topology and normal audit does not establish the physical adequacy of that junction, source implementation, complex pressure, polar response or mesh convergence.

The critical OB-1 questions remain whether the BEM representation produces the correct two-sided diaphragm phase/sign, includes the finite baffle boundary appropriately, and yields stable complex pressure and polar response under mesh refinement. Source inspection of ElectroacouPy's lower-level `bem` constructor found explicit complex velocity arrays per physical surface group and a `direction` option that projects a common global motion vector onto each triangle normal. PS-1 does not test that behaviour; OB-1 must verify actual mesh normals, source signs and resulting field numerically.

The broader items under **Active work** remain candidate investigative directions, not prerequisites for this bounded case. Driver integration, slot loading, room interaction and the complete three-way system remain later pressure-driven investigations.

The BEM mesh interchange requirement remains MSH v2 ASCII or MED; the intended mesh export is MSH 2.2 with physical surface groups retained.

The OB-1 geometry/topology gate has now passed on the generated MSH 2.2 artifact. Independent inspection found 4,368 triangles and 6,552 unique edges, with every edge incident to exactly two triangles and no inconsistent shared-edge orientation. The five physical groups contain the expected triangle counts; the internal aperture wall is absent. The geometry remains an idealised area-equivalent flush piston, not a physical Alpha-15A cone/surround junction.

PR #15 merged this topology correction as `868de13c4e103237d19ac7b1cfa1bd34fd44350b`. The next active gate is the controlled ElectroAcouPy import/source-space audit in `validation/open-baffle-bem-import/`. It checks physical-group identity, imported normals, the two diaphragm source spaces and the wrapper's direction projections without solving for pressure. No acoustic solve or OB-1 acoustic result has yet been produced.

The OB-1 ElectroAcouPy/Bempp import and source-space gate has now passed on the current PR head in [workflow run #20](https://github.com/incus-skills/open-baffle-lab/actions/runs/46814389450). The pinned runtime reported `electroacPy==2025.7.1` and `bempp-cl==0.4.2`. All five physical groups and their expected triangle counts survived import; the front/rear diaphragm normal projections remained +1/−1 for global +Z. The lower-level wrapper constructed exactly two 348-element source spaces for groups 3 and 4, with direction-correction coefficients +1/−1. The full 4,368-element mesh remained the pressure-boundary grid; stationary baffle/perimeter groups 1, 2 and 5 were not selected as radiators. The wrapper's internal GridFunction coefficients were −1/+1 after its additional leading minus sign.

This confirms mesh import and source-space construction for the pinned package and this fixture. No `solve()` or `getMicPressure()` call was made; no pressure, dipole phase, polar response, edge diffraction, convergence or acoustic-validation result is claimed. PR #16 contains the implementation and is open for review. The next bounded step, after review/merge, is a controlled pressure solve with explicit interpretation of the package's source-sign convention.

## Active OB-1 pressure-field gate

PR #16 has merged as `ceda697f932a7d761d5e75e7d70bd146c40a86cf`. Its merge-triggered geometry/import workflow [run #21](https://github.com/incus-skills/open-baffle-lab/actions/runs/46814940327) passed, confirming that the import/source-space audit remains green on `main`.

The one-frequency pressure-field diagnostic in `validation/open-baffle-pressure-field/` has now executed successfully in [workflow run #24](https://github.com/incus-skills/open-baffle-lab/actions/runs/46815474418). It used the 4,368-triangle idealised flush-piston mesh, 1 m/s prescribed global +Z motion on both diaphragm faces, 200 Hz, and five mirrored observation pairs about the plate mid-plane. The total complex pressure exactly matched the sum of the two face contributions in the retained result. The maximum normalised front/rear antisymmetry residual was approximately 2.14e-7, with magnitude ratios within approximately 1.5e-7 of unity and a maximum phase residual from 180 degrees of approximately 8.9e-6 degrees.

This is positive evidence for the tested source-sign mapping and reflection symmetry of the pinned solver path on this fixture. No acceptance threshold was adopted, and this is not absolute acoustic validation: there is no analytical finite-baffle reference, mesh refinement, tolerance study or physical measurement. The angular samples are not a converged polar.

The stage remains separate from Alpha-15A electromechanics, crossover, room/floor, slot loading and physical construction. The 18 mm thickness and 25 mm target mesh remain fixture parameters.

## Active OB-1 GMRES convergence/sensitivity gate

The first pressure-field solve and its merge-triggered repeat both completed successfully, and the mirrored complex field showed a maximum antisymmetry residual of approximately 2.14e-7. However, the initial runner did not capture the GMRES `info` return value because ElectroAcouPy's `solve()` wrapper discards it. The finite field and symmetry result therefore do not independently establish that both source solves met the requested GMRES tolerance.

The GMRES convergence/tolerance gate passed in [workflow run #33](https://github.com/incus-skills/open-baffle-lab/actions/runs/46816600967). Both source solves returned `info == 0` at both requested tolerances. At `1e-5`, each source took 23 iterations with final Bempp callback residuals approximately 7.60e-6 and 7.65e-6. At `1e-6`, each took 28 iterations with final callback residuals approximately 9.44e-7 and 9.46e-7. The callback residuals are reported as emitted by Bempp's iteration counter and are not independently normalised.

With the same 4,368-triangle mesh, 200 Hz frequency, source velocity, medium and mirrored observation coordinates, tightening the requested tolerance changed the sampled complex field by at most approximately 3.12e-5 relative (0.00312%) and 6.27e-4 Pa absolute across total and individual face contributions. The maximum antisymmetry residual changed from approximately 2.14e-7 to 1.49e-7; source-summation discrepancy remained zero in both runs.

This establishes that both source solves reported convergence and that the sampled field is weakly sensitive to this tolerance change on the current mesh. It does not establish mesh convergence or absolute acoustic accuracy. The next bounded step is a second mesh resolution at the same frequency, source and observation points.

## OB-1 mesh-resolution sensitivity — two-resolution observation recorded

The 25 mm baseline and 20 mm comparison completed in [workflow run #39](https://github.com/incus-skills/open-baffle-lab/actions/runs/46829797546). Both generated surfaces passed the closed two-manifold and consistent-orientation audits; both imported through the pinned ElectroAcouPy/Bempp path; and both source solves on each mesh reported GMRES info == 0 at requested tolerance 1e-5.

The baseline contained 4,368 triangles and 6,552 unique edges. The finer fixture contained 6,586 triangles and 9,879 unique edges (approximately 50.8% more triangles). Both had zero open, non-manifold or inconsistently oriented edges. The finer mesh retained all five physical groups, with 2,472 front-baffle, 2,472 rear-baffle, 520 front-diaphragm, 522 rear-diaphragm and 600 perimeter triangles. The finer diaphragm face meshes are not exactly count-matched (520/522), although their computed areas agree to reported precision and imported normal projections remain +1/−1.

The maximum relative complex-field difference across total pressure and individual face contributions was approximately 0.001623 (0.1623%); the maximum absolute difference was approximately 0.03414 Pa. Total front-side pressure magnitude increased approximately 0.158–0.162%, with phase changes approximately −0.0063° to −0.0162° across the five sampled angles. Maximum mirrored antisymmetry residual decreased from approximately 2.14e-7 to 8.15e-8; source-summation discrepancy remained zero. All four source solves took 23 GMRES iterations; finer-mesh callback residuals were approximately 6.62e-6 and 6.67e-6 (Bempp callback values, not independently normalised).

This supports weak sensitivity of these sampled complex fields to this one mesh-resolution change under the stated conditions. It is not a convergence proof, discretisation-error bound, absolute acoustic validation or finite-edge validation. No numerical pass threshold is adopted. The mesh-resolution question remains open to further observation; a third resolution or paired front/rear triangulation may be considered if it materially improves the next inference. No Alpha-15A electromechanical model, room/floor, slot loading, crossover or design optimisation is introduced.

## OB-1 three-resolution numerical-sensitivity checkpoint

The 25 mm, 20 mm and 16 mm fixtures have completed geometry, topology, BEM-import and pressure-field checks. For the tested 200 Hz prescribed-velocity case, the maximum relative complex-field difference across total pressure and individual face contributions was 0.162278% for 25→20 mm and 0.139239% for 20→16 mm; the 25→16 mm difference was 0.299438%. The adjacent change decreases modestly (approximately 14.2%), but three independently generated meshes do not establish an asymptotic convergence rate or error bound.

All meshes are closed and consistently oriented, and all source solves returned GMRES info == 0. The 16 mm mesh has 801 front and 801 rear diaphragm triangles, but a coordinate-based correspondence audit finds only 1 matching triangle; the 25 mm mesh similarly has 348 / 348 counts but only 1 matching triangle. The 20 mm mesh has 520 / 522 triangles and no matching triangles. Equal counts do not establish paired triangulation.

The front/rear correspondence diagnostic is now part of the hosted workflow. A useful next bounded investigation is to determine whether deliberately paired front/rear diaphragm triangulation changes the sampled field or its refinement sensitivity, while preserving the current meshes as the independent-mesh comparison. Do not assume pairing is required or inherently more accurate; first establish the topology change and its effect under otherwise controlled conditions.

The 16 mm value remains a fixture parameter, not a design selection. Do not promote the OB-1 pressure field to a validated finite-baffle response. Physical driver electromechanics, floor/room effects, slot loading, crossover and design optimisation remain outside this gate.

## Active OB-1 paired diaphragm triangulation investigation

PR #22, “Audit OB-1 front/rear diaphragm mesh correspondence”, has merged.
Its workflow #46 passed the correspondence audit for all three existing mesh
resolutions. The observed result remains that equal front/rear triangle counts
do not imply matching triangulations: the 25 mm and 16 mm fixtures each had
only one matching triangle, while the 20 mm fixture had none.

Issue [#23](https://github.com/incus-skills/open-baffle-lab/issues/23) now tracks
a bounded investigation of whether corresponding front/rear diaphragm
triangulations can be produced without changing the idealised flush-piston
boundary geometry or breaking conformity at the diaphragm/baffle seams. An
experimental generator mode copies the front diaphragm CAD surface to the
rear plane and reverses rear triangle winding after meshing. The hosted
workflow is being extended to require matching vertex, edge and triangle
coordinate sets, then check topology, normals, BEM import and the same
200 Hz pressure case against the independent-face 25 mm fixture.

This is an experimental construction, not an adopted mesh requirement. Its
feasibility and any field effect remain unobserved until CI completes. Do not
infer that paired triangulation is necessary or more accurate, and do not
expand this gate into driver electromechanics, room/floor, slot loading or
crossover.

## OB-1 paired diaphragm triangulation — current result

PR #24 merged as `e233018e82ba68fbcbfb61c1be9bc1ee5fadde4a`; workflow #48
passed. The copied-surface construction produced identical front/rear
coordinate sets: 348 triangles, 196 vertices and 543 edges per face. The
4,368-triangle exterior mesh was closed and consistently oriented. BEM import
preserved all five physical groups and the expected opposite diaphragm normal
signs.

At 200 Hz, the independent and paired meshes both used 4,368 triangles and
the same nominal 25 mm target size, source, medium, solver settings and
observation points. Both source solves in each run returned GMRES `info == 0`
in 23 iterations. The maximum sampled complex-field difference was
0.005621 Pa; maximum relative difference was 0.00028464 (~0.0285%). Source
summation discrepancy was zero. Maximum mirrored antisymmetry residuals
were 2.14e-7 (independent) and 1.56e-8 (paired).

This establishes feasibility and weak sampled-field sensitivity for this
specific fixture, not accuracy or superiority of paired triangulation.
No threshold or general mesh requirement is adopted. The next step is to
decide whether a second paired resolution would add useful evidence.

## OB-1 calibration observables — 2026-12-02

The current one-frequency OB-1 pressure diagnostic has been inspected directly. It uses a 508 × 965.2 mm reference plate, an 856 cm² area-equivalent flush piston centred at (254, 254) mm in the baffle plane, an 18 mm trial thickness, prescribed global +Z velocity of 1 m/s, and mirrored observations 1 m from the diaphragm centre at 0°, 20°, 40°, 60° and 80° in the x-z plane. It evaluates one frequency (default 200 Hz); it does not yet implement a frequency sweep or peak-frequency calculation.

For this reflection-symmetric geometry/source/free-field configuration, mirrored front/rear pressure antisymmetry is an integrity property. The front/rear ratio is therefore not a useful discriminator for in-plane geometry changes that preserve the symmetry. Absolute complex front-side pressure over a declared frequency and observation domain is the working primary discriminator; rear pressure and the antisymmetry residual remain available for integrity monitoring. A peak-frequency readout is conditional on an identifiable and numerically reproducible local maximum; c/(2D) is only a characteristic frequency scale.

The analytical basis and proposed quantities are recorded in [OB-1 calibration observables](docs/design/ob-1-calibration-observables.md). The proposed observation domain is recorded separately in [OB-1 observation domain](docs/design/ob-1-observation-domain.md). Both distinguish existing fixture behaviour from proposed calibration conditions.

Issue [#29](https://github.com/incus-skills/open-baffle-lab/issues/29) tracks the next bounded investigation: implement a frequency sweep, introduce a candidate 10% baffle-height reduction (965.2 mm to 868.68 mm) while holding the other physical inputs fixed, and establish numerical variation separately for reference and perturbed geometries. This candidate is an investigative probe, not a design selection. The 50–500 Hz band, 1/12-octave initial grid and 3:1 numerical-discrimination criterion remain proposed, not accepted calibration thresholds. No acoustic calibration pass or geometry-effect conclusion has yet been established.

## OB-1 frequency-domain probe — current observation

PR [#31](https://github.com/incus-skills/open-baffle-lab/pull/31) merged as `62c05a385c4d8f3e37293d2cb79215e17982c0a0`. Its full frequency-domain workflow [#1](https://github.com/incus-skills/open-baffle-lab/actions/runs/46923544241) completed successfully on the PR head; the retained result is artifact `15631960431` (`ob-1-frequency-domain-probe-eb5e61288b96b83c48da544b6e1d7daceb3f7a70`).

The run sampled 41 frequencies from 50 to 500 Hz at the initial 1/12-octave grid (including the 500 Hz endpoint), at five front/rear mirrored observation angles (0°, 20°, 40°, 60° and 80°). This produced 205 complex field samples per geometry. The reference fixture was 508 × 965.2 mm; the candidate fixture was 508 × 868.68 mm. Both retained the diaphragm centre (254, 254) mm, area-equivalent piston area 856 cm², 18 mm trial thickness, prescribed global +Z velocity 1 m/s, 1 m observation radius, medium rho=1.22 kg/m³ and c=343 m/s, exterior BEM, and requested GMRES tolerance 1e-5.

Both generated meshes passed closed two-manifold and consistent-orientation audits and imported with the expected five physical groups and opposite diaphragm normal projections. The reference mesh had 4,368 triangles; the reduced-height mesh had 3,980. These are different independently generated triangulations despite the same 25 mm target size.

All 164 source solves returned GMRES `info == 0` (82 per geometry). Reference iteration counts ranged 21–33; candidate counts ranged 20–31. The maximum recorded callback residuals were 9.948e-6 and 9.905e-6 respectively; these are Bempp IterationCounter values, not independently normalised residuals. Source-summation discrepancy was zero. Maximum global-scale front/rear antisymmetry residuals were 5.472e-7 (reference) and 8.122e-8 (candidate). Antisymmetry remains an integrity diagnostic, not the geometry discriminator.

The on-axis pressure magnitude increased at every sampled frequency across 50–500 Hz for both fixtures. No sampled interior local maximum was present; the maximum occurred at the 500 Hz band endpoint (85.542 Pa reference, 79.420 Pa candidate). Therefore this sweep does not support an `f_peak` readout. The endpoint maximum must not be described as a peak.

The matched complex front-pressure comparison used the global maximum reference pressure (85.542 Pa) as its normaliser. The maximum difference was 6.155 Pa, or 0.071948 (7.195%), at 500 Hz on-axis. The maximum normalised difference by frequency rose from 0.0166% at 50 Hz to 7.195% at 500 Hz. Its maximum by angle was 7.195% on-axis, 6.489% at 20°, 4.751% at 40°, 2.793% at 60° and 0.912% at 80°. This is a reproducible sampled difference between the two generated model fixtures, not yet an isolated physical-geometry effect: the element counts and triangulations differ.

### Interpretation and resume point

The frequency sweep, finite complex field retention, GMRES status capture and matched field comparison are now exercised over the proposed band. The 50–500 Hz band and 1/12-octave spacing remain investigation conditions, not adopted universal calibration limits. The run does not establish absolute acoustic accuracy, mesh convergence, a numerical uncertainty bound, or the proposed 3:1 discrimination criterion. It also does not validate a physical cone/surround, room/floor, slot/cavity, H-frame, split-baffle or electromechanical model.

The next useful gate is to establish frequency-dependent numerical variation separately for each geometry. First compare the current 1e-5 solves with tighter solver tolerance on the same meshes and observation coordinates; then investigate mesh-resolution variation separately for both geometries. Preserve the full frequency/angle complex-difference fields, not only a single scalar maximum. Reassess whether the proposed 3:1 criterion is informative only after these numerical observations exist. No geometry, mesh-size, solver threshold or construction choice is adopted by this result.

## OB-1 full-frequency mesh-resolution sensitivity — 2026-12-03

Issue [#34](https://github.com/incus-skills/open-baffle-lab/issues/34) and PR [#35](https://github.com/incus-skills/open-baffle-lab/pull/35) establish the six-sweep frequency-dependent mesh-resolution comparison. The two geometry fixtures were each evaluated at 25, 20 and 16 mm target sizes over 41 frequencies (50–500 Hz) and five mirrored observation angles. The target sizes remain numerical test conditions, not design or convergence selections.

All six meshes passed closed two-manifold and consistent-orientation audits. Their MSH hashes were independently checked against the retained files. Each BEM import retained physical groups 1–5 and the two diaphragm source groups, with expected source-space sizes and internal coefficients. All 492 GMRES source solves returned `info == 0` (82 per mesh).

| Geometry           |           25 mm |           20 mm |           16 mm |
| ------------------ | --------------: | --------------: | --------------: |
| Reference 965.2 mm | 4,368 triangles | 6,586 triangles | 9,972 triangles |
| Reduced 868.68 mm  | 3,980 triangles | 5,944 triangles | 9,064 triangles |

The common comparison scale is 85.5416698 Pa, the reference-height 25 mm sweep's global maximum front pressure. Maximum normalised complex-field differences for 25→20, 20→16 and 25→16 mm respectively are 0.12069%, 0.10099% and 0.22004% for the reference fixture; and 0.11425%, 0.08865% and 0.20236% for the reduced-height fixture. The largest differences occur on-axis near the upper end of the band (475.683 Hz for the reference fixture; 500 Hz for the reduced-height fixture). Full per-frequency/angle complex differences and per-frequency/per-angle summaries are retained.

The maximum adjacent-resolution difference decreases from 25→20 to 20→16 mm in both fixtures. Three meshes do not establish asymptotic convergence, an error bound or absolute accuracy. The reference 20 mm mesh has 520/522 front/rear diaphragm triangles, a reminder that target-size equality does not imply paired triangulation.

The 7.19478% maximum geometry-comparison difference from the 25 mm height-perturbation probe is larger than the observed mesh-resolution differences. At each of the 205 sampled frequency/angle points, the geometry-difference magnitude divided by the maximum of the three within-geometry resolution-pair differences is greater than 3: minimum 3.372 (reference sequence) and 3.361 (reduced sequence). These are preliminary pointwise margins against the observed resolution spread, not a declaration that the proposed 3:1 criterion is satisfied: same-target alternative mesh constructions remain untested over the full band, the geometry comparison uses distinct independently generated meshes (4,368 versus 3,980 triangles at 25 mm), and other sources of modelling/numerical variation remain outside this envelope.

The solver-tolerance differences measured previously (0.0160750% reference and 0.0157561% reduced on the same scale) are much smaller than the observed resolution spread. Thus, within these measured variations, mesh resolution is the larger contributor; this does not establish total numerical uncertainty.

The corrected comparator has now passed both hosted runs: push run [#47026707919](https://github.com/incus-skills/open-baffle-lab/actions/runs/47026707919) and pull-request run [#47026713128](https://github.com/incus-skills/open-baffle-lab/actions/runs/47026713128). Both completed all six sweeps and the comparison job successfully. The retained comparison artifact is 15684935280.

### Consolidated interpretation and resume point

The corrected hosted comparator passed in both the push and pull-request runs cited above. PR #35 remains open and unmerged; PR #37 is stacked on it and also remains open and unmerged.

The full-frequency comparison now includes solver-tolerance, three-resolution and one fixed-target mesh-construction variation for both geometries. At all 205 frequency/angle samples, the independent-mesh geometry difference divided by the largest corresponding observed variation from those comparisons ranges from 3.361 to 40.383 (median 6.884). Repeating the geometry comparison with paired meshes gives a range of 3.363 to 40.397 (median 6.886). These are pointwise margins against the tested observations, not a formal pass of the proposed 3:1 criterion or a total numerical-uncertainty bound.

The 10% height reduction remains an investigative perturbation. The result supports a geometry-associated difference in this idealised finite-plate / area-equivalent-piston model that is larger than the measured numerical variations in the tested envelope. It does not establish absolute acoustic accuracy, asymptotic convergence, a bound on discretisation error, or a physical-baffle result. The model still excludes cone/surround geometry, floor/room, slot/cavity, H-frame, split-baffle and driver electromechanics.

The next useful question is whether the current envelope is sufficient for this bounded geometry probe or whether a construction-by-resolution interaction (paired versus independent at 20 and/or 16 mm) would materially improve reconstruction. Do not treat further numerical work as automatically required, and do not promote the proposed ratio into an adopted acceptance threshold.

## OB-1 full-frequency mesh-construction sensitivity — 2026-12-03

Issue [#36](https://github.com/incus-skills/open-baffle-lab/issues/36) and PR [#37](https://github.com/incus-skills/open-baffle-lab/pull/37) add a same-geometry, same-target-size comparison of independent and paired diaphragm triangulations for both the 965.2 mm reference fixture and the 868.68 mm reduced-height investigative fixture. Each used a 25 mm target size, the same 41-frequency 50–500 Hz grid, five mirrored observation angles, prescribed global +Z velocity of 1 m/s, the same medium and requested GMRES tolerance 1e-5.

The push workflow [#47027238800](https://github.com/incus-skills/open-baffle-lab/actions/runs/47027238800) and pull-request workflow [#47027262341](https://github.com/incus-skills/open-baffle-lab/actions/runs/47027262341) both passed all four sweep jobs and the comparison job. The retained comparison artifact is 15682807445. All 328 GMRES source solves returned info == 0; each run had 82 solves. All four meshes passed closed two-manifold and consistent-orientation audits and imported with the expected physical groups/source spaces.

| Geometry       | Construction | Total triangles | Diaphragm front/rear triangles | Front/rear correspondence                              |
| -------------- | ------------ | --------------: | -----------------------------: | ------------------------------------------------------ |
| Reference      | Independent  |           4,368 |                      348 / 348 | Not paired                                             |
| Reference      | Paired       |           4,368 |                      348 / 348 | Exact: 348 triangles, 196 vertices, 543 edges per face |
| Reduced height | Independent  |           3,980 |                      348 / 348 | Not paired                                             |
| Reduced height | Paired       |           3,980 |                      348 / 348 | Exact: 348 triangles, 196 vertices, 543 edges per face |

The maximum independent-versus-paired complex front-pressure difference was 0.023871% (0.020419 Pa) for the reference geometry, at 500 Hz on-axis, and 0.022879% (0.019571 Pa) for the reduced geometry, at 448.985 Hz on-axis. Full complex differences at all 205 frequency/angle samples and the individual face contributions are retained. This measures sensitivity to the tested construction choice; it does not identify either construction as more accurate or generally preferable.

A further cross-construction comparison was calculated from the retained complex-pressure CSVs. The reference-to-reduced geometry difference is nearly unchanged when both geometries use paired rather than independent construction: its maximum is 7.19478% (6.154537 Pa) for independent meshes and 7.19474% (6.154502 Pa) for paired meshes, both at 500 Hz on-axis. Across the 205 samples, the relative complex difference between those two geometry-difference fields ranges from 0.0053% to 0.0820% (median 0.0333%); the sign of the magnitude change agrees at all 205 samples. This is evidence that the sampled geometry-difference pattern is stable across these two tested construction modes, not proof that all mesh-construction effects have been exhausted.

Combining the observed resolution-pair differences, construction differences and tolerance differences pointwise, the independent-geometry comparison has a ratio range of 3.361–40.383 (median 6.884); the paired-geometry comparison has a range of 3.363–40.397 (median 6.886). The minimum occurs at 50 Hz and 80°, where the geometry-associated difference is smallest relative to the observed resolution spread. All 205 ratios exceed 3, but this remains a descriptive margin against a finite set of observed comparisons, not an adopted acceptance test or a formal uncertainty statement.

The 25 mm construction comparison does not measure construction-by-resolution interaction at 20 or 16 mm. No asymptotic convergence, absolute accuracy, error bound or physical-design conclusion follows. The geometry fixtures remain model probes, not selected baffle dimensions.

## Validation workflow execution modes — adopted implementation

PR #38 is merged as `680791b522d51a74f940053e565702efef979407`. The tiered workflow arrangement is now implemented on `main`:

- Routine pull requests retain the bounded two-frequency OB-1 geometry/source/import/complex-field smoke test.
- The independent pulsating-sphere analytical calibration regression remains separate and unchanged.
- Full-frequency geometry, mesh-resolution and mesh-construction studies, plus the extended geometry diagnostic, use manual dispatch.
- The smoke workflow watches relevant Python validation sources, acoustic-container inputs and its own workflow definition; documentation-only edits do not trigger acoustic solves.
- Full-study feature-branch push and pull-request triggers were removed to avoid duplicate matrix execution.

This is an execution-cost policy, not a reduction in the evidence required to support a full investigative claim. The smoke test is an implementation regression and does not establish full-frequency response, mesh sensitivity, construction sensitivity or total numerical uncertainty. Dispatch the relevant full study when a code or interpretation change needs that evidence.

## OB-1 numerical investigation checkpoint — 2026-12-03

PR #37 (full-frequency mesh-construction sensitivity) and PR #38 (tiered acoustic CI) are merged. The current OB-1 geometry-discrimination evidence includes solver-tolerance sensitivity, three mesh resolutions for each geometry, and one fixed-target independent-versus-paired construction comparison for each geometry. Across the 205 frequency/angle samples, the height-perturbation field difference exceeds the largest measured numerical variation at every sample; the observed ratios remain descriptive comparisons against this finite set, not a formal uncertainty bound or an adopted 3:1 acceptance criterion.

The remaining construction-by-resolution interaction at 20/16 mm is unmeasured. It is not automatically required to continue: the current evidence is sufficient to describe the sampled geometry effect relative to the measured numerical envelope, within the idealised rigid finite-plate / area-equivalent flush-piston model. Revisit the interaction only if a specific reconstruction question, implementation change or observed instability makes it material.

No further OB-1 mesh study is currently a prerequisite for moving the investigation to a different model boundary. The model still does not establish absolute acoustic accuracy or physical-baffle behaviour and excludes cone/surround geometry, floor/room, slot/cavity, H-frame, split-baffle and driver electromechanics. The 10% height reduction, 18 mm thickness and mesh target sizes remain test fixtures, not design choices.

## Alpha-15A driver-source model — initial evidence basis

The next source-model traversal is now recorded in [the Alpha-15A source-model note](docs/design/alpha-15a-source-model.md). It separates the electrical/electromechanical driver model, the acoustic boundary source and the baffle/radiation environment. OB-1 remains an area-equivalent flush-piston / prescribed-velocity validation; it does not validate the physical Alpha-15A or its voltage-to-velocity response.

The first complete small-signal parameter projection available in the repository is the Eminence catalogue T/S set (including (S_d=856.3\,\mathrm{cm^2}), one-way (X_{max}=3.8\,\mathrm{mm}), (M_{ms}=59\,\mathrm{g}), (C_{ms}=0.25\,\mathrm{mm/N}), (B\ell=7.7\,\mathrm{Tm}), (R_e=5.88\,\Omega) and (L_e=0.84\,\mathrm{mH})). The DATS measurements reported for two other/unspecified units are retained as separate, incomplete per-unit observations: they report (f_s,Q_{ms},Q_{es},Q_{ts},R_e) and 125 Hz sensitivity, but not the full parameter set needed for a complete model. They must not be silently combined with catalogue values and called measured drivers.

The 97 dB catalogue average sensitivity, 94.3 dB database figure and 92.5 dB DATS-pair result at 125 Hz have different or unresolved definitions/conditions and are not interchangeable gain constants. The historical slot note's (S_d\approx600\,\mathrm{cm^2}) and (X_{max}\approx5\,\mathrm{mm}) remain an unresolved source discrepancy, not an input for slot design.

The catalogue-nominal free-air LEM diagnostic has now run in the pinned electroacPy 2025.7.1 container. Complex input impedance, displacement, velocity, acceleration and volume velocity match independent evaluations of the declared lumped equations to floating-point precision. The package-derived Fs/Q/Vas values differ slightly from the rounded catalogue summary because the primitive T/S values are rounded and the package recomputes derived quantities from Mms/Cms/Sd and the selected medium.

The installed source audit confirms the LEM-to-BEM path is one-way: BEM uses a unit-surface-velocity solution, then the driver LEM velocity is applied during post-processing. The free-air driver velocity formula does not include the separately calculated radiation impedance, and the BEM solve does not feed acoustic loading back into the LEM. This is not a fully coupled voltage-driven driver/baffle model. No BEM field driven by the LEM output, physical-unit measurement or acoustic-response validation has yet been performed. The 1 V input is only a transfer-function normalisation. No baffle, loading, crossover or amplifier operating point is selected.

The next bounded question is whether the one-way free-air source plus BEM transfer is sufficient for the next declared comparison purpose, or whether a particular physical-driver question requires unit-specific impedance/acoustic measurements or a separately developed radiation-feedback coupling. Do not expand to slots, T-Bass, room/floor or crossover work by default.

PR #39 (Alpha-15A catalogue source-model basis) was merged as `0110117b5332388019c565d51e0697e882dcd58e`. Its catalogue LEM diagnostic and installed-source audit passed in CI run #21; the accepted boundary remains that this is a catalogue free-air source projection, not physical-driver validation. PR #42 (measurement and model-correspondence methodology) was merged as `655b8ac0e3841962235042df6f47dd4b90dc924d`. PR #43 (generalised radiation-pressure integration and first OB-1 impedance extraction) was merged as `5419cbdc04af15d3517d4deafb6567cb98660f34`. Its predecessor PR #41 (sphere calibration only) was closed as superseded; its calibration work is included in #43.

## OB-1 generalised radiation impedance — first numerical extraction

The first boundary-pressure integration calibration and OB-1 application are documented in [docs/validation/ob1-radiation-impedance.md](docs/validation/ob1-radiation-impedance.md). The pulsating-sphere check used a 50 mm radius, 1,142-triangle faceted mesh and four frequencies from 200 to 1,200 Hz. All GMRES solves converged; the maximum relative complex-impedance difference from the analytical sphere expression was 0.7463%. The mesh area was about 0.54% below the analytical area. This is one mesh/tolerance calibration observation, not a finite-plate accuracy bound.

The first OB-1 extraction used the existing 508 × 965.2 mm / 18 mm fixture, 25 mm target mesh and 200/250 Hz samples. The total boundary pressure from the two diaphragm source solves was integrated over physical groups 3/4 against n_z. All four source solves converged; normal orientation residual was zero; extracted impedances were 4.363872 + j35.622428 N·s/m at 200 Hz and 12.014520 + j46.739155 N·s/m at 250 Hz, with positive real parts. The two-face integrated area was 0.17056214 m², about 0.41% below 2Sd.

The catalogue free-air LEM remains the baseline. A raw-Zrad direct-addition projection was evaluated only as an uncorrected diagnostic because catalogue Mms is stated to include air load and the reference impedance convention has not been established. At 200 and 250 Hz this diagnostic changed velocity/displacement/pressure magnitudes by about 33.8% and 35.1%, respectively; these differences do not quantify the physical driver's true loading correction.

The merged PR #43 smoke run (47103293481, head `6b03997`) retains the initial numerical artefacts. The opt-in 41-point logarithmic 50–500 Hz study subsequently completed in workflow run [47120648681](https://github.com/incus-skills/open-baffle-lab/actions/runs/47120648681), commit `85997790203ffba26a1470d1f1efb7749ee62014`. All 82 source solves converged at tolerance 1e-5 (21–33 iterations; maximum final callback residual 9.9548e-6). The sampled effective reactive mass Im(Zrad)/omega rose from 23.3808 g at 50 Hz to 29.7593 g at 250.5936 Hz, then fell to 13.9714 g at 500 Hz. The full numerical record is in [docs/validation/ob1-radiation-impedance.md](docs/validation/ob1-radiation-impedance.md).

PR #44 is merged and its impedance-specific sensitivity study has completed in workflow run [47138794822](https://github.com/incus-skills/open-baffle-lab/actions/runs/47138794822), commit `0999f8c8d39c8fd84a5925cb08c5f73a87db1f50`. At 50, 250.5936 and 500 Hz, the maximum relative complex-impedance differences from the same-run 25 mm / 1e-5 baseline were 0.2414% for the 20 mm mesh, 0.4123% for the 16 mm mesh, and 0.006423% for the 25 mm / 1e-6 tolerance case. All 24 source solves converged. These are finite sampled comparisons, not formal error bounds, asymptotic convergence or absolute finite-plate accuracy; mesh/tolerance interaction was not tested. The maximum effective-reactive-mass difference was 0.1181 g for the 16 mm mesh. No physical measurements or design decision follows.

## Driver parameterisation — current architectural direction

The driver-model pipeline is intended to support three complementary parameter sources: (1) idealised, internally consistent synthetic archetypes for controlled investigation; (2) real drivers represented by traceable published data; and (3) the currently specified Alpha-15A / Beta-12LTA / FT17H projection, using available values and explicitly provisional scenarios for gaps. These are alternative parameter-set origins within a common modelling architecture, not exclusive strategies or a fixed three-way requirement. See [driver models and parameter provenance](docs/design/driver-models-and-parameter-provenance.md).

Driver electromechanical properties remain distinct from the acoustic radiation load presented by the baffle and environment. The frequency-dependent OB-1 radiation impedance is an environment/load observable, not a substitute for driver moving mass, suspension compliance or mechanical losses. Coupling must account for the reference acoustic loading condition represented by the driver parameter set; unresolved conventions remain explicit alternatives or uncorrected diagnostics rather than silently reconciled values.

Unknown or provisional parameters do not create a global pipeline stop. Execution depends on the inputs required by each requested calculation. Results must identify the parameter set, provenance, provisional assumptions and model exclusions used. Execution, parameter validation and predictive correspondence remain distinct. No common machine-readable schema, idealised values, new driver selection or physical measurement is established by this direction.

### Dependency-aware driver parameter provenance

The current driver-model direction now treats derived parameters and simulation outputs as nodes in a dependency graph, not only as entries in a static provenance table. A run's qualification follows the full dependency closure of each output: provisional inputs must remain visible in every dependent result, while calculations that do not depend on a provisional parameter need not inherit its qualification. If an input is replaced or refined, affected derived values and downstream outputs become stale relative to the new parameter set and must be recomputed; prior runs retain their original input and derivation snapshots.

Evidence origin, derivation, assumptions, uncertainty, execution state, validation scope and predictive correspondence are distinct dimensions. Sourced, measured and derived are not a single ordered quality scale. A conservative run-level summary may expose the most cautionary dependency, but must not replace the underlying lineage or collapse these dimensions into one Boolean. A derived quantity remains derived even when based on measured inputs. In particular, an effective reactive-mass quantity derived from acoustic radiation impedance is not automatically the driver's moving mass.

The initial working path is the currently specified Alpha-15A / Beta-12LTA / FT17H set with available evidence and explicit provisional scenarios for gaps. The same architecture is intended to support idealised synthetic archetypes and other real drivers with published data. These are architectural provisions, not an implemented dependency engine or run-report schema; the detailed current direction and limits are recorded in [driver models and parameter provenance](docs/design/driver-models-and-parameter-provenance.md).

## FT17H published-source parameter record

The FT17H evidence is separated into a [Fostex manufacturer specification and response-graph record](docs/measurements/published-driver-charts/fostex-ft17h/fostex-primary-source-record.md), an [independent published-measurement record](docs/measurements/published-driver-charts/fostex-ft17h/README.md), and a [parameter/model-input inventory](docs/measurements/published-driver-charts/fostex-ft17h/parameter-record.md). Fostex's current product page and owner manual specify 8 Ω nominal impedance, 96 dB/W (1 m), 5–35 kHz reproduction range, 5 kHz or higher recommended crossover, 2.6 kHz cut-off and 30 W music input; the April 2024 Fostex catalogue separately states 10 W rated input. These rating descriptions remain unreconciled. The manufacturer response/impedance graph identifies 0°/30°/60° traces and is captured by source link and axis description, but has not yet been digitised. The independent 120-point LIMP impedance digitisation remains unchanged; its phase trace is approximate and unaudited, and its cursor transcription is one displayed observation rather than DC resistance or complete electrical characterisation. The third-party ARTA spectrum-magnitude chart has been digitised to 120 interpolated samples; the separate ARTA magnitude/phase chart has 66 visible magnitude samples above its display floor, while its phase trace remains unextracted apart from the direct cursor transcription. The ARTA harmonic-distortion chart has been supplied and inspected, but its D2/D3/D4 curves have not yet been digitised and its numeric test level is unknown. Group-delay and burst-decay/sonogram charts remain unprocessed. The ARTA charts have distinct stated magnitude references and must not be combined without establishing their measurement conditions. The seven supplied chart images are now accessible as repository artifacts and embedded in their corresponding records. Direct public image URLs have still only been established for the LIMP impedance screenshot; repository preservation provides a durable retrieval route for the supplied ARTA images. No physical FT17H measurement, fitted model, crossover or design decision is established.

## FT17H published evidence — expanded inspection and source availability

All five third-party FT17H chart groups have now been supplied and visually inspected: LIMP impedance, ARTA spectrum magnitude, ARTA magnitude/phase, harmonic distortion, group delay, and the paired burst-decay/sonogram displays (the six listed displays include the two distinct magnitude charts). Inspection does not imply quantitative extraction or validation. The LIMP phase digitisation remains approximate and unaudited; ARTA magnitude/phase phase remains unextracted; harmonic D2/D3/D4 and group-delay curves are not digitised; burst-decay and sonogram remain qualitative image records. The harmonic cursor transcription includes D3 = 110.80562%, exceeding the displayed 100% distortion-axis maximum; preserve it as displayed and unresolved. The 70.13 dB magnitude cursor is consistent with the 70 dB lower magnitude-axis boundary. No project physical FT17H measurement or completed characterisation is established.

The FT17H article page has no identified downloadable `.ZMA`, `.FRD` or other numerical measurement exports. The same author reportedly provides these formats for some other drivers, including Dynaudio Esotar T330D and SEAS Excel W21EX001. This is evidence of page-level non-publication for FT17H, not proof that the author no longer holds the original acquisition data. Seven distinct published JPG chart images (LIMP impedance, ARTA spectrum magnitude, magnitude/phase, harmonic distortion, group delay, burst decay and sonogram) have been recovered, visually inspected, checksummed and committed under `docs/measurements/published-driver-charts/fostex-ft17h/source-images/`. Each chart record embeds its corresponding original image, and `source-image-inventory.md` records the seven filenames and SHA-256 identities. The duplicate distortion filename recovered from the Library was byte-identical and is not duplicated in the repository. These are rendered chart artifacts, not numerical acquisition exports. Project CSVs remain derived digitisation outputs.

The published-chart index and individual records are under [docs/measurements/published-driver-charts](docs/measurements/published-driver-charts/README.md). The measurement methodology now records interpretation provenance and the emerging capability-oriented design of our own measurement regime. Native-data preservation, machine-readable export and interoperability are candidate affordances, not equipment/software selections.

## Initial baffle placement and listening reference — 2026-12-04

A provisional spatial reference is now recorded in [initial baffle placement and listening reference](docs/design/initial-baffle-placement-and-listening-reference.md):

- The initial complete-system arrangement remains one continuous baffle carrying the Alpha-15A, Beta-12LTA and FT17H.
- The Beta-12LTA physical centre is provisionally placed at a nominal seated ear height of 1,020 mm above the floor. The estimated 960–1,070 mm interval is retained as an observation-height range, based on the supplied 6-foot listener / Stressless Large mid-recline context; these are estimates, not measured anthropometry.
- The Alpha-15A position is an open placement variable with the objective of investigating floor interaction. No height is selected and beneficial reinforcement is not assumed.
- The FT17H position remains open, to be investigated relative to the Beta-12LTA and their acoustic integration.
- Listener distance is an explicit free-field observation parameter, but no numerical value is selected. It is distinct from toe-in and can be retained when room interaction is later added.
- Anticipated hardwood plywood stock is nominally 2,440 × 1,220 × 18 mm. These are provisional stock figures, not hard constraints, finished baffle dimensions or an adopted thickness.

The record distinguishes loudspeaker geometry, observation geometry and environmental geometry. No driver coordinates beyond the Beta vertical reference, horizontal symmetry arrangement, baffle dimensions, final thickness or room configuration are selected. The earlier three-driver sweep did not use this geometry and did not model coherent acoustic summation.

## Requirements, projects and affordances

A requirement arising in one investigative context need not be fulfilled within that same project or by a single artefact. A selected project, configuration, instrument or combination of resources may provide affordances that meet the requirement wholly or partly. Keep the origin of the requirement and its relationship to the proposed fulfilment explicit and revisable: what is supported, what remains unsupported, and what constraints or dependencies the selected affordance introduces.

This distinction applies to the current paired-microphone exploration. The loudspeaker investigation may need simultaneous acoustic observations, but that does not make every such requirement an intrinsic requirement of OpenRefMic v2 or require OpenRefMic to provide the entire acquisition, synchronisation, processing and reconstruction capability. Those capabilities may be distributed across the microphone, interface, software, fixtures or other projects. A capability developed for one project's original purpose may later be useful in another context without retroactively redefining that original purpose. This is a working architectural distinction, not a fixed taxonomy or schema.

## Acoustic measurement: paired-microphone possibilities

The OpenRefMic v2 acoustic measurement path may use one microphone or a pair. A second microphone is a candidate capability, not an adopted build requirement. The possible arrangements include:

- near-field mode compensation, using two simultaneously captured positions on the same axis to suppress approximately common room/noise contributions before frequency analysis;
- unit comparison and repeatable substitution, to expose relative differences without treating agreement as proof of absolute correctness;
- simultaneous on-/off-axis or multiple-listening-position observations;
- simultaneous observations of different drivers, where the excitation and channel/position relationships make the comparison meaningful;
- comparisons along a declared listening direction for drivers mounted on a curved target surface or separate panels.

The mode-compensation approach is described by Reinhold Lutz in the [audioXpress October 2023 article](https://audioxpress.com/article/measuring-loudspeaker-spl-response-and-harmonic-distortion-at-low-frequencies). Its two-position subtraction, spacing-dependent response correction and reported performance belong to that implementation; they are not yet demonstrated for OpenRefMic v2. Struck and Temme are cited in the article for a related, distinct “Simulated Free Field Measurements” reference. The approach does not make the complete open-baffle response, room, floor or multi-driver interactions disappear.

A useful pair may require individual microphone correction data, relative sensitivity/phase knowledge, synchronous multi-channel capture, repeatable geometry and appropriate subtraction/correction processing. Whether the intended OpenRefMic electronics, interface and Linux/REW workflow can support these arrangements remains open. No second unit, circuit, fixture, processing implementation, calibration procedure or laboratory requirement has been selected. See the paired-microphone subsection in [the measurement and characterisation methodology](docs/design/measurement-and-characterisation-methodology.md).

## Alpha-15A diagnostics and motion-control possibility

Keep three purposes distinct:

- **System characterisation:** routine observations of the assembled loudspeaker, including acoustic response, distortion, directivity and time-domain behaviour through the microphone/REW path, plus electrical impedance and relevant system-level measurements. A paired-microphone mode-compensation arrangement, if used, belongs here.
- **Occasional driver diagnostics:** focused mechanical observations asking whether the Alpha-15A behaves as expected in its assembled context, such as checking unexpectedly large motion, investigating reduced mechanical activity around the crossover region, or screening dynamic behaviour. These are diagnostic measurements, not a required part of routine system characterisation. They do not replace acoustic measurements or conventional T/S extraction.
- **Active motion control:** a separate system-level possibility in which a sensor signal is used by a controller to modify amplifier drive. It is not implied by diagnostic observation.

The diagnostic sensing interface is technology-neutral: a single-ended or balanced voltage output compatible with a selected audio-interface line input (illustrative ranges include 0–5 V or ±10 V); a defined, calibrated sensitivity such as mV/g or mV/(m/s²); and a mounting or non-contact observation method that does not materially perturb the motion being investigated. Magnet or adhesive mounting and contact/non-contact sensing are possible realisations, not selected hardware. Preserve calibration, axis, geometry and processing information with the raw channel. No sensor technology, mount, acquisition hardware or diagnostic procedure is selected.

## AI skills, profiles and oe-skills — open boundary

The relationship between methodological observations, domain applications and AI skills remains deliberately unresolved. Candidate-skill emergence is distinct from the decision to stabilise, maintain or publish a skill. Recurrence, a useful distinction, a locus, a pattern or a successful application does not by itself require skill encapsulation.

A candidate skill may be useful where it offers an identifiable agent-facing contribution to observation, interpretation, investigation or action. Its scope—project-local, domain-shared or potentially terrain-independent—should be discovered through application, not assumed. General OE/MFHIS resources and local skills may relate reciprocally through use, rebinding, extension and provenance-preserving upward contribution.

The current oe-skills collection distinguishes methodological context, developing pattern language, terrain and provisional instruments. This project does not treat oe-skills as owner of every OE-related skill, a mandatory dependency or a central authority to which all project-local capabilities must be transferred. The possible compatibility between its description of skills as perturbation instruments and the emerging description of skills as importable interpretive structures remains a question for observation, not a settled equivalence or replacement definition. Profiles may compose skills, capabilities and obligations for an observer position without necessarily being skills themselves.

No open-baffle AI skill architecture, repository dependency, universal skill taxonomy or publication criterion is established.
See [MFHIS application and recursive generation](docs/mfhis-application-and-recursive-generation.md#the-emergence-stabilisation-and-scope-of-ai-skills--deliberately-open) for the provisional discussion and questions retained.

## Integration update — 2026-12-10

Three previously separate contributions have now been integrated into `main`.

### Agent ingress and FT17H reconstruction

The repository now has an expanded agent-ingress and continuation contract, plus a provisional FT17H CAD reconstruction workspace. The FT17H modelling direction is evidence-led and component-oriented: choose construction operations per physical feature according to source evidence and geometry; preserve unknowns; and distinguish CAD shape validity from reconstruction validity. The constrained mounting flange is the proposed first implementation target. The earlier revolved-envelope macro remains a workflow experiment, not the definitive reconstruction method. The horn/cage construction remains unresolved; no tractrix conformity or internal acoustic geometry is presumed.

See [the FT17H modelling strategy](docs/cad/investigations/fostex-ft17h-reconstruction/MODELLING-STRATEGY.md), [investigation state](docs/cad/investigations/fostex-ft17h-reconstruction/INVESTIGATION-STATE.md) and [latest continuation trace](docs/cad/investigations/fostex-ft17h-reconstruction/continuation/README.md).

### External capability discovery

A provisional capability-discovery catalogue now distinguishes external sources, capabilities, inferred affordances, potential applications, discovery/access mechanisms and project-local evaluation/adaptation. Its first source is the FreeCAD Scripts skill; Skillselion MCP is recorded separately as an access mechanism. Catalogue presence and source inspection do not establish correctness, compatibility, adoption or validation. The catalogue is not a mandatory search pipeline or project methodology.

See [the capability-discovery catalogue](docs/capability-discovery/README.md).

### Configuration-level geometry composition

The parameterised-baffle validation area now includes a first configuration-level composition model. It represents a candidate configuration as flat collections of identified components and explicit relationships, without inferring assembly hierarchy or ownership. Initial relationships include driver mounting, physical-realisation/target correspondence, shared-target correspondence and unresolved spatial relations. The model validates references and selected invariants across the complete collections.

This is an abstract structural layer over the existing geometry model. It does not add CAD, OCCT, mesh, BEM, portable geometry serialisation or complete frame-graph resolution, and its examples do not select physical baffle dimensions or a loudspeaker configuration. See `validation/parameterised-baffle/configuration.py` and `test_configuration.py`.

### Integration boundaries

The above are integrated repository contributions, not claims of completed physical reconstruction, measurement, acoustic validation or design selection. The older Beta-12LTA source-record and exploratory-sweep pull requests remain separate integration work and must be reconciled on their own evidence and history.

## Integration update — Beta-12LTA preliminary source evidence

The preliminary [Beta-12LTA source record](docs/design/beta-12lta-preliminary-source-record.md) now preserves the Eminence American Standard Series datasheet and the 2008 diyAudio reported two-unit average as separate parameter projections. The published values differ materially for Fs, Qms, Qes, Qts and Vas, while Re and Bl are relatively close. The available evidence does not establish the cause of the discrepancy or the identity/revision and measurement conditions of the forum units.

The forum projection is incomplete for a full frequency-dependent electromechanical model because Le is not reported. A bounded comparison conditionally derives Cms from Vas/Sd using explicitly declared medium values, then derives Mms and Rms; a Qes-based Bl calculation is retained as a consistency check, not independent validation. The limited 1 V-normalised LEM comparison uses a shared (Z_e=R_e) approximation for both Beta projections and deliberately does not import the datasheet Le into the forum set.

Both sources remain preliminary inputs for exploratory modelling, not measurements of the project's physical Beta-12LTA units. No source set is selected as representative of the physical pair, and no acoustic coupling, alignment, crossover or design decision follows.

## Integration update — three-driver exploratory sweep

The repository now contains a reproducible [three-driver exploratory frequency sweep](validation/three-driver-exploratory/README.md) for the current Alpha-15A, Beta-12LTA and FT17H evidence projections. It places the available electromechanical/source-range evidence on a common frequency axis while keeping the Alpha catalogue LEM, the two separate Beta source projections and the FT17H impedance/source records distinct.

The sweep is a 301-point logarithmic, 20 Hz–50 kHz, 1 V-normalised calculation. It reports complex electrical impedance, diaphragm velocity, displacement and volume velocity for the executable LEMs, together with FT17H digitised impedance interpolation and source-range/provisional-window flags. The Beta projections share an explicit (Z_e=R_e) approximation; the forum projection's missing (L_e) is not filled from the datasheet.

This is an exploratory free-air LEM and source-range comparison, not a predictive three-way acoustic model. It does not include baffle transfer, OB-1 radiation feedback, coherent acoustic summation, crossover, acoustic phase/time alignment, room/floor effects or physical-unit measurements. The 1 V value is a transfer-function normalisation, not an amplifier operating point. See the run record and its explicit limits in [the sweep documentation](validation/three-driver-exploratory/README.md).

The reconciled branch's GitHub Actions run completed successfully: the pinned acoustic environment built, the exploratory sweep executed and the CSV/JSON artifacts were retained. This validates execution of the declared workflow and script in that environment; it does not validate the model against a physical loudspeaker.


## FT17H constrained mounting-flange work — 2026-12-10

The original Fostex FT17H dimension drawing was recovered from the user's Library and inspected directly. The flange plan is drawing-defined as Ø87 mm with four Ø4.5 mm outer mounting holes on a Ø76 mm PCD. The diagonal arrangement yields calculated centre coordinates (±26.8700577, ±26.8700577) mm. The adopted CAD frame places the sketch plane at the flange front face (Z=0), with positive Z rearwards.

The flange thickness is not dimensioned. The earlier raster interpretation of approximately 3.0 mm is retained only as a provisional Pad length. The three inner fixing features remain distinct from the four outer holes; their count and 120° relationship are visible, but their exact geometry is unresolved.

A first native Sketcher/PartDesign flange macro has been authored on branch `investigation/ft17h-constrained-mounting-flange`. It has not yet been executed in FreeCAD; no new FCStd or CAD-validity result is claimed. The horn/cage, rear housing, cover ring, screw joint and driver internals remain outside this model.

During this work, an audit of the live `main` tree found the CAD workspace files introduced by merged PR #58 absent from `main`, despite the merge commit being an ancestor. The branch restores the 21 original CAD/methodology/registration artifacts from the exact PR #58 merge tree and adds the constrained flange work. This restoration is included so the repository's navigation and continuity records remain usable; it does not alter the earlier modelling decision.


## FT17H image-led parametric reconstruction — current position (2026-12-10)

The FT17H reconstruction has moved from the flange-only implementation into cross-source, component-oriented geometry reconstruction. The user has executed the constrained flange macro in FreeCAD 1.1.3 and reported a fully constrained sketch, valid non-null one-solid Pad and analytical volume agreement for the macro's current 3.0 mm Pad. These observations establish limited CAD construction validity, not physical dimensional conformance. The flange thickness remains unresolved; a drawing-scale estimate near 4 mm is provisional and must not yet replace the macro Pad.

The assembled photograph `fostex_ft17h-ldsound.ru-1.jpg` and isolated phase-plug photograph `fostex_ft17h-phase-plug.jpg` are available in the user's Library but not committed to Git. The assembled image distinguishes the aluminium cover (user-supplied Ø44 mm ID, Ø65 mm OD), a raised horn-mouth rim proud of the cover, the recessed acoustic passage and the phase-plug assembly. The isolated image shows a bullet, three supports and an outer carrier/ring. Keep these features separately identifiable. The cover's Ø44 mm inner boundary must not be assumed to be the acoustic mouth.

The outer flange holes are drawing-defined Ø4.5 mm through holes. The user confirms cylindrical counterbores and non-tapered screw heads; counterbore diameter/depth remain unresolved and should be represented as provisional geometry when useful. Do not infer a fastener standard.

**Placeholder modelling principle:** an identifiable feature with estimated or unresolved dimensions remains valuable in a parametric model. Represent it with editable placeholder parameters; retain provenance, status, uncertainty and dependencies; propagate provisional status to dependent geometry; and use unresolved parameters to produce a concrete measurement list. Do not omit supported features merely because exact values are unavailable.

Earlier image estimates of phase-plug boundary Ø16.8 mm, throat boundary Ø19.2 mm and apparent mouth Ø43 mm are not accepted dimensions. The apparent 43 mm circle may be the cover's Ø44 mm ID. The circular tractrix depth of about 11.8 mm is conditional on unconfirmed inputs only; the earlier area-equivalent-annulus result is not a valid horn-depth estimate. Retain tractrix as a separate testable hypothesis, not the asserted stock profile.

For the oblique assembled photograph, register the flange plane first using its perimeter and four mounting locations. Register the cover, raised mouth and recessed throat as separate depth levels because parallax prevents one planar correction from aligning all of them. Use the orthographic drawing for axial constraints and the isolated phase-plug image for topology/correspondence rather than unscaled dimensions.

A separate parametric phase-plug scaffold has now been authored as a FreeCAD macro and documented; it creates distinct bullet, three-support and carrier Bodies from generic scaffold-only parameters. The user has executed the macro and reports that it runs and generates a good first approximation of the phase plug, supporting ring and arms. This is qualitative confirmation that the component scaffold is useful, not dimensional validation; generic numeric defaults remain scaffold-only. Next compare the generated geometry with the isolated and installed photographs and refine parameters through registration. Place it provisionally relative to the throat and derive the annular passage from the independently represented phase-plug and horn-wall boundaries. The measurement plan is part of the model's output, not a later activity.

See [FT17H investigation state](docs/cad/investigations/fostex-ft17h-reconstruction/INVESTIGATION-STATE.md), [model-input inventory](docs/cad/drivers/fostex-ft17h/model-input-inventory.md), [measurement plan](docs/cad/investigations/fostex-ft17h-reconstruction/measurement-plan.md), and the [latest continuation trace](docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-10-image-evidence-and-placeholder-modelling.md).


## FT17H drive-unit registration update — 2026-12-10

The user identified a cross-image registration relationship: the three fixing holes in `fostex_ft17h-bare-drive-with-phase-plug.jpg` correspond to the three hidden front-case fixing locations. The companion `fostex_ft17h-bare-drive-without-phase-plug.jpg` exposes the dome/carrier registration indentation and nominal 16 mm voice-coil gap. The three-hole correspondence transfers the drive-unit frame into the front-case frame; the 16 mm feature can provide a local image scale after its exact pixel boundaries are selected.

Added the [FT17H drive-unit registration specification](docs/cad/drivers/fostex-ft17h/drive-unit-registration.md) and [reference-only FreeCAD macro](docs/cad/drivers/fostex-ft17h/freecad/build_ft17h_drive_unit_registration.FCMacro). The macro includes the three landmarks, prior drawing-raster pattern radius (~7.1 mm), independent centre offsets, nominal Ø16 mm reference and scaffold-only circles for the indentation and drive envelope. The macro is authored but not yet executed. Exact calibration edges, image coordinates, drive-unit outer diameter, indentation diameter and registration residuals remain unresolved. Do not treat generic scaffold circles as estimates or force the two patterns into exact coincidence.


The drive-unit registration macro has now been executed successfully by the user in FreeCAD. Reported display: two concentric dotted circles and three equally spaced fixing-landmark markers. The source defines three concentric construction circles (Ø16 mm nominal reference, Ø22 mm indentation scaffold, Ø50 mm drive-envelope scaffold); why only two were reported visible is unresolved. This is a macro-execution result only. Calibration-edge selection, image digitisation, derived diameters and registration residuals remain pending.


## FT17H component-oriented CAD assembly — 2026-12-11

- Active work is in draft PR [#62](https://github.com/incus-skills/open-baffle-lab/pull/62), titled **Build FT17H component-oriented FreeCAD assembly**.
- The new `docs/cad/drivers/fostex-ft17h/freecad/build_ft17h_component_assembly.FCMacro` builds separate flange and aluminium-cover solids, external reference surfaces for the front case and rear housing, separate phase-plug bullet/support/carrier objects, and distinct construction references for the drawing-visible central three-feature pattern (~7.1 mm radius), the photo-registered driver-to-horn screw pattern (~24.7 mm radius) and the raised horn-mouth rim.
- The cover uses user-scaled Ø65 mm OD, Ø41.5 mm ID and 7.1 mm axial section height. The upper bevel height is 0.8 mm (user clarification); 1.3 mm radial run and top-land width remain raster-derived provisional inputs. The rejected constant-thickness trapezoid macro has been removed from the active branch.
- The Ø41.5 mm flange aperture is a provisional interface assumption derived from the cover ID. Flange thickness, case stations, screw-pattern radius and horn-rim station remain provisional. Front-case/rear-housing are zero-thickness external surfaces; internal horn passage, wall thickness, dome and motor internals are not modelled.
- The drawing's 49.5 mm overall-depth and 38.5 mm rear-depth relations are retained. Current provisional stations imply 49.2 mm, leaving a 0.3 mm closure discrepancy; it is recorded rather than forcing a drawing-stated dimension to fit.
- The assembly macro has passed Python syntax checking outside FreeCAD. FreeCAD 1.1.3 execution, shape validity, save/reopen and drawing-overlay comparison remain pending. See [component assembly reconstruction](docs/cad/drivers/fostex-ft17h/component-assembly-reconstruction.md) and the [2026-12-11 continuation trace](docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-11-component-assembly-reconstruction.md).
