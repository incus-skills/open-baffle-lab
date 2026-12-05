# Measurement, characterisation and model correspondence methodology

_Status: initial working methodology, open to revision_  
_Started: 2026-12-03_

## Purpose

This document records how the project intends to connect simulation with the physical systems being simulated, and how observations from those systems return to inform subsequent models and design projections.

The aim is not to declare a fixed laboratory standard or a complete test specification. It is to develop a transparent, reviewable and reproducible procedure that becomes more capable as the investigation exposes a need or a worthwhile improvement. Greater metrological rigour, formal calibration, uncertainty budgets, repeatability studies or standards-based methods can be introduced where they materially improve the evidence or enable a particular comparison.

The methodology itself remains an object of investigation. A measurement may challenge a model, but it may also reveal that the measurement arrangement, calibration, parameter extraction or comparison procedure needs revision.

## The correspondence loop

The central concern is correspondence between a model and the physical object or configuration represented by that model. A useful traversal is:

1. **Declare the model projection.** Identify the driver/source representation, geometry, interfaces, loading, crossover, excitation, environment and observation domain relevant to the question.
2. **Identify the corresponding physical configuration.** Record which actual driver units, enclosure/baffle, mounting, crossover, amplifier, wiring, room and measurement arrangement instantiate those model elements.
3. **Establish the measurement chain.** Record the instruments, interfaces, calibration data, corrections, fixtures and settings that transform physical behaviour into recorded data.
4. **Characterise under comparable conditions.** Choose excitation and observations that correspond to the model quantities and boundary conditions as closely as practicable. Where they cannot be matched, make the difference explicit.
5. **Preserve raw observations and transformations.** Retain source data, calibration records, processing steps, derived quantities and their provenance.
6. **Compare without collapsing the difference.** Examine agreement and disagreement in the relevant quantities and domains. Distinguish parameter differences, physical departures, measurement limitations and model-form limitations where the evidence permits.
7. **Reconstruct and reorient.** Update the model, the physical description, the measurement method or the question when observations make that useful. Preserve the lineage from the previous projection and explain which comparisons remain valid.

This is a revisitable relationship, not a mandatory linear lifecycle. Simulation may guide what should be measured; measurement may expose missing model structure; a revised model may suggest a more discriminating measurement.

## Calibration, characterisation and conformance

These terms describe related but distinct activities:

- **Calibration** establishes or checks the relationship between a measurement chain and a reference, or checks a defined part of that chain. Calibration evidence has a scope: calibrating a microphone does not calibrate an electrical impedance fixture, and calibrating an input channel does not automatically calibrate the complete acoustic measurement path.
- **Characterisation** describes the behaviour of a component or configuration under declared conditions. It may include measured quantities and derived parameters, but the derivation and assumptions must remain visible.
- **As-built conformance and system verification** describe how the realised physical configuration corresponds to its intended or modelled configuration, and how the complete system behaves. Here *conformance* means correspondence to the declared design projection and interfaces; it does not imply certification against an external laboratory or product standard.

A result in one category does not automatically establish the others. A successful instrument check does not validate a driver model; a plausible T/S fit does not establish acoustic response on a particular baffle; agreement at one microphone position does not establish system-wide acoustic integration.

## Measurement chain and calibration records

For each measurement family, retain enough information to reconstruct the path from physical quantity to recorded value. This may include:

- instrument and interface identity, hardware revision and relevant configuration;
- channel routing, input/output settings, gain, loading and sample-rate or acquisition settings;
- reference standards or calibration devices, their stated accuracy and calibration provenance where available;
- calibration measurements, correction files and the exact revisions applied;
- fixture, cable, adapter and sense-element details where they affect the result;
- software name/version, measurement procedure, processing options and exported settings;
- environmental conditions where they may materially affect the quantity;
- repeat measurements or checks that expose drift, noise, repeatability or setup sensitivity.

Not every early experiment needs a formal calibration certificate or a complete uncertainty budget. The record should nevertheless distinguish a known calibration, an in-session reference check, a nominal instrument specification and an unverified assumption. Where a limitation could change the interpretation, record it and decide whether a better check is worthwhile.

