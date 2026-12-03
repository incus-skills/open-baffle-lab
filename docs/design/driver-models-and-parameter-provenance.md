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

## Current boundaries and open questions

- No common machine-readable parameter schema or driver-model software interface is adopted by this document.
- No idealised archetype values or ranges have yet been selected.
- The completeness and provenance of the Beta-12LTA and FT17H parameter sets have not yet been inventoried in this note.
- The Alpha-15A catalogue mass/reference convention remains unresolved; this is a parameter-provenance and coupling question, not a global pipeline gate.
- The required model fidelity may differ by frequency range, driver role, excitation level and comparison purpose. Lumped small-signal parameters do not represent every distributed, nonlinear or thermal behaviour.
- No new driver, driver count, baffle, loading, crossover or amplifier choice is made here.

The next implementation step can be chosen from the questions exposed by using the model. It need not wait for all driver data to be complete.
