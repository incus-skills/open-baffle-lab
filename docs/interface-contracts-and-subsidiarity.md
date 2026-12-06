# Interface contracts, cross-terrain observation and subsidiarity

_Status: provisional investigative synthesis, 2026-12-01_

## Purpose and epistemic position

This note records a set of observations developed while using the loudspeaker investigation alongside an orthogonal MFHIS-aligned LLM pipeline terrain to examine the application of a common observational discipline. The comparison is methodological. It does not assert that the two terrains share an intrinsic architecture, ontology or causal structure. The loudspeaker example is not primarily a search for a replacement for an unavailable driver; that availability change was a perturbation used to expose relationships and test the segmentation strategy.

The current finding is that a common observational discipline has made both terrains tractable to a broadly similar segmentation or compartmentalisation strategy. The purpose of the segmentation is analytical: to make the terrain's elements, relationships, interfaces, contracts, mechanisms, system behaviour and transformations visible enough to investigate. It is not a claim that these segments are naturally separate subsystems, nor an established universal template or mandatory repository taxonomy. A structured environment should allow successive design models and their differences to remain visible, rather than collapse them into one current design or one linear replacement story.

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

## Interface relocation and distinct forms of continuity

A change in component affordances may relocate the realisation of an interface without necessarily redefining the relationship expressed by its contract. Relocation here does not mean only physical movement. It can mean that the interface is realised elsewhere in the design space through changed parameterisation, geometry, orientation, crossover, allocation of responsibility or a different combination of capabilities.

For example, replacing a driver with one having different bandwidth, impedance, directivity or sensitivity may require a different overlap region, crossover function, relative level, phase adjustment or physical arrangement. The original contract may remain a useful statement of the required relationship while its interface state and means of realisation change.

Keep three forms of continuity distinct:

- **Contract continuity:** the required relationship remains identifiable.
- **Lineage continuity:** the transformation between design projections and interface realisations remains reconstructable.
- **Behavioural continuity:** relevant observed behaviour remains sufficiently similar for a stated purpose.

These are not interchangeable and need not coincide. A substitution may preserve contract and lineage while producing materially different behaviour. Conversely, two configurations may produce similar observed behaviour without sharing the same architecture or lineage. Preserving the relationship definition does not establish performance equivalence.

A substitution may preserve some contracts, require new parameterisations, render other contracts irrelevant, expose a previously implicit interface, or show that the existing contract was insufficient. The adequacy of a relocated interface must be re-established through observation. If observations show that the required relationship itself has changed, that is contract redefinition rather than mere relocation.

This distinction is useful beyond the loudspeaker example, but correspondence in another terrain must be observed rather than presumed. See [MFHIS application, recursive investigation and cross-terrain generation](mfhis-application-and-recursive-generation.md) for the wider provisional methodological context.

## Subsidiarity of compensation

A provisional design principle emerging from the discussion is **subsidiarity of compensation**:

> Seek to satisfy system requirements at the earliest appropriate level of physical and architectural organisation, so that each subsequent level is asked to address only the residual conditions that cannot be adequately resolved upstream.

In the loudspeaker terrain, this suggests investigating driver capabilities and physical arrangement before relying on electrical compensation to address every mismatch. Driver selection, orientation, spacing, baffle geometry and acoustic loading may establish more favourable conditions for the electrical crossover. The crossover then addresses the residual handover requirements.

This is not an absolute rule that physical compensation is always preferable to electrical compensation. The appropriate level depends on the observed condition, available mechanisms, complexity, losses, tolerances, cost, manufacturability and interactions with the rest of the system. A physically elaborate solution may create other difficulties; an electrical solution may be the more appropriate one.

The principle is about allocating responsibility, not privileging a technology. It applies to passive and active systems, while recognising their different affordances. In particular, passive filtering cannot create driver bandwidth or output capability that is absent; active processing provides additional mechanisms such as gain, equalisation and delay but likewise cannot remove physical limits.

The levels also interact recursively. A physical change alters electrical requirements; electrical implementation alters combined acoustic output; observation of that output may expose a physical or architectural limitation. The ordering is therefore a useful investigative direction, not a one-way pipeline.

## Segmentation as an investigative instrument

The segmentation strategy is being applied to make the design ecology analytically tractable and to make the design at its interfaces active and inspectable. It is not a way to decompose the speaker once and then optimise isolated pieces. The elements (including drivers) are nodes with capabilities and constraints; the design emerges substantially in the relationships and interfaces between them, and in the contracts those interfaces must satisfy in the context of the whole system.

The unavailable Beta-12LTA was one perturbation that made dependencies visible. It was not the central problem to solve. Other perturbations can serve the same investigative purpose: choosing more capable drivers, changing to an H-frame, splitting drivers across separate baffles, changing the number of sources, altering their relative geometry, or changing passive/active implementation. The point is to observe how each perturbation changes the segmentation, the node affordances, the interfaces, the parameterisations and the resulting system behaviour.

The goal is to establish a structured environment in which successive models become visible as related projections of the same evolving investigation. A model should retain its own assumptions, geometry, component set, interface definitions, parameterisations, evidence and unresolved questions. Later models should be comparable with earlier ones, so that continuities, discontinuities, newly visible relationships and deliberate divergences can be reconstructed. The environment should not force a single prescribed sequence of models or assume that every model is a successor to the previous one.

