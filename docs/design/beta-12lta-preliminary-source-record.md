# Eminence Beta-12LTA — preliminary published parameter sources

_Status: preliminary source record for exploratory modelling; not physical-unit characterisation_  
_Recorded: 2026-12-03_

## Purpose and scope

This record preserves two distinct published parameter sources for the Eminence Beta-12LTA:

1. the manufacturer-published American Standard Series datasheet parameter set; and
2. a two-unit average reported in a 2008 diyAudio forum post.

They are retained as separate source projections so that initial models can explore the consequences of the differing values. Neither source is a measurement of the physical Beta-12LTA units intended for this project, and neither is adopted as the definitive parameter set for those units.

The data is being assembled to enable preliminary modelling while the project's own measurement capability is developed. It is not a final implementation input, a production-tolerance study, or a substitute for local electrical and acoustic characterisation.

## Source A — manufacturer datasheet

**Source identity**

- Driver designation: BETA-12LTA, Eminence American Standard Series.
- Source document: [Eminence-branded BETA-12LTA PDF mirror](https://eminence.com.mx/files/Beta_12LTA.pdf).
- Independently accessible copy: [Parts Express BETA-12LTA specification sheet](https://www.parts-express.com/pedocs/specs/290-409--eminence-beta-12lta-spec-sheet.pdf).
- The accessible PDF mirrors reproduce an Eminence-branded datasheet. The first URL is not the manufacturer's primary `eminence.com` host; the Parts Express copy is a distributor-hosted copy. The source document itself identifies the Eminence American Standard Series.
- Document revision/date and the relationship of this datasheet revision to the particular physical units available to the project have not been established here.

**Transcribed T/S and related values**

| Parameter | Datasheet value | Unit / note |
|---|---:|---|
| Fs | 45 | Hz |
| Re | 7.37 | Ω |
| Le | 0.83 | mH |
| Qms | 6.44 | — |
| Qes | 0.55 | — |
| Qts | 0.51 | — |
| Vas | 136.30 | L |
| Vd | 170.0 | cm³ |
| Cms | 0.34 | mm/N |
| Bl | 11.70 | T·m |
| Mms | 36 | g; datasheet identifies diaphragm mass including air load |
| EBP | 82 | — |
| Xmax | 3.20 | mm |
| Sd | 532.4 | cm² |
| Xlim | 8.0 | mm |
| Sensitivity | 97.7 | dB; retain the datasheet's stated figure and footnote context |

These are transcriptions of manufacturer-published values, not project measurements. The datasheet's footnotes and definitions should accompany any later use of sensitivity, power rating and excursion figures; the table alone does not establish a complete operating-limit model.

## Source B — reported two-unit average on diyAudio

**Source identity**

- Thread: [Eminence Beta 12LT system — diyAudio, page 3](https://www.diyaudio.com/community/threads/eminence-beta-12lt-system.111255/page-3).
- Post: #52, by forum member GM, dated 2008-02-05 at 8:13 pm.
- The author says the figures are an “Average of (2) units” and describes them as measured specifications used in calculating enclosure alignments.
- The post is a secondary forum report. The measurement equipment, fixture, calibration, wiring, environmental conditions, driver identities, exact model/revision, individual unit results and extraction procedure are not established by the cited post.

**Values as reported**

| Parameter | Reported two-unit average | Unit / note |
|---|---:|---|
| Fs | 53.38 | Hz |
| Re | 7.3 | Ω |
| Qms | 5.17 | — |
| Qes | 0.66 | — |
| Qts | 0.59 | — |
| Vas | 92.19 | L |
| Sd | 530.93 | cm² |
| Bl | 11.96 | T·m |
| Sensitivity | 95.33 | dB; conditions/definition not stated in the quoted post |

The post also gives the parenthetical text `(10.5933/10.5189 calc'd)` after the Bl value. Its intended relationship to the reported 11.96 T·m value is not clear from the post excerpt; preserve it as source text rather than interpreting it as another measured value.

The reported figures are an average, not two individually recoverable parameter sets. They should not be represented as per-unit data or as a statistical sample with known spread.

## Direct comparison

The following comparison uses the values as printed above. Percentage differences are calculated as:

$$
\Delta_\% = 100\left(\frac{x_{\mathrm{forum}}}{x_{\mathrm{datasheet}}}-1\right).
$$

| Parameter | Datasheet | Forum two-unit average | Difference |
|---|---:|---:|---:|
| Fs | 45 Hz | 53.38 Hz | +18.6% |
| Re | 7.37 Ω | 7.30 Ω | −0.9% |
| Qms | 6.44 | 5.17 | −19.7% |
| Qes | 0.55 | 0.66 | +20.0% |
| Qts | 0.51 | 0.59 | +15.7% |
| Vas | 136.30 L | 92.19 L | −32.4% |
| Bl | 11.70 T·m | 11.96 T·m | +2.2% |

The difference is not a uniform scaling: Re and Bl are relatively close, while Fs, Qms, Qes and Vas differ materially. These differences are large enough to produce meaningfully different preliminary model projections.

The available evidence does not identify the cause. Possible contributors include unit variation, model/revision differences, measurement conditions, extraction methods, or combinations of these. The forum thread itself contains discussion about differences between older and current 12LT/LTA versions, but the revision identity of the two units behind post #52 is not established. It would therefore be unjustified to label the discrepancy simply as normal production tolerance or to attribute it to one cause.

## Internal consistency observation

The standard relation

$$
Q_{ts}=\frac{Q_{ms}Q_{es}}{Q_{ms}+Q_{es}}
$$

gives approximately 0.507 from the datasheet Qms/Qes values and approximately 0.585 from the forum Qms/Qes values. These are consistent, within rounding, with the respective reported Qts values of 0.51 and 0.59.

This is a consistency check, not independent corroboration of Qts. Qts is commonly calculated from Qms and Qes; the source does not establish that it was independently measured.

## Use in preliminary modelling

Keep at least these projections distinct:

1. **Manufacturer datasheet projection:** use the manufacturer values as one complete published-source baseline, with the datasheet's conventions and rounding retained.
2. **Reported forum-average projection:** use only the values actually reported by the forum source. This is an incomplete parameter set and cannot independently instantiate a complete electromechanical model from the available record.
3. **Explicit hybrid sensitivity projection, if needed:** any use of forum values for some parameters and datasheet values for missing parameters must be named as a hybrid scenario. Record each substitution and its reason. Do not label it a measured driver or silently merge it into either source set.
4. **Future project-unit projection:** add measurements of the actual project driver(s) as new, per-unit records. Do not overwrite either published source set.

The forum values can support preliminary comparisons or parameter perturbations for the reported quantities. A complete voltage-driven LEM using that source alone remains blocked by missing parameters such as Le, Mms, Cms and the mechanical-loss representation required by the selected model. Supplying these from the datasheet without declaring a hybrid would erase the source distinction.

Any derived quantity must retain its dependencies. For example, a resonance or Q result calculated from a parameter set is derived from that set; it is not another independent source observation. If a later local measurement replaces an input, the affected derivations and model outputs should be recomputed while preserving the earlier run and its original source lineage.

## Relationship to the physical measurement plan

The project's eventual measurements of its own Beta-12LTA unit(s) are a separate evidence layer. The current sources are useful for preliminary modelling, but they do not establish the characteristics of those physical units.

When local characterisation is undertaken, preserve the individual unit identity, raw complex impedance data, measurement chain and calibration, connection/fixture, environmental conditions, excitation and extraction settings, derived T/S values, and any corrections or assumptions. Keep electrical impedance/T/S characterisation distinct from acoustic response measurements made with the project's calibrated microphone and REW.

The future project-unit results should be compared with both published projections. A difference should be investigated and retained with its conditions and provenance, not automatically treated as proof that one earlier source was wrong.

## Alignment discussion in the forum thread

The same forum post discusses an MLTL alignment for another participant's enclosure dimensions and comments on its damping and response. That is contextual discussion for that particular enclosure and parameter projection. It is not an open-baffle alignment recommendation and is not transferred into this project as a design conclusion.

## Current interpretation and limits

- The manufacturer datasheet and forum two-unit average are independent preliminary source records.
- The reported differences materially perturb the model inputs, but their cause and relevance to the project's actual units are unresolved.
- The forum source has incomplete measurement provenance and reports only an average; no individual unit records or measurement uncertainty are available in the cited post.
- No physical project-unit measurements, acoustic response measurements, parameter reconciliation, model validation, enclosure/alignment recommendation, crossover decision or design choice follows from this record.
- The values are suitable as provisional source material for initial model exploration, with the qualifications above retained in every dependent result.

## Related project records

- [Driver models and parameter provenance](driver-models-and-parameter-provenance.md) — current architecture for separate source sets, dependency-aware derivation and output qualification.
- [Measurement and characterisation methodology](measurement-and-characterisation-methodology.md) — intended correspondence between model projections and future physical measurements.
- [Beta-12LTA to FT17H integration investigation](https://github.com/incus-skills/open-baffle-lab/issues/3) — broader integration question; no crossover or alignment is selected here.
