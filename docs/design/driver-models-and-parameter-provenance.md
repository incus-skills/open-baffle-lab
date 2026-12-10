# Driver models and parameter provenance

_Status: initial architectural direction, open to revision_  
_Started: 2026-12-03_

## Purpose

This note records an architectural direction for representing loudspeaker drivers in the modelling pipeline. The aim is to let the investigation move between idealised driver archetypes, real drivers with published data, and the currently specified physical drivers without changing the surrounding model architecture or waiting for every parameter to be measured.

The initial Alpha-15A / Beta-12LTA / FT17H set remains a useful concrete working projection. It is not a requirement that every investigation use those drivers, that the system always contain three drivers, or that the initial published parameter sets be complete. Driver roles and system arrangements remain open to reconstruction.

This is a modelling and evidence organisation direction, not a claim that a complete coupled driver solver or parameter schema has already been implemented.

## Three complementary parameter sources

The model should accommodate three ways of constructing a driver parameter set. They are complementary alternatives, not competing project-wide choices.

### Idealised driver archetypes

An idealised archetype is a deliberately synthetic parameter set used to investigate a role or behaviour without claiming to represent a purchasable or existing driver.

Possible archetypes include bass, full-range or wide-range midrange, and supertweeter sources. These are useful starting distinctions, not a fixed three-way taxonomy or a prescribed driver count. An investigation may introduce other roles, combine roles, or find the distinctions unhelpful for a particular projection.

Synthetic values should be internally consistent for the equations and model domain in which they are used. They can be selected as nominal cases, parameter ranges or controlled perturbations. Their purpose is to expose relationships, operating envelopes, sensitivities and trade-offs—not to imitate a manufacturer's specification unless that is explicitly the question.

An idealised parameter set must be identified as synthetic. It must not be mistaken for a missing value filled with an assumed estimate.

### Real drivers with published data

A parameter set may represent a real driver using manufacturer data, published measurements, independent databases or other traceable sources.

Each source remains identifiable. Different sources may describe different units, revisions, measurement conditions, definitions or extraction conventions. Conflicting values should remain visible as separate observations or candidate parameter sets until there is a reasoned basis for reconciling them. Do not silently average, substitute or combine values from different sources into a supposedly authoritative set.

A published value is source data, not automatically a measurement of the physical unit used in this project. A third-party measurement is not automatically transferable to the project unit. Preserve the distinction.

### Currently specified physical drivers with provisional gaps

The current experimental projection can use the available data for the Eminence Alpha-15A, Eminence Beta-12LTA and Fostex FT17H, while representing missing parameters explicitly.

Where a numerical value is needed to explore a model, a provisional value or range may be supplied as a declared scenario. Its provisional status must travel with the result. It must not silently become catalogue data, a measurement, or an adopted design value.

This route keeps the existing physical investigation connected to the developing pipeline. It does not require the unresolved Alpha-15A mass/reference convention—or any other individual missing parameter—to halt unrelated model development.

## Driver representation and acoustic environment

The driver model and the acoustic environment are separate but interacting representations.

The driver representation may include, as appropriate to the model:

- electrical parameters and terminal behaviour;
- motor coupling and its frequency-, position- or level-dependence where represented;
- moving-system mass, suspension compliance and mechanical losses;
- effective radiating area and diaphragm/source geometry;
- diaphragm motion shape, directivity and frequency-dependent acoustic source behaviour;
- excursion, thermal and other operating constraints;
- nonlinear or distributed behaviour where the selected model supports it.

The acoustic environment representation describes the load presented by the surrounding acoustic system: baffle geometry, apertures, slots or cavities, nearby boundaries, medium and radiation conditions. For a declared motion coordinate and shape, a BEM or other acoustic model may provide a frequency-dependent generalised radiation impedance.

For example, the OB-1 result is a radiation-load observable for an idealised rigid finite plate and area-equivalent flush piston. Its real part represents radiation resistance under the declared convention; its imaginary part can be expressed as an effective reactive-mass representation, such as Im(Z_rad)/omega. That frequency-dependent representation is not the driver's moving mass, and it does not independently provide the driver's suspension compliance or intrinsic mechanical losses.

The driver and environment are combined by a coupled model. Where the driver parameter set is referenced to an acoustic loading condition, the relationship between that reference condition and the target environment must be represented. Simply adding a target radiation impedance to a mechanical impedance can double-count loading already included in the source parameter set. A reference-load subtraction or another transformation is only justified when its reference definition and sign/coordinate conventions are grounded. If they are unresolved, preserve alternative candidate conventions or an explicitly uncorrected diagnostic; do not disguise the ambiguity as a reconciled physical prediction.

This separation allows geometry-dependent acoustic results to be reused with different driver parameter sets, while driver substitutions can be explored without rebuilding the acoustic model conceptually.

