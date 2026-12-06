# Measurement, characterisation and model correspondence methodology

_Status: initial working methodology, open to revision_  
_Started: 2026-12-03_

## Purpose

This document records how the project intends to connect simulation with the physical systems being simulated, and how observations from those systems return to inform subsequent models and design projections.

The aim is not to declare a fixed laboratory standard or a complete test specification. It is to develop a transparent, reviewable and reproducible procedure that becomes more capable as the investigation exposes a need or a worthwhile improvement. Greater metrological rigour, formal calibration, uncertainty budgets, repeatability studies or standards-based methods can be introduced where they materially improve the evidence or enable a particular comparison.

The methodology itself remains an object of investigation. A measurement may challenge a model, but it may also reveal that the measurement arrangement, calibration, parameter extraction or comparison procedure needs revision.

## Requirement origin and fulfilment across projects

A requirement identified by this loudspeaker investigation does not necessarily have to be implemented within the loudspeaker project, or fulfilled by a single instrument or subproject. Requirements may originate in one investigative context and be met, wholly or partly, by the affordances of another selected project, configuration, instrument or combination of resources. The relationship between the requirement and its possible fulfilment should remain explicit and revisable.

For example, the loudspeaker investigation may need simultaneous acoustic observations at different positions. A paired-microphone arrangement could provide that capability, but the OpenRefMic project need not therefore absorb every loudspeaker measurement requirement or become responsible for the complete acquisition, synchronisation, processing and reconstruction chain. Those capabilities might be distributed across microphone hardware, an interface, software, fixtures or other projects. Conversely, a capability developed for OpenRefMic's own purpose may later be useful in the loudspeaker investigation without retroactively changing the purpose for which OpenRefMic was developed.

When such a relationship matters to a decision, record what requirement is being addressed, where it originated, which selected affordance or combination is expected to fulfil it, what remains unsupported, and what constraints or dependencies that choice introduces. Partial fulfilment should not be represented as complete fulfilment, and an available affordance should not be mistaken for a requirement. This is a way to preserve the relationship between investigative contexts, not a fixed project taxonomy or mandatory schema.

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


### Paired-microphone and multi-position measurement possibilities

A second OpenRefMic v2 is a possible extension to the acoustic measurement arrangement. This is recorded as a problem-space exploration, not as a requirement to build two microphones, a prescribed measurement fixture, or a defined laboratory capability. A pair may support several distinct observational arrangements; they should not be conflated because their useful outputs and dependencies differ.

#### Near-field mode compensation