## Driver electrical and electromechanical characterisation

The initial driver characterisation is intended to establish a model of the actual physical unit rather than indefinitely relying on a catalogue projection.

For the Alpha-15A, the current plan is to use REW on Linux for electrical impedance and T/S-related measurements, with a suitable soundcard/interface arrangement and a calibrated, non-inductive sense resistor. The exact fixture, channel calibration, resistor value and procedure remain to be established and verified before treating the resulting parameters as measurements.

A free-air impedance measurement is a starting observation. A second measurement using a known added mass or a suitably characterised sealed volume may support parameter extraction. Preserve the raw complex impedance traces and the inputs used by the extraction. If REW air-load compensation or another correction is applied, retain both the uncorrected result and the corrected result, identify the option and version, and treat it as a calculation convention rather than independent evidence of the manufacturer's parameter convention.

In particular, preserve the distinction between published Mms, alternative reported Mmd values and any air-load correction. Do not add or subtract a radiation-mass term from catalogue Mms until the measurement convention and reference model are sufficiently established. The present ambiguity is recorded in [the Alpha-15A source-model note](alpha-15a-source-model.md).

For each physical driver, record its identity and condition, orientation/support, measurement level, temperature and other relevant environmental conditions, fixture details, raw traces, fitted parameters, fit method and any repeated observations. Derived T/S values should remain traceable to the observations and assumptions from which they were obtained.

## Driver acoustic characterisation

The planned OpenRefMic v2 with REW on Linux is an intended acoustic measurement arrangement, not yet a completed calibration or measurement. OpenRefMic provides a measurement microphone; it does not replace the electrical impedance fixture. Retain the individual microphone's correction/calibration data and the applicable interface and acquisition settings rather than assuming nominal sensitivity alone establishes absolute SPL.

Acoustic characterisation may include, as relevant to the investigation:

- frequency response and sensitivity under declared excitation and reference conditions;
- phase and timing information, including the reference convention and any delay treatment;
- angular response and directivity in declared planes and positions;
- distortion and level dependence;
- near-field and far-field observations where each is appropriate;
- repeatability and sensitivity to microphone position, gating/windowing and environment.

The measurement arrangement should be chosen in relation to the modelled quantity. A gated free-field-like response, a ground-plane measurement, a near-field measurement and an in-room response are not interchangeable observations. If measurements are combined or transformed, preserve the individual source traces, the merge or correction method, and the frequency/domain over which the transformation is considered meaningful.

For each run, record microphone position and orientation relative to a physical reference, distance, height, angle, driver polarity, excitation signal and level, acquisition window/gate, room and boundary conditions, and any applied corrections. The exact set of required fields can grow as practical experience reveals which conditions materially affect comparison.

## Baffle, loading and configuration characterisation

A driver does not have one acoustic response independent of its mounting and environment. Characterisation should therefore distinguish, where relevant:

- the unmounted or reference driver observation;
- the driver mounted in a defined baffle or test fixture;
- the complete baffle/loading arrangement;
- the assembled multi-driver system;
- the system in a declared placement and room.

Record the physical geometry that corresponds to the simulation: dimensions, thickness, material where known, edge treatment, apertures, slots/cavities, driver cut-outs, mounting details, driver coordinates and orientation. Record deviations from nominal CAD rather than silently treating the CAD model as the as-built object.

The existing OB-1 work concerns an idealised rigid finite plate and area-equivalent flush piston with prescribed velocity. It does not characterise the physical Alpha-15A cone/surround, a completed baffle, floor/room interaction or a slot-loaded configuration. Those boundaries must remain visible when selecting measurements for comparison.

## Crossover and multi-source integration

When crossover and multi-driver integration become the subject of measurement, characterise each source in the relevant physical arrangement as well as the combined system. Preserve the electrical network and component values, amplifier/source impedance where relevant, wiring, polarity, relative position, acoustic reference and measurement conditions.

