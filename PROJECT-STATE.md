# Project state

_Last updated: 2026-12-01_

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

| Band | Driver | Current experimental role |
|---|---|---|
| Bass | Eminence Alpha-15A | Open-baffle low-frequency driver |
| Midrange | Eminence Beta-12LTA | Midrange |
| Treble | Fostex FT17H | Horn tweeter |

This component set is an initial means of investigating the ecology and establishing the modelling, measurement and reconstruction process. It is not the identity of the project or a predetermined production configuration. Alternative components may produce other projections while preserving, revising or replacing relevant relationships and contracts.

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
- Characterise the Beta-12LTA/FT17H transition before deciding whether an alternative tweeter is needed.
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

Continue developing the two separate questions:

1. What is the MFHIS investigation framework that allows open-baffle-lab to be investigated as a recursive design ecology?
2. What is the role of documentation within the observational ecology (OE) that supports that investigation?

Keep the OE, traversal discipline and documentation discipline connected but distinct. Investigate what must be observed and what must remain reconstructable before deciding how the repository should represent it. Do not prematurely turn the framework into a filing system.

### Engineering model re-entry

Start with [the initial continuous-baffle model baseline](docs/design/initial-model-baseline.md) and [issue #1](https://github.com/incus-skills/open-baffle-lab/issues/1). Establish geometry and model capability before selecting dimensions or crossover order.
