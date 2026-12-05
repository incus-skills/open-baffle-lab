# Fostex FT17H — parameter and model-input record

_Status: preliminary source inventory; open to revision_  
_Started: 2026-12-04_

## Purpose and scope

This record organises the parameter evidence currently available for the Fostex FT17H and identifies what remains to be extracted from its published measurement charts. It is a continuity aid for source capture and later model construction, not a completed driver characterisation or a selected electrical/acoustic model.

The current evidence is uneven and must remain source-separated. Fostex primary specifications and a manufacturer response/impedance graph are recorded separately; the manufacturer graph has not yet been digitised. The independent LIMP impedance screenshot has a 120-point chart digitisation, with its phase extraction still approximate and unaudited. Two independent ARTA magnitude chart observations have been captured and digitised to different extents: the spectrum-magnitude chart has 120 interpolated samples, while the magnitude/phase chart has 66 visible magnitude samples above its display floor and no accepted quantitative phase extraction. A separate ARTA harmonic-distortion chart has been captured and inspected, but its curves have not yet been digitised. Group delay, burst decay and sonogram images have also been supplied and qualitatively inspected; their separate records do not claim numerical trace or matrix extraction. Seven distinct supplied JPG chart images are now located in the user's Library and identified by filename and SHA-256 in the [source-image inventory](source-image-inventory.md). The JPG bytes are not yet committed to this repository. No physical FT17H measurements have been made by the Open Baffle Lab project. The user's planned OpenRefMic/REW acoustic measurement work remains future work.

Do not fill an unknown parameter with a plausible catalogue value merely to make the table appear complete. Where a calculation genuinely requires a missing numerical input, create a separately named provisional scenario with its purpose, value or range, rationale, dependencies and limitations. Keep that scenario separate from this source inventory.

## Evidence sources and current state