The comparison should retain complex response where phase and summation matter, rather than reducing the evidence to magnitude-only curves by default. Examine the shared operating regions, acoustic summation, directivity and relevant off-axis behaviour. Distinguish electrical filter response from the resulting acoustic transfer functions.

Passive, active and hybrid configurations may require different measurement paths. The methodology should be extended in response to the actual topology rather than prescribing one universal test arrangement in advance.

## As-built conformance and loudspeaker system measurements

When a physical loudspeaker is assembled, create an as-built record that identifies what was actually constructed. This should include the driver units, baffle and loading geometry, mounting and damping, crossover implementation, component values and tolerances where known, wiring, polarity, amplifier arrangement and any departures from the model projection.

System measurements should then be selected to test the relevant interfaces and behaviours of that implementation. Depending on the question, these may include:

- individual driver and combined acoustic responses;
- complex magnitude/phase and crossover-region summation;
- horizontal and vertical directivity;
- impedance presented to the amplifier;
- distortion and level-dependent behaviour;
- excursion, thermal or power-related observations where safely measurable;
- repeatability after reassembly, adjustment or component substitution;
- listening observations with playback chain, placement and programme material identified sufficiently to interpret them.

No single measurement establishes complete conformance. The relevant observations depend on the intended use and the model claims being examined. A physical deviation should be recorded before deciding whether it is a defect, an intentional revision or a useful perturbation.

## Linking a simulation case to its physical observation

For a meaningful comparison, create an explicit correspondence record. It need not initially be a rigid schema, but should identify as applicable:

| Correspondence | Model record | Physical/measurement record |
|---|---|---|
| Source | Driver model, parameter set, source surface and motion assumption | Actual driver identity, measured parameters, mounting and excitation |
| Geometry | CAD revision, dimensions, materials and boundary representation | As-built dimensions, materials, apertures and observed deviations |
| Interfaces | Electrical/acoustic boundary conditions and coupling assumptions | Wiring, crossover, amplifier, mounting and acoustic relationships |
| Environment | Medium, boundaries, floor/room assumptions | Temperature, room, placement and nearby boundaries |
| Excitation | Voltage, current, velocity or other prescribed source and normalisation | Actual drive signal, measured level and source impedance |
| Observation | Quantity, coordinates, reference plane, frequency/angle domain | Instrument, calibration, microphone/probe position and acquisition |
| Processing | Solver, mesh, tolerances, post-processing and model revision | Software, windows, gates, corrections, fitting and derived-data steps |

A comparison should state whether the physical and simulated conditions are matched, approximated or materially different. If a model uses prescribed diaphragm velocity while the physical test is voltage-driven, for example, the comparison must account for the source-model and loading relationship rather than treating the two excitations as equivalent.

Compare quantities at compatible reference positions, with compatible definitions, units, polarity and phase/time conventions. Where direct correspondence is unavailable, state what the comparison can still reveal and what it cannot.

## Evidence preservation and interpretation

Keep the following distinguishable:

- original instrument exports and raw recordings;
- calibration and correction records;
- physical configuration descriptions and photographs where useful;
- processed traces and derived parameter files;
- calculations, scripts and model inputs;
- simulation outputs and solver/environment manifests;
- comparison plots, residuals and written interpretations.

Each derived result should identify its inputs, processing, units, assumptions and software/version. Each simulation should identify its model revision, geometry and mesh, source definition, boundary conditions, solver settings and observation domain. A plotted curve without its source data and processing lineage is not sufficient for reconstructing a consequential result.

Separate observation from interpretation. Report disagreements rather than tuning one side until the curves look alike. Candidate explanations may include driver-unit variation, parameter-extraction convention, fixture effects, as-built geometry, environmental differences, calibration limitations, solver discretisation, boundary-condition mismatch or missing model physics. Do not assign a cause unless the evidence discriminates it from alternatives.

Uncertainty should be described at the level justified by the available evidence. Repeatability, instrument accuracy, calibration uncertainty, setup sensitivity, numerical variation and model-form limitations are different contributors; do not collapse them into one number without a defensible method. A useful additional calibration or uncertainty procedure should be introduced when it changes a decision, enables a meaningful comparison or prevents a known ambiguity.

