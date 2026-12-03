# Initial continuous-baffle model baseline

## Purpose

Define a controlled starting point for the first complete-system acoustic model. This is a modelling baseline, not a construction drawing or a final design decision.

## Reference system

All three drivers are mounted on one continuous baffle:

| Band | Driver | Initial mounting |
|---|---|---|
| Bass | Eminence Alpha-15A | Open-baffle mounting at a lower position to be defined |
| Midrange | Eminence Beta-12LTA | Same continuous baffle; coordinates to be defined |
| Treble | Fostex FT17H | Same continuous baffle; coordinates and orientation to be defined |

The initial model should preserve a common baffle geometry and driver coordinate system. Driver positions should be parameters, not hard-coded assumptions buried in a CAD model.

## Bass geometry cases

### Case A — Flat open-baffle reference

Mount the Alpha-15A directly to the continuous baffle. The rear of the driver is open; there is no slot, channel or cavity added around the bass driver beyond the finite baffle itself.

This is the reference against which any bass-loading modification is compared.

### Case B — Slot-loaded bass variant

Retain the continuous baffle carrying all three drivers, but introduce a defined slot-loading structure associated with the Alpha-15A.

The topology is deliberately left open at this stage. Before modelling, specify:
- whether the slot is in front of, behind, or around the driver;
- whether the arrangement is front-only slot loading or constrains both front and rear radiation;
- slot width, length, depth and cross-section;
- cavity volume and boundaries;
- opening/termination geometry;
- driver orientation and position relative to the slot;
- intended radiation path and which surfaces are rigid.

Do not transfer numerical dimensions or performance claims from the historical H-frame/SLOB note without checking its sources and the exact geometry. In particular, do not assume that slot loading changes far-field dipole roll-off in the same way as it changes the driver's acoustic loading.

### Deferred Case C — Alpha-15A H-frame

An H-frame around the Alpha-15A is a separate alternative implementation to revisit after the continuous-baffle reference and slot-loaded variant have been defined. Do not combine it with Case B by default or import its cavity resonance/crossover assumptions into the initial model.

### Deferred Case D — Separate baffles

Mounting the bass, midrange and/or tweeter on separate baffles is another later implementation branch. It changes relative geometry, edge diffraction, acoustic-centre relationships and potentially room interaction; it is not the first reference case.

## Modelling sequence

1. **Geometry sanity check:** establish the continuous baffle outline, thickness, material assumptions, driver cut-outs, coordinates and orientations.
2. **Driver source models:** collect defensible complex impedance and acoustic source data for each driver. Keep manufacturer data, independent measurements and model-derived data distinguishable.
3. **Single-driver baffle runs:** evaluate each driver in the shared geometry separately to understand its contribution and identify numerical/model limitations.
4. **Complex acoustic combination:** combine driver responses only after their coordinate systems, phase references, acoustic centres and normalisation are consistent.
5. **Crossover exploration:** apply candidate electrical transfer functions and assess the resulting complex acoustic sum. Do not choose passive component values from nominal impedance alone.
6. **Bass comparison:** repeat the Alpha-15A analysis for the explicitly defined slot-loaded geometry. Compare response, phase, impedance, excursion, slot/cavity modes and radiation pattern against Case A.
7. **Sensitivity and validation:** vary key dimensions and compare model outputs with an appropriate measurement or independently established reference.

## Required outputs

For each case, retain:
- source geometry and parameter values;
- driver data source, revision and measurement conditions;
- solver and version;
- mesh settings and convergence evidence;
- boundary conditions and radiation formulation;
- complex pressure over frequency and angle;
- front/rear and horizontal/vertical polar results;
- phase and group delay where meaningful;
- electrical impedance and excursion where modelled;
- limitations, unresolved assumptions and validation status.

A plotted on-axis magnitude response alone is not sufficient to establish the model's adequacy for crossover or dipole integration.

## Parameters not yet selected