| Evidence item | Current record | Status and boundary |
|---|---|---|
| Fostex primary-source record | [Manufacturer specifications and response-graph record](fostex-primary-source-record.md) | Current Fostex product page/manual and April 2024 catalogue captured separately, including their differing power-rating descriptions; manufacturer response/impedance graph identified but not digitised. |
| Fostex product-page graph | [Original Fostex image](https://www.fostex.jp/cms/wp-content/uploads/2014/08/FT17H_F21.jpg) | Manufacturer-published 0°/30°/60° response and impedance graph; axes transcribed, no digitisation yet, measurement conditions not established. |
| Fostex 2024 catalogue | [Speaker Components catalogue (PDF)](https://www.fostex.jp/wp/wp-content/uploads/202404_Speaker_Components.pdf) | Separate source edition with response/impedance graph and 10 W rated-input statement; do not merge with the 30 W music-input statement. |
| Published FT17H article | [Fostex FT17H — mes enceintes acoustiques](https://www.mes-enceintes-acoustiques.com/2019/09/fostex-ft17h.html) | Article is the external retrieval route for the supplied chart images. Direct public image URLs have only been established for the LIMP impedance screenshot; the seven supplied JPG copies are identified by filename and SHA-256 in the [source-image inventory](source-image-inventory.md), and are recoverable from the user's Library. Their bytes are not yet committed to this repository. A checksum identifies an artifact but does not reconstruct it. |
| LIMP impedance screenshot | [Original image](https://img.over-blog-kiwi.com/2/26/97/89/20190919/ob_93fa2d_z-tw-2.jpg) | Source image identified; 120-point digitisation exists. |
| Impedance digitisation | [ft17h-impedance-digitised.csv](ft17h-impedance-digitised.csv) | Digitised chart data. Magnitude is pixel-derived; phase is explicitly approximate and requires visual audit. Not raw LIMP data. |
| LIMP cursor transcription | Recorded in the [published measurement README](README.md) | Direct transcription at 4212.48 Hz: 8.24 Ω and 5.3°. This is one displayed cursor observation, not a complete impedance measurement record or a DC resistance measurement. |
| Manufacturer frequency response | Sourced graph identified, not digitised | Fostex graph includes 0°/30°/60° traces; no measurement conditions established from the visible image. See [manufacturer source record](fostex-primary-source-record.md). |
| ARTA spectrum magnitude | Captured and digitised | 120 interpolated samples from the 1/6-octave-smoothed chart; labelled dB re 20 µPa. Microphone calibration, geometry, environment and absolute SPL calibration are unknown. See [frequency-response record](frequency-response.md). |
| ARTA magnitude/phase chart | Magnitude digitised; phase not quantitatively extracted | 66 magnitude samples are visible above the 100 dB display floor; lower samples are blank. Phase cursor transcription is 146.5° at 20.1 Hz, but no phase curve has been accepted. Magnitude label is dB re 20 µPa/V; applied voltage and reference conditions are unknown. See [magnitude/phase record](magnitude-phase.md). |
| ARTA harmonic distortion | Captured and inspected; digitisation pending | Separate D2, D3 and D4 traces are visible against a logarithmic percentage axis; title says “à niveau moyen +”. Numeric stimulus/output level and full setup are not established. See [harmonic-distortion record](harmonic-distortion.md). |
| Group delay | Captured and qualitatively inspected | Cursor transcription 20.1 Hz / 4.626 ms; author-reported approximately 0.4 ms conclusion kept distinct; no trace digitisation. See [group-delay record](group-delay.md). |
| Burst decay and sonogram | Captured and qualitatively inspected | Burst-decay display shows 2.78 ms gating annotation and extent to 30 periods; sonogram has period coordinate and logarithmic intensity/colour scale. No numerical extraction. See [burst-decay](burst-decay.md) and [sonogram](sonogram.md). |
| Project physical-unit measurements | None recorded | Not measured. |

The existing impedance record documents the screenshot dimensions, visible LIMP controls, plot axes, cursor readout, digitisation mapping and limitations. Refer to the [published measurement record](README.md) rather than duplicating those details here.

## Parameter inventory

The entries below describe the present evidence state, not a checklist that must be completed before any model can run.

| Parameter or observable | Current status | Present evidence / limitation | Re-entry condition |
|---|---|---|---|
| Terminal impedance magnitude (Z(f)) | Digitised, provisional extraction | 120 samples from the published LIMP plot, 20 Hz–19.33 kHz; rendered-chart digitisation, not native acquisition data | Reinspect source pixels; replace with native export if obtained |
| Terminal impedance phase (phi(f)) | Digitised, approximate | Existing CSV phase trace is explicitly provisional and visually unaudited | Audit against original image; preserve phase wrapping/reference |
| DC resistance (R_e) | Unknown | The plotted low-frequency impedance magnitude is not a direct DC resistance measurement | Obtain source value with definition or measure the physical unit |
| Nominal impedance | Sourced | Fostex specifies 8 Ω; this is not DC resistance and does not replace Z(f) | Retain source edition; compare with project-unit measurement when available |
| Voice-coil inductance or electrical equivalent model | Unknown | No fitted electrical model is accepted; high-frequency impedance rise alone does not uniquely identify (L_e) | Obtain suitable source/measurement evidence and assess model residuals |
| Acoustic frequency-response magnitude | Multiple source-specific observations digitised; not calibrated | Fostex graph provides 0°/30°/60° traces but remains undigitised. Independent ARTA spectrum chart has 120 interpolated samples, labelled dB re 20 µPa; ARTA magnitude/phase chart has 66 visible samples labelled dB re 20 µPa/V. Their conditions and references are not established as equivalent. | Digitise manufacturer angular traces separately; establish the two ARTA charts' measurement references before comparison; retain each source layer |
| Acoustic phase response | Cursor observation only; curve not accepted | ARTA magnitude/phase chart shows wrapped phase and a direct cursor transcription of 146.5° at 20.1 Hz. Phase reference, delay treatment and measurement chain remain unknown. | Visually audit wrap locations and trace identity before accepting a quantitative phase extraction; establish reference and delay conventions |
| Sensitivity / reference efficiency | Sourced nominal value | Fostex states 96 dB/W (1 m); exact graph test conditions are not established | Preserve source wording and compare only against measurements with compatible references |
| Harmonic distortion by order | Source chart captured; curves not digitised | ARTA chart visibly separates D2, D3 and D4 and uses a logarithmic percentage axis. Title indicates “à niveau moyen +”; numeric test level and full setup are not established. | Digitise each harmonic trace only after axis/trace separation is checked; recover stimulus/output level and measurement conditions if possible |
| Group delay | Qualitative source observation | Cursor transcription and author's reported conclusion are recorded separately; no point-by-point extraction and reference/processing remain incomplete | Establish definition/reference/processing before quantitative interpretation |
| Burst decay / sonogram features | Qualitative source observation | Both displays inspected; no numerical surface, trace, resonance or decay-time extraction accepted | Establish axes, time/frequency scales, intensity calibration and display settings before quantitative use |
| Directivity / angular response | Sourced graph, not digitised | Manufacturer graph identifies 0°, 30° and 60° traces; not a full 3D directivity field | Digitise angular traces and compare with installed/project measurements |
| Power rating | Sourced, source wording differs | Product page/manual state 30 W music input; April 2024 catalogue states 10 W rated input. Rating bases are not reconciled. Excursion remains unknown. | Preserve both statements; establish definitions before using as an operating limit |
| Horn/diaphragm acoustic representation | Unknown | No validated source geometry, phase-centre, directivity or equivalent acoustic transfer representation has been established | Define only to the fidelity required by a declared model question |
| Physical-unit parameter set | Not measured | No project measurement record exists | Identify each physical unit and preserve the measurement chain and raw observations |

“Unknown” means no defensible value is presently available in this record; it does not mean zero or that the quantity is irrelevant. “Digitised” means extracted from a rendered chart and remains dependent on image resolution, axis calibration, trace thickness and extraction choices. “Derived” should be used only for a calculation with explicit inputs and a reproducible transformation. “Provisional” is reserved for an explicitly selected numerical assumption or range in a named exploratory scenario.

## Model-input boundaries

The manufacturer specification and response-graph evidence is now recorded in the companion [Fostex primary-source record](fostex-primary-source-record.md). It should be the primary FT17H source layer for preliminary modelling. The independent LIMP and forthcoming chart measurements remain separate evidence layers, not replacements or silent corrections.

The FT17H is being investigated as a horn tweeter. Do not automatically impose a generic low-frequency electromechanical T/S model merely because that representation is available elsewhere in the project. The appropriate representation depends on the question and on what the source evidence supports.

Potential model inputs may include:

- frequency-dependent terminal impedance, including magnitude and phase;
- acoustic response magnitude and phase under declared measurement conditions;
- sensitivity under a clearly stated reference convention;
- distortion versus frequency and test level, retaining individual harmonic orders where the source permits;
- group delay and time/frequency decay observations, with their processing conventions;
- source geometry, acoustic axis, directivity and relative acoustic timing where supported.

These are candidate evidence domains, not a claim that all are available or required for every calculation. In particular, a published chart's response or distortion curve is conditional on its measurement setup. Do not treat it as a free-field, on-axis, calibrated or level-independent property unless the source establishes those conditions.

A fitted electrical or acoustic representation belongs in a separate derived-analysis record. Preserve the digitised observations and the source image independently of any smoothing, interpolation, curve fit or equivalent model. A fitted curve must not overwrite the digitised points.

## Provisional scenarios and dependency lineage

The source inventory deliberately contains no invented numerical placeholders. If a later calculation cannot proceed without a missing input:

1. State the calculation question and identify the exact missing dependency.
2. Create a named provisional scenario, not a value inserted into this source record.
3. Give the assumed value or range, units, rationale, applicable frequency/level domain and any relevant source constraints.
4. Record which outputs depend on that assumption and retain it in each run's input snapshot.
5. Keep alternative plausible scenarios separate when the evidence does not discriminate between them.
6. When a sourced or measured input becomes available, mark dependent calculations stale relative to the revised parameter set and recompute them. Preserve the earlier run and its original assumptions.

A conceptual dependency path for this driver is:

`source image / source statement
  → captured chart and acquisition annotations
  → digitised observations
  → corrected or transformed observations (if justified)
  → derived parameter or fitted representation
  → driver/acoustic model input
  → driver-to-baffle integration projection`

Each arrow is a transformation with its own provenance and limitations. Not every chart necessarily feeds every model. For example, a group-delay trace should not be treated as an independent substitute for complex phase response without understanding how it was calculated. Likewise, harmonic-distortion observations at one test level do not establish distortion behaviour at another level.

Qualification is dependency-specific. An output that uses a provisional response curve must carry that qualification; an output that uses only a separate impedance input need not inherit unrelated missing response-chart status. Evidence origin, digitisation, derivation, assumptions, measurement conditions and model validity should remain separately visible rather than collapsed into one confidence label.

## Chart-capture register

This register distinguishes source-image capture, inspection and digitisation. These are separate states; a captured image is not necessarily digitised, and a digitised magnitude does not imply that phase has been extracted.

| Source chart group | Capture state | Questions to resolve before digitising |
|---|---|---|
| Mesure de la courbe de réponse | Captured, inspected and digitised | 1/6-octave-smoothed ARTA spectrum magnitude, labelled dB re 20 µPa; 120 interpolated samples. Microphone calibration, geometry and absolute SPL reference remain unknown. |
| Mesures Magnitude et Phase | Captured, inspected; magnitude digitised; phase not accepted | Magnitude axis is clipped below 100 dB; 66 samples retained. Phase trace wraps repeatedly; cursor value retained, quantitative phase curve deferred pending visual audit and reference recovery. |
| Mesure des taux de distorsion des harmoniques (à niveau moyen +) | Captured and inspected; digitisation pending | D2/D3/D4 traces and logarithmic percentage axis visible. Numeric test level and complete measurement conditions remain unknown. |
| Mesure du group delay | Captured and qualitatively inspected | Definition/reference/processing still require resolution before quantitative interpretation; see [group-delay record](group-delay.md) |
| Visualisation Burst Decay et Sonogram | Captured and qualitatively inspected as two distinct displays | Burst-decay gating/period annotations and sonogram period/intensity scales recorded separately; see [burst-decay](burst-decay.md) and [sonogram](sonogram.md) |

For each image, retain the original image and source identity, record the visible annotations before extraction, and assess whether pixel digitisation is meaningful. Do not assume that the five chart groups share the LIMP impedance screenshot's acquisition setup. If a chart does not support reliable numerical extraction, preserve a qualitative observation and the reason for declining digitisation.

French wording is retained where it identifies the source chart. Explanatory text and repository records remain in English.

## Current executable scope and open questions

Work that can proceed now:

- inspect and audit the existing impedance digitisation against its original image;
- preserve the direct cursor transcription separately from pixel-derived samples;
- audit the two ARTA magnitude digitisation procedures and preserve their distinct reference conventions;
- digitise the captured D2/D3/D4 chart only to the extent supported by its axes and trace separation;
- archive the seven identified JPGs in a durable project-controlled source-artifact store, verifying checksums after transfer;
- later compare source-derived curves under a common, explicitly declared model and observation domain.

Work that must wait for additional evidence:

- quantitative acoustic response and sensitivity modelling from the pending response charts;
- phase-sensitive acoustic integration using the pending magnitude/phase chart until its reference convention is known;
- level-dependent distortion constraints until test level and harmonic definitions are captured;
- decay or group-delay interpretation until the relevant axes and processing are understood;
- a fitted electrical model until the phase digitisation is audited and the measurement/source conventions are adequate;
- claims about the actual project FT17H units until they are measured and identified.

No crossover frequency, equalisation, attenuation, polarity, delay, amplifier operating point or driver suitability decision is made by this record. No physical measurement or validation is claimed.

## Continuity

- Source image and digitisation details: [published measurement record](README.md).
- Chart inventory and capture method: [published driver-measurement chart index](../README.md).
- General parameter provenance direction: [driver models and parameter provenance](../../../design/driver-models-and-parameter-provenance.md).
- Physical measurement correspondence: [measurement and characterisation methodology](../../../design/measurement-and-characterisation-methodology.md).

Resume with the captured harmonic-distortion chart and consider trace digitisation only where the source representation and axis support it. The group-delay, burst-decay and sonogram images are no longer unseen: they have been qualitatively inspected and separately recorded. Archive the identified JPGs in a durable project-controlled store, then audit the existing digitisations. Do not describe the FT17H as characterised: no project physical-unit measurements, validated phase transfer function or calibrated acoustic response are available.


## Published chart inventory — subsequent inspection

The group-delay image is now supplied and qualitatively inspected; its displayed cursor transcription is 20.1 Hz / 4.626 ms. The author-reported approximately 0.4 ms conclusion is distinct from our observation of the full plotted curve. See [group-delay record](group-delay.md).

The burst-decay waterfall and sonogram have each been supplied and qualitatively inspected. The waterfall displays a 2.78 ms gating annotation and a period extent to 30 periods; the sonogram displays its own period and logarithmic intensity/colour scales. See [burst-decay record](burst-decay.md) and [sonogram record](sonogram.md). Their relationship to a common acquisition/processing state has not been established.

## Availability of native numerical exports

The FT17H article page has no identified downloadable `.ZMA`, `.FRD` or other numerical measurement files. The same author's pages for some other drivers reportedly provide `.ZMA` and `.FRD` downloads (including Dynaudio Esotar T330D and SEAS Excel W21EX001). This contrast establishes that the FT17H page does not expose the same downloadable data, not that the original acquisition data has ceased to exist elsewhere. For this investigation, the chart images and article text are the available source artifacts. Existing CSVs are reconstructed digitisation outputs, not native ARTA/LIMP exports.
