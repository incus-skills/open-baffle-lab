# Published driver-measurement charts

This directory is a working evidence record for extracting and interpreting charts published by external loudspeaker-measurement sources. It is intended to preserve continuity across investigation sessions and to provide a reviewable basis for a later pull request.

The records distinguish the source image, the visible chart observations, digitised data, interpretation and any subsequently fitted model. A digitised trace is not a replacement for the source image and is not automatically a calibrated measurement dataset. This workflow concerns externally published charts where the underlying numerical acquisition data is not available: the chart is the source artifact for digitisation, and extracted values are derived from it. This must not be generalized to project measurements, for which acquired measurement data (or another native acquisition artifact, including an instrument-generated image where that is the actual acquisition output) is primary evidence. Project-generated plots are reproducible representations whose lineage points back to acquired data and recorded transformations.

## Working principles

- Preserve the original source URL, article URL, image identity, capture/access context and any visible acquisition metadata.
- Retain the source chart independently of digitised values.
- Record axis calibration, coordinate transforms, sampling choices, extraction method and estimated digitisation uncertainty.
- Distinguish values read directly from the instrument display (such as a cursor readout) from values estimated from pixels.
- Keep magnitude and phase separate; do not infer one from the other.
- Treat interpretation and equivalent-circuit fitting as derived analysis, not source observations.
- Preserve unresolved measurement conditions and calibration provenance.
- Use Mermaid as the canonical diagram source, in accordance with the repository's adopted Diagram Policy revision 2.2. Mermaid `xychart-beta` may be used for compact chart summaries where its categorical/equal-spacing representation does not misstate the underlying axis. For logarithmic frequency data, state clearly when the chart uses equally spaced log-frequency samples rather than a true logarithmic axis. The CSV/source data remains authoritative for numerical work.

## Current source record

- [Fostex FT17H — manufacturer specifications and response graph](fostex-ft17h/fostex-primary-source-record.md)
- [Fostex FT17H — published independent measurements](fostex-ft17h/README.md)
- [Fostex FT17H — ARTA frequency-response chart record](fostex-ft17h/frequency-response.md)
- [Fostex FT17H — parameter and model-input record](fostex-ft17h/parameter-record.md)

The manufacturer record is the primary source layer for FT17H specifications and the published response/impedance graph. The independent-measurement record remains separate. The parameter record inventories both evidence layers, identifies unknown inputs and provides a separate provisional-scenario mechanism. It does not assign invented values to pending chart data.

## Measurement material still to process

The following groups have been supplied and recorded to different stages:

1. **Impedance magnitude and phase (LIMP)** — initial digitisation recorded; phase trace remains provisional pending visual audit.
2. **Mesure de la courbe de réponse** — ARTA spectrum-magnitude screenshot inspected and digitised; calibration and acoustic measurement conditions remain unknown.
3. **Mesures Magnitude et Phase** — [record](fostex-ft17h/magnitude-phase.md); magnitude digitised above the 100 dB display floor; phase trace documented but quantitative extraction remains pending.
4. **Mesure des taux de distorsion des harmoniques (à niveau moyen +)** — supplied and inspected; source record created; numerical digitisation pending.
5. **Mesure du group delay** — image not yet supplied/inspected.
6. **Visualisation Burst Decay et Sonogram** — images not yet supplied/inspected.

The screenshots are separate observations. Do not assume that they share acquisition setup, calibration, stimulus level, microphone position, smoothing, gating or other conditions. Extract those details from each source where visible; otherwise leave them unknown.

## Resume point

Continue with the remaining FT17H chart images from the article/source. The harmonic-distortion screenshot has already been supplied and inspected; its trace digitisation remains outstanding. Group delay and burst-decay/sonogram images have not yet been supplied in this workstream. For each image:

1. Preserve the original image and source identity.
2. Establish what the axes, units, scales, legend and acquisition annotations actually show.
3. Assess whether the image supports qualitative observation, approximate digitisation, model constraints or stronger comparison.
4. Digitise only to the level supported by the image; retain uncertainty and extraction limitations.
5. Add a Mermaid chart summary only where it faithfully represents the data and its axis semantics.
6. Record observations separately from interpretations and fitted models.

Do not treat a digitised chart as calibrated raw measurement data, and do not treat the completion of one chart as evidence that the remaining chart groups have been processed.
