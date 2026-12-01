# Project state

_Last updated: 2026-12-01_

## Purpose

Develop and document an open-baffle loudspeaker system through driver characterisation, baffle design, electroacoustic modelling, acoustic simulation, crossover development, fabrication and measurement. Preserve the reasoning and provenance needed for the work to be reconstructed and continued across sessions.

## Current system concept

The current concept is a three-way system:

| Band | Driver | Current role |
|---|---|---|
| Bass | Eminence Alpha-15A | Open-baffle low-frequency driver |
| Midrange | Eminence Beta-12LTA | Midrange |
| Treble | Fostex FT17H | Horn tweeter |

The exact physical baffle arrangement, driver positions, dimensions and whether the drivers share one continuous baffle or use separate baffles have not yet been established in this state record.

## Intended development stages

1. **Initial:** passive three-way crossover, driven by an EL34 push-pull amplifier (approximately 34 W is the working estimate, not a verified amplifier specification).
2. **Hybrid:** Alpha-15A on a dedicated T-Bass transformer/network and TPA3255 amplifier; EL34 continues to drive Beta-12LTA and FT17H through a passive network.
3. **Active:** independently amplified drivers with active crossover, potentially DSP-based.

These stages describe an intended progression. The T-Bass topology, amplifier interfaces, loading, crossover alignments and acoustic performance are not yet validated.

## Research lineage

### Baffle and crossover integration

Baffle geometry is being considered as an acoustic part of the system, not merely a mechanical mounting panel. The Alpha-15A/Beta-12LTA integration and the Beta-12LTA/FT17H transition are important investigations. Characteristic dipole behaviour, finite-baffle diffraction, driver directivity, relative acoustic centres, phase and off-axis integration need to be examined together.

### Alternative tweeter contingency

Ribbon diaphragm fabrication research originated as a contingency investigation prompted by anticipated difficulty integrating the Beta-12LTA with the FT17H. It is not a predetermined replacement decision. The FT17H transition should first be characterised in frequency response, directivity, vertical spacing/lobing, phase/time alignment, distortion and listening evaluation.

The ribbon branch includes diaphragm pressing and material/pattern exploration. The broader idea of a parameterised transducer motor applicable to microphones, headphones and loudspeaker tweeters is exploratory scope expansion, not an established requirement for this loudspeaker project.

## Modelling direction

The contemplated toolchain includes driver/electrical models, CAD geometry, Gmsh meshing and BEM acoustic radiation analysis. Hornresp may be useful for suitable one-dimensional driver/loading investigations but is not a general arbitrary-baffle diffraction solver. Any proposed solver workflow must be checked against its actual support for two-sided dipole radiators, finite-thickness baffles, edges and multiple radiating surfaces.

No simulation pipeline or model has yet been declared validated by this repository initialisation.

## Evidence status

- The existing working directory reportedly contains research notes, driver data, PDFs, software references and ribbon fabrication material.
- Those local files have not been migrated or inspected in this session.
- The supplied `baffle-geometry.md` is inherited working material containing hypotheses and claims that require technical review. It is not an accepted design specification.
- No physical prototype measurements or validated acoustic simulation results are recorded here.

## Active work

- Establish repository continuity and contribution conventions.
- Inventory and migrate the existing research corpus with provenance.
- Review the baffle geometry and dipole-response rationale.
- Establish the physical baffle arrangement and initial geometric constraints.
- Characterise driver integration before committing crossover targets or topology.

## Decisions

No final baffle geometry, crossover frequency/alignment, driver polarity, component values, amplifier connection topology or ribbon replacement decision is established by this state record.

## Resume point

Start with the baffle-geometry investigation issue and compare the inherited claims against a defined acoustic model. Do not select dimensions or crossover order from the simplified characteristic-frequency argument alone.