### Baffle surface and physical realisation

The acoustic-environment parameterisation should describe the intended baffle mounting surface independently of its physical construction. The initial flat continuous-baffle reference is the planar, zero-curvature case. A curved target can be described by profile/surface parameters, with each driver's mounting reference located on that surface and a nominal local panel orientation derived from its tangent or normal.

Driver-axis orientation remains an independently adjustable parameter; it should not be forced to follow either the target-surface normal or a local panel normal. This allows directivity and integration to be investigated separately from the intended surface geometry.

A target surface may be realised as a continuously curved single baffle or approximated by multiple planar panels. The target geometry and the realisation choice therefore belong to related but distinct parameter groups. Panel segmentation, seams/gaps, finite thickness, edge treatment, supports and front/rear geometry describe the realisation and may introduce acoustic and structural differences even where mounting locations approximate the same target curve.

No curve family, radius, control-point scheme, panel count or construction method is prescribed. These are selected only when a bounded geometry comparison requires them. The initial flat case remains the reference; curved and faceted cases are possible geometry perturbations.

## Parameter provenance and epistemic status

A parameter is more than a symbol and a number. Where relevant, retain:

| Attribute | Meaning |
|---|---|
| Parameter identity | Symbol/name and the physical or model quantity represented |
| Value or domain | Scalar, complex/frequency-dependent value, range, curve, distribution or explicit absence |
| Unit | Declared unit and any conversion |
| Status | Sourced, measured, derived, provisional, unknown or not applicable |
| Provenance | Source document, URL, revision/date, physical unit or measurement record |
| Definition/convention | Measurement or reference condition, sign, phasor, area or extraction convention |
| Conditions | Temperature, mounting, orientation, signal level, fixture and other relevant conditions |
| Derivation | Inputs, equations, software/version and transformations for derived values |
| Uncertainty/variation | Reported uncertainty, observed unit variation, range or unresolved uncertainty where available |
| Dependencies | Other parameters or model assumptions on which the value depends |

The statuses have different meanings:

- **Sourced:** transcribed from an identified source. This does not imply independent verification or physical-unit measurement.
- **Measured:** obtained from an identified physical unit and measurement chain. The raw observation and extraction remain traceable.
- **Derived:** calculated from other declared inputs. Its derivation and dependencies remain available.
- **Provisional:** an explicitly selected numerical assumption or range used for a stated exploratory purpose.
- **Unknown:** no defensible value is currently available. Unknown is not zero.
- **Not applicable:** the quantity does not apply to the selected representation. This is distinct from unknown.

A synthetic archetype is identified by the origin and purpose of its parameter set as well as by the status of its individual values. Its intentionally chosen values are not placeholders for absent real-world data.

A missing parameter should remain unknown when no numerical assumption is needed. If a model calculation requires it, the calculation may be run with one or more explicitly declared provisional scenarios, provided the output identifies those assumptions. Where useful, use ranges or perturbations rather than one arbitrary point value.

Parameter sets should also preserve relationships between values. Some derived T/S parameters are algebraically dependent; some published values are rounded; some fitted values are correlated. Treating every field as independent can create internally inconsistent synthetic combinations. Preserve the source set as supplied, record derived values separately, and document any consistency transformation rather than silently rewriting the source.

## Model execution without a global completeness gate

The existence of unknown or provisional parameters should not impose a blanket stop on the pipeline.

Whether a model can execute is local to the requested calculation and its dependencies:

- A prescribed-velocity acoustic radiation calculation may need a source surface and motion shape, but not a complete electrical or mechanical driver model.
- A free-air electromechanical calculation needs the relevant electrical, motor and mechanical parameters, or declared provisional alternatives for the missing dependencies.
- A voltage-driven driver coupled to a baffle needs both the driver representation and the target acoustic load, together with a defensible relationship between the driver's reference loading and the target loading.
- A multi-driver system calculation additionally depends on compatible coordinate, phase, polarity, excitation and interface definitions.

A stage should identify which inputs it actually used, which were provisional, and which physical effects it excludes. It should not demand unrelated parameters merely to label the driver model complete.

This gives three separate questions:

1. **Execution:** can this particular calculation be performed from its declared inputs?
2. **Parameter validation:** how well are those inputs supported by source evidence or physical measurements?
3. **Predictive correspondence:** how well does the resulting model correspond to the relevant physical system and conditions?

An executable model is not necessarily a validated parameter set or a reliable prediction. Conversely, an unresolved parameter convention need not prevent calculations that do not depend on it.

## Comparison and replacement

The same acoustic geometry and observation domain should be available for comparison across alternative driver parameter sets. Likewise, one driver representation can be examined across different baffle or loading projections.

Useful comparisons may include:

