# Interface contracts, cross-terrain observation and subsidiarity

_Status: provisional investigative synthesis, 2026-12-01_

## Purpose and epistemic position

This note records a set of observations developed while considering the loudspeaker investigation alongside an orthogonal MFHIS-aligned LLM pipeline terrain. The comparison is methodological. It does not assert that the two terrains share an intrinsic architecture, ontology or causal structure.

The current finding is that a common observational discipline has made both terrains tractable to a broadly similar compartmentalisation strategy. That strategy exposes constituent elements, contextual affordances, relationships, interfaces, contracts, mechanisms, system behaviour, observation and recursive re-entry. These are useful observational distinctions, not an established universal template or mandatory repository taxonomy.

The compartments remain provisional. A terrain may expose relationships that cross them, require different distinctions, or show that a current partition obscures something important. The observational framework and its projections remain open to challenge by observations from the terrain.

## Cross-terrain methodological parallel

In the LLM pipeline proposal, pluggable layers participate in a larger process through contracts at their interfaces. In the loudspeaker investigation, drivers or driver subsystems participate in a combined acoustic system through their interfaces.

The useful parallel is not that a driver is equivalent to a model layer. It is that the contribution of a component to a system depends on its contextual affordances and on the relationships through which it interacts with other components.

The common methodology can therefore ask, in either terrain:

- What are the relevant constituent elements and their contextual affordances?
- What relationships and interfaces connect them?
- What behaviour is required of those interfaces?
- By what mechanisms is that behaviour realised?
- What does the assembled system actually do?
- What observations challenge the current reconstruction or compartmentalisation?

The answers, and potentially the appropriate compartments, remain terrain-dependent.

## Acoustic objective and variable architecture

The current loudspeaker objective is to reproduce as much as practicable of the human audible range, approximately 20 Hz–20 kHz, including relevant harmonic and overtone content. A supertweeter is included within this objective.

The number of drivers is not fixed by the objective. An architecture using (n) drivers may be considered according to the capabilities available, the interface conditions created, and the mechanisms available to mitigate physical and frequency-domain discontinuities.

The Alpha-15A / Beta-12LTA / FT17H arrangement is an initial experimental projection, not the identity of the investigation or a required three-way architecture. The unavailability of the Beta-12LTA is therefore a perturbation of one implementation and its dependencies, not by itself a refutation of the wider objective.

A preference for the widest *useful* midrange bandwidth is a current design hypothesis. It may reduce the number of transitions and allow transitions to be placed away from particularly sensitive regions of hearing. "Useful" bandwidth must account for more than nominal frequency response: directivity, distortion, compression, excursion, output capability and integration with adjacent sources also matter. This preference is not yet an adopted driver-selection rule.

## Interface contracts are relational

A useful general acoustic interface statement is:

> The two sources must combine to provide continuous, coherent acoustic reproduction across their shared operating region.

This describes an affordance required of an interface without prescribing how it is implemented. It can apply to passive or active crossovers and to arrangements in which physical geometry, driver orientation, acoustic loading or other mechanisms contribute to the handover.

Distinguish provisionally:

- **Contract:** the required system-level relationship or behaviour.
- **Interface state:** the actual relationship between the participating sources in a particular configuration.
- **Parameterisation:** the values and mechanisms through which the contract is realised.
- **Observation:** the evidence of how the resulting interface and system behave.

The interface is relational and bidirectional: its conditions depend on both participating sources and on their physical arrangement. A change to either source, or to their arrangement, changes the interface state and may require a different parameterisation.

A contract may remain invariant at a chosen level of abstraction while its parameterisation changes. For example, the requirement for coherent acoustic reproduction across a shared operating region may persist when a midrange driver is replaced, while the useful overlap, crossover frequency, filter functions, relative level, phase adjustment, spacing and orientation all change.

The contract also constrains component suitability: a candidate cannot be judged independently of the other source and the interface it must participate in. If a particular implementation cannot satisfy the contract, the architecture and mechanisms should first be reconsidered. The contract itself should be revised only when observations or a clarified objective provide grounds to do so; it should not be treated as either universally immutable or casually disposable.

## Subsidiarity of compensation

A provisional design principle emerging from the discussion is **subsidiarity of compensation**:

