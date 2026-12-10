# Open Baffle Lab

An engineering workspace for the design, modelling, measurement and fabrication of an open-baffle loudspeaker system.

The project brings together driver characterisation, baffle geometry, electroacoustic modelling, acoustic simulation, crossover development and prototype evaluation. It also preserves the reasoning and provenance behind design decisions so that work can be continued across sessions and by different contributors or AI agents.

## Current system concept

The initial system concept is a three-way open-baffle loudspeaker using:

- **Bass:** Eminence Alpha-15A
- **Midrange:** Eminence Beta-12LTA
- **Treble:** Fostex FT17H horn tweeter

The intended development is staged:

1. A passive three-way system driven by an EL34 push-pull amplifier.
2. A hybrid arrangement in which the Alpha-15A receives a dedicated T-Bass/network and TPA3255 amplifier, while the EL34 continues to drive the midrange and tweeter.
3. A fully active system with independently amplified drivers and an active crossover, potentially DSP-based.

These are design intentions, not validated configurations. In particular, the T-Bass topology, electrical loading, crossover alignments, amplifier interfaces and acoustic integration remain subjects for engineering work. The initial three-way arrangement is an experimental projection, not a fixed driver-count requirement for the wider full-range objective.

## How to navigate the project

Start with:

1. [AGENTS.md](AGENTS.md) — working conventions for contributors and AI agents, including the adopted diagram policy.
2. [PROJECT-STATE.md](PROJECT-STATE.md) — current project state, knowns and uncertainties.
3. [PROGRESS.md](PROGRESS.md) — chronological continuity trace and next entry point.
4. [docs/design/three-way-open-baffle.md](docs/design/three-way-open-baffle.md) — initial system concept and development stages.
5. [docs/design/baffle-geometry.md](docs/design/baffle-geometry.md) — baffle geometry rationale and open questions.
6. [docs/design/initial-baffle-placement-and-listening-reference.md](docs/design/initial-baffle-placement-and-listening-reference.md) — provisional driver placement, listener reference and nominal material information.
7. [docs/interface-contracts-and-subsidiarity.md](docs/interface-contracts-and-subsidiarity.md) — provisional cross-terrain methodology, acoustic interface contracts and subsidiarity of compensation.
8. [docs/mfhis-application-and-recursive-generation.md](docs/mfhis-application-and-recursive-generation.md) — provisional account of MFHIS application within the project, downward reconstruction, upward generative recursion, loci and cross-terrain contributions.
9. [docs/investigation-sufficiency.md](docs/investigation-sufficiency.md) — provisional guidance on bounded investigation, comparison and reconstructive sufficiency.
10. [docs/design/solver-validation-case.md](docs/design/solver-validation-case.md) — first bounded acoustic solver-validation case for finite open-baffle radiation.
11. [docs/simulation-environment.md](docs/simulation-environment.md) — CPU-first acoustic environment, container image and workflow.
12. [docs/resources.md](docs/resources.md) — external research, publications and software discovery index.
13. [docs/capability-discovery/README.md](docs/capability-discovery/README.md) — provisional catalogue of external capabilities, affordances and discovery/access mechanisms.
14. [docs/design/measurement-and-characterisation-methodology.md](docs/design/measurement-and-characterisation-methodology.md) — provisional procedure connecting simulation, physical characterisation and as-built system observations.
15. [docs/validation/ob1-radiation-impedance.md](docs/validation/ob1-radiation-impedance.md) — first analytical sphere calibration and OB-1 generalised radiation-impedance extraction, with interpretation limits.
16. [docs/design/driver-models-and-parameter-provenance.md](docs/design/driver-models-and-parameter-provenance.md) — provisional architecture for idealised, published and currently specified driver parameter sets, with provenance and uncertainty.
17. [docs/measurements/published-driver-charts/README.md](docs/measurements/published-driver-charts/README.md) — continuity index for published driver-chart evidence, digitisation and source records.
18. [docs/cad/README.md](docs/cad/README.md) — provisional CAD reconstruction workspace, methodology, driver models and investigation entry points.

19. [validation/three-driver-exploratory/README.md](validation/three-driver-exploratory/README.md) — preliminary three-driver electromechanical frequency sweep, separate from predictive acoustic and crossover modelling.
The repository is being established incrementally. Existing notes and reference material should be inventoried and migrated with their provenance intact; the initial structure does not imply that all proposed directories already contain validated material.

## Evidence and design status

The project distinguishes:

- **Source data:** manufacturer documentation, published measurements and other traceable references.
- **Measured:** results obtained from an identified physical measurement setup.
- **Calculated:** results derived from stated inputs and assumptions.
- **Modelled:** outputs from a specified simulation or model.
- **Hypothesis:** a proposed explanation or design expectation awaiting verification.
- **Decision:** an explicitly adopted project choice, with scope and rationale.
- **Open question:** an unresolved matter that may affect the design.

A calculation or simulation is not automatically a measurement, and a plausible design recommendation is not an accepted project decision.

## Contributing

Before changing technical conclusions, read [AGENTS.md](AGENTS.md) and the relevant source documents. Preserve earlier reasoning where it remains useful, identify corrections explicitly, and record unresolved issues rather than silently converting uncertainty into certainty.