- idealised archetypes against one another to expose role and parameter trade-offs;
- real drivers with sufficiently comparable source data;
- the current specified drivers using published values and explicitly provisional gaps;
- alternative source conventions or parameter ranges;
- later measured parameter sets for identified physical units;
- predicted changes when a driver, geometry, loading or system arrangement is perturbed.

Comparison does not require every parameter set to have identical completeness. It does require the compared outputs to declare their input differences, assumptions, normalisations and model boundaries. A missing output or incomparable quantity should remain visible rather than being filled with an invented equivalence.

A later measurement may replace, refine or challenge a provisional value. Preserve the earlier scenario and the lineage of results that used it. A new measured parameter set should not retroactively relabel previous provisional simulations as measured.

## Current working application

The initial working parameter sets are:

| Role in the current projection | Driver | Initial evidence basis |
|---|---|---|
| Bass | Eminence Alpha-15A | Manufacturer catalogue set and separately recorded external observations; air-load reference convention remains unresolved |
| Midrange | Eminence Beta-12LTA | Available published/source data, with gaps to be identified |
| Treble | Fostex FT17H | Available published/source data, with gaps to be identified |

The table identifies the current investigation projection, not a final driver selection or a complete parameter inventory. The detailed Alpha-15A source-model note remains the authority for its specific data, derivations and unresolved conventions. Equivalent provenance-separated notes can be developed for the other drivers as the model requires them.

Alongside these real-driver sets, idealised bass, wide-range/full-range midrange and supertweeter cases can be introduced as useful controlled comparison projections. They should not be treated as mandatory components or as a fixed taxonomy of loudspeaker design.

## Relationship to measurement and model correspondence

The [measurement and characterisation methodology](measurement-and-characterisation-methodology.md) describes how electrical, electromechanical and acoustic observations are intended to inform driver models and how those models correspond to physical configurations.

The parameter model should preserve the path from raw observations and source documents through extraction, correction and derivation to the parameter set used by a particular simulation. REW impedance/T/S measurements and OpenRefMic acoustic measurements remain planned work, not completed evidence. When measurements become available, they can refine the current driver parameter sets without changing the broader pipeline architecture.

## Dependency-aware derivation and output qualification

Parameter values and model outputs should be represented as a dependency graph rather than only as a static inventory. A parameter may be directly sourced or measured, selected provisionally, or derived from other parameter values, observations and declared assumptions. A derived value is therefore a node with an explicit transformation and dependency lineage, not merely another independent row in a table.

Where a calculation derives a value, retain at least:

- the identities and versions of its direct inputs, including the evidence and status attached to each input;
- the equation or transformation, units, conventions, software/tool version and relevant configuration;
- any additional assumptions, boundary conditions or reference definitions;
- the resulting value or domain, uncertainty/variation treatment and derivation status;
- the dependency links needed to identify downstream values and outputs affected by a changed input.

The dependency graph is live with respect to the current parameter set, while each completed run must preserve an immutable record of the exact input values, source/measurement records, derivations, assumptions and model versions it used. The provenance table or report for a run is a view of that run's dependency closure; it is not a substitute for the graph or for the underlying evidence.

### Recalculation when evidence changes

If a provisional input is later replaced or refined by a measurement, source correction or other accepted evidence, the change should not silently mutate prior results. The current graph should identify dependent derived values and outputs as stale relative to the changed input. Recalculation then proceeds through the affected dependency paths:

1. retain the previous parameter and run versions, including their provisional assumptions;
2. record the new observation or source value as a distinct, traceable input;
3. recompute affected derived nodes using their recorded transformations;
4. recompute downstream outputs that depend on those nodes;
5. update the provenance and qualification of the new results while preserving the lineage to both the prior and replacement inputs.

A derived quantity does not become a direct measurement merely because one of its inputs was measured. Its status remains **derived**, with lineage that can be described, for example, as *derived from measured evidence* or *derived from measured and provisional inputs*. If a dependency changes, the derivation must be rerun; merely changing its displayed status is not sufficient.

This distinction is important for acoustic and electromechanical quantities. For example, an effective reactive-mass representation obtained from the low-frequency behaviour of a measured (Z_{\mathrm{rad}}(f)) is a derived property of that declared acoustic-load model and coordinate. It is not automatically the driver's moving mass \\(M_{ms}\\). Any inference about driver moving mass requires a derivation that isolates that driver property and reconciles the acoustic reference condition and other assumptions.

### Propagating qualification to outputs

A run report should expose the evidence and assumptions on which each output depends. If an output depends on a provisional (C_{ms}), then dependent results such as resonance frequency, system (Q), and a coupled LEM result must remain visibly qualified by that provisional input. Qualification propagates through the transitive dependency closure, not just through the immediate inputs named by the final calculation.