## Method development and revision

This document records intended practice, not immutable requirements. When an experiment exposes a weakness or a better method:

1. retain the observation that exposed it;
2. describe the limitation in the previous procedure;
3. explain the proposed change and the purpose it serves;
4. identify which earlier results are affected and whether they remain comparable;
5. update the relevant procedure and continuity record.

A more formal laboratory practice may be adopted incrementally where advantageous: for example, traceable reference standards, explicit uncertainty budgets, repeatability/reproducibility studies, controlled environmental monitoring, fixture validation or standards-aligned acoustic measurements. These are possible improvements, not blanket prerequisites for every investigation.

## Current intended next measurements

The immediate measurement intentions are:

1. Establish a suitable REW electrical impedance fixture and verify its channel and sense-resistor calibration.
2. Measure the actual Alpha-15A unit(s) in free air and perform a second measurement suitable for T/S extraction, retaining raw traces and both corrected and uncorrected outputs where applicable.
3. Use the results to examine the catalogue parameter and air-load convention questions without assuming that an undocumented external Mmd value resolves them.
4. Establish the OpenRefMic v2 acoustic measurement chain, retain its individual correction data, and characterise the driver under a declared reference arrangement.
5. Extend to baffle-mounted and assembled-system measurements when a physical configuration and corresponding simulation projection exist.

These are planned activities, not completed measurements. The exact sequence may change if an earlier observation exposes a more useful calibration or characterisation question.

## Related records

- [Alpha-15A driver-source model](alpha-15a-source-model.md) — current catalogue evidence, incomplete reported measurements, free-air LEM formulation and coupling limitations.
- [OB-1 calibration observables](ob-1-calibration-observables.md) — numerical comparison quantities and the declared free-field observation domain.
- [OB-1 observation domain](ob-1-observation-domain.md) — observation geometry and scope.
- [Acoustic validation workflows](../acoustic-validation-workflows.md) — distinction between routine smoke validation and deliberate full numerical investigations.
- [Simulation environment](../simulation-environment.md) — pinned acoustic modelling environment.


## Driver parameter provenance

The complementary driver-model parameterisation direction is recorded in [driver models and parameter provenance](driver-models-and-parameter-provenance.md). It distinguishes idealised synthetic archetypes, real drivers with published data, and the current specified drivers with provisional gaps, while preserving the source and conditions of each value. Measured parameters should enter as traceable observations and derived parameter sets; they should not silently overwrite source data or retroactively relabel earlier model runs.


## Interpretation provenance and measurement-regime capability design

Each recorded interpretation should identify its origin. At minimum, distinguish:

- **Author's stated conclusion** — an interpretation explicitly reported by the original publisher/investigator.
- **Our observation from a source representation** — a description or inference made from the published image or other representation.
- **Our independent measurement** — an interpretation based on observations acquired by Open Baffle Lab.

A record may contain more than one of these. The categories are not a ranking and must not be conflated. Direct cursor transcription is separately identified as a transcription of an instrument display, not a pixel-derived trace sample.

The FT17H published investigation also motivates a top-level design for the project's own measurement regime. This design is to begin from investigation objectives, observable quantities, reference conditions and required measurement affordances. Equipment, software, calibration resources and procedures are implementation candidates to be evaluated against those requirements; their available features must not define the investigative questions in advance. The design remains provisional and revisable, and is not yet an equipment specification or fixed test sequence.

Candidate affordances exposed by the published-data investigation include preservation of native acquisition artifacts, machine-readable export, portability between analysis/simulation tools, explicit units and reference conditions, reproducibility of derived representations, and provenance from acquisition through transformation. ARTA/LIMP `.ZMA` and `.FRD` exports are examples of useful interoperability, not adopted project standards or a commitment to those applications.

Requirements should emerge from the questions and comparisons the project needs to support. They may be revised when physical observations, model discrepancies or new investigative objectives reveal insufficiency. No single published chart set is a complete specification for the project's measurement regime.