- Baffle width, height, outline and thickness.
- Baffle material and structural properties.
- Driver cut-out dimensions, coordinates, orientation and mounting details.
- Listening-axis reference and intended listening distance.
- Floor, wall and rear-clearance conditions for any room-related model.
- Slot-loading topology and all slot/cavity dimensions.
- Crossover frequencies, filter alignments, polarity and delay.
- Whether the first model includes the passive electrical networks or initially treats each driver as an acoustic source.

## Scope boundary

The first objective is to obtain a traceable, internally consistent model of the continuous-baffle three-way system. The model should reveal which questions can be answered with the selected tools and which require measurements or a more capable solver. It is not a requirement to settle the final bass loading, crossover or physical construction in this first pass.


## Historical slot-loading note: input discrepancy

The inherited [H-frame and slot-loading note](../h-frame_vs_slot-loading.md) proposes a front slot area of roughly 150–225 cm², described as one-quarter to one-third of the Alpha-15A's Sd, and refers to approximately 5 mm linear Xmax. The repository's current [Alpha-15A parameter note](../eminence_alpha-15a_TS.md) lists Sd = 856 cm² and one-way Xmax = 3.8 mm.

Those inputs do not agree. In particular, 150–225 cm² is approximately 17.5–26.3% of 856 cm², not one-third; 200 cm² is approximately 23.4%. The inherited slot-area rule therefore cannot be adopted as a design target without resolving the source data and re-deriving the geometry. This is a source-consistency warning, not a replacement slot-area recommendation.

The Alpha-15A parameter note itself combines manufacturer specifications and independent measurements; record the exact parameter source and measurement conditions when preparing the model. Do not treat the nominal data table as a substitute for checking the manufacturer datasheet or measuring the actual driver.


## Candidate solver assessment

The first bounded acoustic validation case is now described in [solver-validation-case.md](solver-validation-case.md). It separates an analytical radiator check from the finite open-baffle dipole test, and keeps prescribed diaphragm velocity separate from the later Alpha-15A electromechanical model.


See [ElectroacouPy BEM suitability assessment](../research/modelling/electroacoupy-bem-assessment.md). The published documentation makes it a promising candidate for exterior radiation and diffraction, but open-baffle two-sided diaphragm radiation, finite-thickness edge representation, phase-consistent multi-driver summation and slot/cavity coupling still require explicit validation.


## Published geometry reference for a first candidate

Martin J. King's [Designing a Passive Two Way Open Baffle Speaker System, Part 1](https://www.quarter-wave.com/OBs/OB_Design_Part_1.pdf) documents an Alpha-15A reference design on a **20 in × 38 in** baffle. In that two-way example, the Alpha-15A centre is 10 in above the bottom edge; the Fostex FE103E centre is 32 in above the bottom edge and 2 in off the baffle centreline. The article's stated revision is 5 October 2022.

This is a useful published geometry to reproduce as a reference case or starting point for a parameter sweep, not a design prescription for this three-way system. The FE103E is not the Beta-12LTA, and the addition of the FT17H changes the upper driver layout, spacing, edge relationships and polar integration. Do not copy the two-way driver coordinates as the final three-way arrangement.

The same article explicitly treats the driver, finite baffle, floor reflection and crossover as a combined system, and cautions against relying on a baffle response curve without complex system summation. Its calculations and results are specific to its own geometry, drivers, listening axis and assumptions.


## Alpha-15A source-model basis

The first provenance-separated Alpha-15A small-signal source formulation and its evidence limits are recorded in [Alpha-15A driver-source model](alpha-15a-source-model.md). Keep the manufacturer catalogue projection distinct from the incomplete DATS measurements reported for two units and from future measurements of the actual project driver(s). The acoustic surface-velocity representation remains separate from the electromechanical model and from the baffle/radiation environment. No driver-coupled result or design choice follows from this documentation.

## Driver parameter sets

The driver-source stage is intended to support idealised archetypes, real drivers with published data, and the currently specified physical drivers with explicit provisional gaps. These are complementary parameter-set origins, not a fixed driver-count taxonomy. See [driver models and parameter provenance](driver-models-and-parameter-provenance.md) for the current architecture and parameter-status distinctions. Keep driver electromechanical properties separate from the acoustic radiation load presented by each baffle/loading environment.