A conservative summary may report the least-supported or most cautionary qualification among the relevant dependencies, but this should be a derived view—not a single global ordinal ranking of statuses. **Sourced**, **measured** and **derived** describe different provenance/evidence relationships; they are not successive points on one universal quality scale. A sourced value may have an unresolved convention, a measured value may have substantial uncertainty, and a derived value may be strongly supported by well-characterised measured inputs. A simple ranking would hide these distinctions.

Keep the underlying dimensions visible, including as applicable:

- **Origin/evidence:** synthetic, sourced, observed/measured, or unknown;
- **Derivation:** direct input or derived, with transformation and dependency lineage;
- **Assumption status:** measured/sourced basis, provisional scenario, unresolved convention, or explicit model idealisation;
- **Uncertainty and variation:** reported, estimated, explored by range/sensitivity, or not yet characterised;
- **Execution state:** executable, blocked by a missing dependency, or stale pending recomputation;
- **Validation scope:** which source, measurement, analytical calibration or numerical checks have been completed, and their limits;
- **Predictive correspondence:** whether and under what conditions the result has been compared with the relevant physical system.

The run-level summary can then make a concise qualification statement while retaining the reasons and lineage behind it. For example, an output may be *executable; derived from sourced and provisional inputs; sensitivity to the provisional input not yet assessed; not validated against a physical unit*. Another may be *executable; derived from measured inputs; numerical method checked within the stated domain; physical predictive correspondence not yet assessed*. These are examples of reporting distinctions, not fixed status labels or acceptance categories.

Execution, evidence qualification, validation and predictive correspondence must not collapse into one Boolean or one ordered status. A calculation can be executable while using provisional inputs; a measured input does not by itself validate the model; a numerically validated method does not establish predictive correspondence to a particular physical driver.

### Run-local completeness and initial sequencing

Completeness is assessed for the requested run and its outputs, against the dependency closure actually used. It is not a global property that must be achieved by a driver parameter set before any part of the pipeline can run. Different outputs from the same run may have different dependencies and therefore different qualifications. An acoustic prescribed-velocity field, for example, need not inherit uncertainty from an electrical parameter it does not use; a voltage-driven coupled response that depends on that parameter must inherit it.

The first working application should use the currently specified physical drivers—Alpha-15A, Beta-12LTA and FT17H—with available evidence and explicitly declared provisional scenarios for gaps. The architecture should nevertheless accommodate idealised synthetic archetypes and other real drivers with published data through the same dependency and qualification model. Those additional parameter-set origins need not be populated before the current physical-driver path can proceed.

No dependency-graph implementation, automated invalidation/recomputation engine, run-report schema or qualification algorithm is implemented by this documentation change. The appropriate representation and granularity should be refined when a concrete calculation exposes what must be tracked. The distinctions above establish the information that should remain reconstructable without prematurely fixing a software design.

## Preliminary Beta-12LTA source record

A first concrete published-data example is recorded in [the preliminary Beta-12LTA source record](beta-12lta-preliminary-source-record.md). It preserves the Eminence American Standard Series datasheet and a 2008 diyAudio post reporting an average for two units as independent parameter projections. Their Fs, Q and Vas values differ materially, while Re and Bl are relatively close. The forum post does not establish its measurement chain, unit/revision identity, individual results or uncertainty, so the discrepancy is not attributed to production tolerance or any single cause.

The forum-average set lacks Le and has incomplete measurement provenance, but some missing mechanical quantities can be conditionally derived from its reported Fs, Vas and Sd. The first bounded comparison in [the Beta-12LTA source record](beta-12lta-preliminary-source-record.md) derives Cms, Mms and Rms with explicit assumptions, and checks the reported Bl against Qes. This supports a limited low-frequency small-signal comparison; it does not provide the forum set with a sourced Le or establish a complete frequency-dependent electrical model. Do not fill Le from the datasheet without declaring a hybrid sensitivity projection. Both published sets remain preliminary inputs for exploratory modelling, not measurements of the project's physical Beta-12LTA units. Future local per-unit characterisation will be recorded separately and compared with both sources.

## Current boundaries and open questions

- No common machine-readable parameter schema or driver-model software interface is adopted by this document.
- No idealised archetype values or ranges have yet been selected.
- The Beta-12LTA now has an initial separate-source inventory for the manufacturer datasheet and a reported two-unit forum average; the latter's measurement provenance and model/revision identity remain incomplete. The FT17H published-chart records are being developed separately and are not yet a complete acoustic characterisation.
- The Alpha-15A catalogue mass/reference convention remains unresolved; this is a parameter-provenance and coupling question, not a global pipeline gate.
- The required model fidelity may differ by frequency range, driver role, excitation level and comparison purpose. Lumped small-signal parameters do not represent every distributed, nonlinear or thermal behaviour.
- No new driver, driver count, baffle, loading, crossover or amplifier choice is made here.

The next implementation step can be chosen from the questions exposed by using the model. It need not wait for all driver data to be complete.
