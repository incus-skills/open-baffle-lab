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

### Initial physical arrangement

The initial model will use **one continuous baffle carrying all three drivers**. This is the reference arrangement for the first complete-system model; dimensions, outline, driver coordinates, orientation and mounting details remain to be established.

The initial bass comparison will consider:
- a conventional flat open-baffle mounting for the Alpha-15A; and
- a slot-loaded bass variant integrated with the continuous-baffle concept.

The exact slot-loading topology and geometry are not yet defined. Do not silently equate this variant with an H-frame or assume the dimensions and behaviour in historical notes apply.

Separate baffles and an Alpha-15A H-frame are alternative implementations to revisit after the initial continuous-baffle model is understood. They are not part of the first reference geometry.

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

The first complete-system model should establish the continuous flat-baffle reference before adding slot-loading complexity. Keep the driver models, baffle geometry, slot geometry, crossover network and room/boundary conditions separately identifiable so that their effects can be compared. No simulation pipeline or model has yet been declared validated by this repository initialisation.

## Evidence status

- The repository now contains the previously missing EnABL, whizzer-treatment and ribbon-press notes reported in the initial local inventory.
- Their presence does not establish their technical correctness, provenance or applicability to this system.
- The inherited `baffle-geometry.md` and several historical working notes contain hypotheses and claims that require technical review. They are not accepted design specifications.
- No physical prototype measurements or validated acoustic simulation results are recorded here.

## Active work

- Establish a reproducible continuous-baffle reference model.
- Define the Alpha-15A slot-loading variant sufficiently to model it as a controlled comparison.
- Establish candidate dimensions and driver coordinates without assuming them from inherited simplified estimates.
- Check that the modelling workflow represents two-sided radiation, finite baffle geometry and any slot/cavity surfaces adequately.
- Characterise driver integration before committing crossover targets or topology.

## Decisions

- **Initial model arrangement:** one continuous baffle carrying Alpha-15A, Beta-12LTA and FT17H.
- **Initial bass comparison:** flat open-baffle Alpha-15A versus a not-yet-specified slot-loaded bass variant.
- **Deferred alternatives:** separate baffles and an Alpha-15A H-frame.

No final baffle dimensions, driver coordinates, slot geometry, crossover frequency/alignment, driver polarity, component values, amplifier connection topology or ribbon replacement decision is established by this state record.

## Resume point

Start with [the initial continuous-baffle model baseline](docs/design/initial-model-baseline.md) and [issue #1](https://github.com/incus-skills/open-baffle-lab/issues/1). Establish geometry and model capability before selecting dimensions or crossover order.