> Seek to satisfy system requirements at the earliest appropriate level of physical and architectural organisation, so that each subsequent level is asked to address only the residual conditions that cannot be adequately resolved upstream.

In the loudspeaker terrain, this suggests investigating driver capabilities and physical arrangement before relying on electrical compensation to address every mismatch. Driver selection, orientation, spacing, baffle geometry and acoustic loading may establish more favourable conditions for the electrical crossover. The crossover then addresses the residual handover requirements.

This is not an absolute rule that physical compensation is always preferable to electrical compensation. The appropriate level depends on the observed condition, available mechanisms, complexity, losses, tolerances, cost, manufacturability and interactions with the rest of the system. A physically elaborate solution may create other difficulties; an electrical solution may be the more appropriate one.

The principle is about allocating responsibility, not privileging a technology. It applies to passive and active systems, while recognising their different affordances. In particular, passive filtering cannot create driver bandwidth or output capability that is absent; active processing provides additional mechanisms such as gain, equalisation and delay but likewise cannot remove physical limits.

The levels also interact recursively. A physical change alters electrical requirements; electrical implementation alters combined acoustic output; observation of that output may expose a physical or architectural limitation. The ordering is therefore a useful investigative direction, not a one-way pipeline.

## TLR and RSR: terrain-specific questions

This terrain offers a concrete setting in which to investigate TLR and RSR. The following are provisional applications, not final definitions.

### TLR — lineage conditions

Investigate what is carried through a design transformation and on what grounds a later projection is understood as continuing, revising or diverging from an earlier one.

Relevant lineage may include:

- the governing acoustic objective;
- interface contracts and the reasons for them;
- the allocation of responsibility across physical, acoustic and electrical mechanisms;
- component and architecture choices;
- parameterisations and the evidence that motivated them;
- observed behaviour, unresolved limitations and deliberate departures.

Lineage is not component identity. Replacing a driver or changing the number of drivers may preserve important objectives and relationships. Conversely, retaining the same drivers does not guarantee that the design's relevant relationships or behaviour have been preserved.

### RSR — reconstructive sufficiency

Investigate whether the available provenance, observations, parameterisations, relationships and reasoning are sufficient to reconstruct a relevant design state, understand why it took that form, evaluate its observed behaviour and make a grounded next move.

A crossover schematic alone may not be sufficient. Reconstruction may also require driver data and its provenance, mounting geometry, acoustic measurements, phase references, listening or measurement conditions, assumptions, alternatives and the rationale for allocating correction to particular levels.

Sufficiency is question- and purpose-dependent. A record may be sufficient to reconstruct the original intended architecture but insufficient to evaluate a proposed replacement driver. An explicit finding of insufficiency is itself useful and should not be filled by unsupported assumptions.

The orthogonal LLM terrain may help expose common methodological questions, but it does not determine the answers for the physical terrain.

## Open questions for continued observation

- Which aspects of the 20 Hz–20 kHz reproduction objective need operational criteria, and which should remain qualitative while the investigation develops?
- How should useful driver bandwidth be characterised across response, directivity, distortion, compression and output?
- What observations are needed to evaluate continuity and coherence across an interface, beyond on-axis magnitude response?
- How should interface contracts express required behaviour while allowing their parameterisations to change with both participating sources?
- Under what conditions is physical intervention the appropriate first response, and when is electrical compensation more appropriate?
- How do complexity, efficiency, tolerance, cost and manufacturability alter the subsidiarity judgement?
- What evidence is needed to reconstruct why a particular design responsibility was allocated to a particular level?
- Does the current compartmentalisation expose the terrain adequately, or do observations require different or additional distinctions?

These questions do not select a replacement driver, crossover frequency, filter topology, baffle geometry or final driver count.

## Re-entry

The next loudspeaker investigation should clarify the system-level acoustic objective and the behaviour required at its interfaces before treating the original three-way component set as fixed. The unavailable Beta-12LTA can then be examined as a concrete perturbation: which node capabilities and interface parameterisations depended on it, which requirements remain, and what alternative configurations can satisfy them.

Keep the original three-way arrangement available as a historical and modelling reference. Do not silently rewrite its lineage when considering a successor.
