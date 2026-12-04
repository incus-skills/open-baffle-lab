# Published driver-measurement charts

This directory is a working evidence record for extracting and interpreting charts published by external loudspeaker-measurement sources. It is intended to preserve continuity across investigation sessions and to provide a reviewable basis for a later pull request.

The records distinguish the source image, the visible chart observations, digitised data, interpretation and any subsequently fitted model. A digitised trace is not a replacement for the source image and is not automatically a calibrated measurement dataset.

## Working principles

- Preserve the original source URL, article URL, image identity, capture/access context and any visible acquisition metadata.
- Retain the source chart independently of digitised values.
- Record axis calibration, coordinate transforms, sampling choices, extraction method and estimated digitisation uncertainty.
- Distinguish values read directly from the instrument display (such as a cursor readout) from values estimated from pixels.
- Keep magnitude and phase separate; do not infer one from the other.
- Treat interpretation and equivalent-circuit fitting as derived analysis, not source observations.
- Preserve unresolved measurement conditions and calibration provenance.
- Use Mermaid as the canonical source for diagrams, in accordance with the repository's adopted Diagram Policy revision 2.2. Mermaid `xychart-beta` may be used for compact chart summaries where its categorical/equal-spacing representation does not misstate the underlying axis. For logarithmic frequency data, state clearly when the chart uses equally spaced log-frequency samples rather than a true logarithmic axis. The CSV/source data remains authoritative for numerical work.

## Current source record

- [Fostex FT17H — manufacturer specifications and response graph](fostex-ft17h/fostex-primary-source-record.md)
- [Fostex FT17H — published independent measurements](fostex-ft17h/README.md)
- [Fostex FT17H — parameter and model-input record](fostex-ft17h/parameter-record.md)

The manufacturer record is the primary source layer for FT17H specifications and the published response/impedance graph. The independent-measurement record remains separate. The parameter record inventories both evidence layers, identifies unknown inputs and provides a separate provisional-scenario mechanism. It does not assign invented values to pending chart data.

## Measurement material still to process

The source material identified for this work includes the following chart groups. These are pending until the corresponding original images have been supplied, inspected and recorded:

1. **Mesure de la courbe de réponse** — frequency-response curve.
2. **Mesures Magnitude et Phase** — magnitude and phase measurements.
3. **Mesure des taux de distorsion des harmoniques (à niveau moyen +)** — harmonic-distortion measurements at medium-plus level.
4. **Mesure du group delay** — group-delay measurement.
5. **Visualisation Burst Decay et Sonogram** — burst-decay and sonogram visualisations.

The impedance screenshot already supplied for the FT17H is recorded separately. Do not assume that the pending chart groups share its acquisition setup, calibration, stimulus level, microphone position, smoothing, gating or other conditions. Extract those details from each source where visible; otherwise leave them unknown.

## Resume point

Continue with the remaining original chart images from the FT17H article/source. For each image:

1. Preserve the original image and source identity.
2. Establish what the axes, units, scales, legend and acquisition annotations actually show.
3. Assess whether the image supports qualitative observation, approximate digitisation, model constraints or stronger comparison.
4. Digitise only to the level supported by the image; retain uncertainty and extraction limitations.
5. Add a Mermaid chart summary only where it faithfully represents the data and its axis semantics.
6. Record observations separately from interpretations and fitted models.

Do not treat the current impedance extraction as evidence that the remaining charts are already processed.