One candidate is the two-position near-field mode-compensation arrangement described by Reinhold Lutz in [“Measuring Loudspeaker SPL Response and Harmonic Distortion at Low Frequencies”](https://audioxpress.com/article/measuring-loudspeaker-spl-response-and-harmonic-distortion-at-low-frequencies) (audioXpress, October 2023). The article describes two microphones on the same axis, with the measurement microphone approximately 5 cm from the diaphragm and the mode microphone approximately 5 cm farther away. Both signals are acquired simultaneously. Their time-domain difference is used to suppress approximately common room modes, reflections and ambient noise while retaining the difference in direct driver signal.

The nominal one-over-distance relationship gives a useful initial level difference for the stated arrangement, but the near field of a finite diaphragm is not generally reducible to a point-source distance law. Microphone spacing, relative sensitivity and phase, analogue paths, and the compensation adjustment all affect the result. The two-position subtraction also creates a frequency-dependent response: the published implementation applies an inverse low-pass correction to compensate for the spacing-related phase difference and resulting comb-filter behaviour. The article reports a particular implementation reaching approximately 0.1 dB response accuracy to 1 kHz, with long acquisition windows supporting 0.1 Hz frequency spacing down to 10 Hz. These are source-reported capabilities of that implementation, not performance claims for an OpenRefMic pair or an unprocessed two-channel recording.

The article's references include Struck and Temme's earlier “Simulated Free Field Measurements”; that is a related but distinct reference, not the authorship of the 2023 mode-compensation article. A functional test of the AudioChiemgau implementation is also described in [“The AudioChiemgau ModeCompensator: A Quick Basic Test”](https://audioxpress.com/article/the-audiochiemgau-modecompensator-a-quick-basic-test). It highlights an important interpretation point: correct compensation preserves the direct-source difference; it is not an attempt to null the entire output to zero.

This approach could make low-frequency driver response and distortion observations more useful in an ordinary room, where conventional time gating cannot provide both long low-frequency windows and reflection rejection. It does not make the room or measurement geometry irrelevant, and it does not by itself measure the complete open-baffle system response. The front/rear radiation, baffle, floor, other drivers and their interactions remain separate aspects of the physical configuration and model.

#### Other paired and simultaneous observations

A second microphone may also support other useful comparisons, independently of mode compensation:

- **Cross-comparison of microphone units:** measure the same source and position with each microphone, or compare them under repeatable substitution. Agreement or divergence provides another observation of unit and channel differences. Agreement does not establish absolute correctness; shared capsule behaviour, common calibration errors, channel response and setup effects may remain.
- **Relative substitution comparison:** placing each microphone successively in the same position can help expose relative sensitivity or response differences. This is a comparison between units under the conditions of the substitution, not an absolute SPL calibration or proof that either response is correct.
- **Simultaneous spatial observations:** two fixed positions can be observed during the same excitation, for example on-axis and off-axis, or at two listening positions. This may be useful where repositioning would disturb geometry or repeatability. The two positions remain distinct observations, not a complete polar dataset.
- **Simultaneous source observations:** separate microphones may observe different drivers, such as a woofer and tweeter, during a common excitation. This could help investigate timing and relative behaviour, provided the excitation, channel synchronisation, microphone positions, acoustic axes and source isolation/interpretation are suitable.
- **Curved or segmented baffle alignment:** microphones at two relevant listening-direction positions, or moved in a controlled sequence, may help compare drivers whose mounting positions and axes follow a curved target surface or separate panels. The useful comparison is tied to the declared listener reference and actual microphone geometry; two microphones do not automatically represent the whole listening region.

These configurations require different relationships between microphone position, driver axis, excitation and observation reference. A mode-compensation pair is a defined near-field geometry; an on-/off-axis pair or two-driver observation is a spatial comparison. They should remain separate candidate arrangements rather than being treated as interchangeable uses of a generic “stereo microphone” setup.

#### Dependencies and open questions

Potential dependencies include two suitable microphone assemblies; individual correction data; relative sensitivity and phase characterisation where the comparison requires it; synchronous acquisition through an appropriate multi-input interface; stable channel routing and gain; repeatable spacing and orientation; suitable mounting/supports; and processing that preserves the simultaneous raw channels as well as any derived difference or comparison.

The OpenRefMic v2 design and acquisition path have not yet been established against these use cases. In particular, it remains open whether the intended capsule and analogue designs, power arrangements, connectors, interface inputs and Linux/REW workflow can support the required simultaneous capture and relative phase behaviour. The mode-compensation inverse filtering and adjustment could require a dedicated analogue stage or a separate digital processing path; ordinary dual-channel capture alone should not be assumed to reproduce the published ModeCompensator performance.

No second microphone, circuit, spacing fixture, compensation processor, calibration method, acquisition software or acceptance criterion is selected here. The useful next step is to preserve these candidate configurations and revisit their practical value and dependencies when the first OpenRefMic build and measurement chain are better understood.

## Driver diagnostics and motion-control possibilities

Routine system characterisation asks what the assembled loudspeaker does. Its intended observations remain acoustic response and distortion, directivity, impulse/group-delay behaviour and electrical impedance, using the microphone/REW path and other relevant system-level methods. A paired-microphone mode-compensation arrangement, if adopted, belongs within this system-characterisation context as a way to obtain a useful low-frequency acoustic observation. It does not require or depend on the driver-motion diagnostic described here.

A separate, occasional driver diagnostic asks whether a particular driver is behaving as expected in its assembled context. Mechanical motion observation may help answer focused questions about the Alpha-15A, for example:

- **Debugging and alignment:** is the woofer exhibiting unexpectedly large motion in the assembled system? A motion signal can provide a quick diagnostic indication, but conversion to excursion requires a characterised response and suitable integration; the sensor output alone is not a direct displacement measurement.
- **Crossover investigation:** does measured mechanical activity reduce in the intended upper operating region? This can help investigate driver behaviour, but reduced mechanical motion or mechanical harmonics does not prove that acoustic output or acoustic distortion above the crossover is negligible. Microphone observations remain necessary for that acoustic claim.
- **Driver screening:** does a candidate driver show dynamic motion behaviour that warrants further investigation before system integration? This can supplement other evidence but does not replace conventional impedance-based T/S characterisation or establish a complete driver parameter set.

This is diagnostic measurement, not a required part of the routine loudspeaker measurement chain and not an extension that OpenRefMic v2 must incorporate. It is intended to answer a particular question about driver behaviour, not to describe the complete acoustic behaviour of the system.

### Diagnostic sensor interface contract

The methodology need specify the capability required at the measurement-chain boundary, not select a sensing technology. A diagnostic sensing realisation should provide:

- **Electrical output:** a single-ended or balanced voltage signal compatible with a line-level input on the selected audio interface. Example signal ranges include 0–5 V or ±10 V; the actual range must be compatible with the chosen input and any required signal conditioning.
- **Defined sensitivity:** a stated, calibrated sensitivity such as mV/g or mV/(m/s²), with the applicable calibration conditions and measurement axis identified so that the recorded voltage can be interpreted as acceleration.
- **Mechanical or optical coupling:** a means of observing the relevant moving part without materially perturbing the driver's behaviour. A small magnet on the dust cap or a light adhesive pad on the former are possible contact arrangements, not prescribed mountings. A contact laser or other non-contact method may be appropriate for a particular investigation, provided its output is conditioned to meet the same acquisition interface.

The sensing element, analogue conditioning, mounting detail and technology are realisations of this contract, not methodology decisions. Piezoelectric, MEMS or capacitive sensors, and non-contact optical instruments, remain possible where their actual performance and coupling suit the diagnostic question. A sensor must not be assumed mechanically transparent: added mass, local stiffness, adhesive, cable forces, position and orientation can alter or misrepresent the motion being investigated.

Preserve the raw diagnostic channel and its sensitivity/calibration, axis, mounting or observation geometry, and processing lineage. Deriving velocity or displacement from acceleration introduces sensitivity to noise, offset, low-frequency response and integration choices. Do not treat one local acceleration observation as complete diaphragm motion, volume velocity or radiated acoustic output.

### Motion feedback as a separate control possibility

Motion observation could also become an input to a closed-loop control arrangement for the Alpha-15A. In that case the sensor is not merely recording motion: a controller uses the signal to modify the amplifier drive. This is a system-level control projection, distinct from occasional driver diagnostics and distinct from both the T-Bass loading/amplification option and active crossover. The diagnostic line-level interface contract above does not prescribe the sensor or signal path for a feedback controller.

A meaningful feasibility investigation would need to consider sensor coupling and disturbance; the relationship between the measured local motion and the motion relevant to acoustic output; motor force factor over excursion; suspension and other nonlinearities; amplifier voltage/current and thermal limits; available excursion; signal-chain delay; controller bandwidth and phase; stability margins; and the operating range over which useful control authority remains. A nominal `BL` value or a high `Qts` value alone cannot establish feedback suitability. Feedback cannot remove the driver's physical excursion, thermal or mechanical limits, and any claimed improvement would require comparison against an appropriate open-loop baseline under matched conditions.

No sensor, feedback topology, control law, amplifier arrangement, target bandwidth, stability criterion or performance claim is selected. The current possibility is limited to the Alpha-15A; no corresponding FT17H tweeter implementation is proposed. Mechanical diagnostics and closed-loop control remain separate purposes even if a future sensing realisation could serve both.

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