This makes the investigation reusable across examples. A driver substitution, a more capable driver set, an H-frame, and a split-baffle arrangement are not necessarily separate investigations. They can be different model projections and perturbations through which the same system-level objective and interface requirements are examined. Whether they retain a particular lineage, revise it or diverge is an analytical question, not something settled by the name of the configuration.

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

Lineage is not component identity or a succession of part numbers. A change of driver, driver count, baffle topology or crossover mechanism may preserve some objectives and interface contracts while changing their realisation. Conversely, retaining the same drivers does not guarantee that the relevant relationships or behaviour have been preserved. TLR therefore concerns the traceable conditions and transformations connecting successive model projections: what was carried forward, what changed, why it changed, and which relationships were preserved, reparameterised, abandoned or newly introduced.

### RSR — reconstructive sufficiency

Investigate whether the available provenance, observations, parameterisations, relationships and reasoning are sufficient to reconstruct a relevant design state, understand why it took that form, evaluate its observed behaviour and make a grounded next move.

A crossover schematic alone may not be sufficient. Reconstruction may also require driver data and its provenance, mounting geometry, acoustic measurements, phase references, listening or measurement conditions, assumptions, alternatives and the rationale for allocating correction to particular levels.

Sufficiency is question- and purpose-dependent. A record may be sufficient to reconstruct one model projection but insufficient to compare it with another, explain a change in interface behaviour, or evaluate a proposed architecture. RSR therefore concerns not only whether an individual model can be reconstructed, but whether the structured environment preserves enough evidence and relational context to reconstruct the transitions and comparisons between models. An explicit finding of insufficiency is itself useful and should not be filled by unsupported assumptions.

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

## Sufficiency and bounded investigation

The investigation itself is subject to a sufficiency constraint. Openness to observation does not require an exhaustive account of everything that might become observable. A comparison protocol establishes what is sufficient for a particular comparison; it does not define the full boundary of the investigation. The investigation has its own purpose- and observer-position-dependent sufficiency condition, which remains revisable through pressure, emergence and reconstruction.

Keep distinct, without assuming a fixed hierarchy:

- comparison sufficiency: what makes a particular comparison meaningful and bounds the claims it supports;
- reconstructive sufficiency (RSR): what must remain available to reconstruct a relevant projection or transition;
- investigative sufficiency: what is enough for the current traversal to proceed meaningfully without claiming completeness.

TLR and RSR remain complementary: lineage preserves how a projection became possible; reconstructive sufficiency preserves what must remain available to reconstruct it. Neither requires exhaustive preservation. The exact relationship between these sufficiency questions remains open to examination in application.

A comparison's interface invariants are local to that comparison, not necessarily permanent across the investigation. If a perturbation exposes a relationship outside the comparison's sufficiency boundary, it may motivate another traversal. The earlier comparison remains valid within its declared scope. A newly visible relationship may become a candidate explicit distinction when treating it as implicit conceals a material difference; it does not automatically need to become a separate segment.

See [Investigative sufficiency: bounded comparison and reconstructability](investigation-sufficiency.md) for the fuller working orientation.

## Re-entry

Continue developing the segmentation strategy as an analytical instrument for the loudspeaker terrain. The next work is to make the relevant nodes, affordances, interface contracts, physical and electrical mechanisms, system-level observations and model-to-model relationships sufficiently explicit that alternative projections can be investigated and compared. The immediate output is not a replacement-driver decision; it is a structured environment in which successive models and the transformations between them remain visible and reconstructable.

Use the current Alpha-15A / Beta-12LTA / FT17H arrangement as one available model projection. The fact that these drivers are available to the user means a physical pair remains a worthwhile possible outcome, but construction is not the organising goal of the investigation. Driver upgrades, H-frame loading, split-baffle arrangements, changes in driver count and crossover implementation can all be introduced as perturbations when they help expose the ecology. Preserve their distinct model states and do not silently rewrite one model's lineage as another's.

## Component discontinuity and renewed interface investigation

A component's characterisation is bounded by the particular units, production identity, conditions and evidence represented. Sufficient measurements of existing units may support reconstruction and a design comparison without establishing that a future production batch will share the same characteristics. If the part is discontinued, its measurements remain evidence about those units; they do not become a specification for a successor by default.

The current Beta-12LTA investigation includes a prospective customised production route described as an Eminence production run with a minimum order quantity of 50. The eventual specification, tolerances, batch variation and production evidence have not been established in this record. A customised successor should therefore be treated as a new component projection, not presumed equivalent to the original units.

This change can perturb the component–affordance relationship and reopen interface investigation. The relevant questions include which characteristics are essential to the contract, which are incidental to the original part, which may be deliberately changed, and what evidence would establish that the new component can fulfil the intended interface. Contract continuity and lineage continuity do not establish behavioural continuity. A new realisation may preserve the relationship definition while changing its parameterisation and observed behaviour; equivalence must be investigated rather than inferred from nominal similarity.

The minimum order quantity is also a contextual constraint on the viability of a design projection. It may alter procurement, cost, quantity and future availability considerations, but it does not by itself determine whether the acoustic or interface requirements are met. These manufacturing and economic pressures belong in the evolving ecology without being collapsed into the acoustic contract.
