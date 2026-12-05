# Fostex FT17H — published measurement record

## Source identity

The companion [Fostex manufacturer specifications and response-graph record](fostex-primary-source-record.md) captures the primary-source specifications and graph separately from the third-party measurements documented below. The manufacturer graph is identified but not yet digitised; do not conflate it with the LIMP screenshot.

- Driver: Fostex FT17H
- Article: [Fostex FT17H — mes enceintes acoustiques](https://www.mes-enceintes-acoustiques.com/2019/09/fostex-ft17h.html)
- Impedance image: [Original LIMP impedance screenshot](https://img.over-blog-kiwi.com/2/26/97/89/20190919/ob_93fa2d_z-tw-2.jpg)
- Image filename visible in the LIMP title bar: `Z Tw 2.lim`
- Screenshot dimensions: 1200 × 749 pixels
- Visible Windows taskbar date/time: 15/08/2019, 18:13
- Measurement software visible: LIMP
- Visible sweep controls: FStart 10 Hz, Fstop 20000 Hz, Avg Linear, value 10
- Displayed plot span: approximately 20 Hz–20 kHz
- Measurement fixture, calibration, connection topology, driver mounting and environmental conditions: not established by this screenshot.

This is a published source observation. It is not a measurement made by the Open Baffle Lab project and must not be described as a project-verified physical measurement.

## Impedance screenshot: direct observations

The screenshot displays impedance magnitude in ohms (green trace, left axis) and electrical phase in degrees (light trace, right axis). The displayed magnitude axis spans 0–14 Ω; the phase axis spans approximately -90° to +90°.

The LIMP cursor readout visible at the bottom of the screenshot is:

- Frequency: 4212.48 Hz
- Magnitude: 8.24 Ω
- Phase: 5.3°

This is a direct transcription of the instrument's displayed cursor readout, not a pixel-derived estimate.

The magnitude trace appears approximately flat near 7 Ω at low frequency, rises broadly through the midrange, reaches a broad elevation around 3–4 kHz, falls modestly around 5–10 kHz, and rises again toward 20 kHz. These are visual descriptions, not fitted physical explanations.

## Digitised data

- CSV: [ft17h-impedance-digitised.csv](ft17h-impedance-digitised.csv)
- Sampling: 120 points at 1/12-octave intervals, from 20 Hz to 19,330.55 Hz.
- Frequency mapping: logarithmic, calibrated to the displayed 20 Hz and 20 kHz plot boundaries.
- Magnitude mapping: linear, using the displayed 0–14 Ω vertical axis and plot bounds.
- Phase: approximate pixel extraction from the light trace and the displayed -90° to +90° right axis. This column is explicitly provisional and requires a further visual audit before quantitative use.
- Cursor check: the nearest digitised samples around 4.2 kHz give approximately 8.24 Ω and approximately 5.6°; the screenshot cursor reads 8.24 Ω and 5.3°.

The CSV is a digitisation of a rendered chart, not raw LIMP acquisition data. Pixel quantisation, trace thickness, anti-aliasing, plot-boundary selection and axis calibration all contribute uncertainty. The previous approximate estimates of ±0.05 Ω, ±1–1.5% in frequency and ±1° in phase are working digitisation estimates only; they are not experimentally established uncertainty bounds. In particular, the phase trace should not be used for a complex-impedance fit until the extraction is visually checked.

## Compact magnitude chart

The following summary uses samples at approximately equal octave intervals. The x-axis is categorical and therefore does not reproduce a continuous logarithmic axis; it is a compact visual summary only. Use the CSV for numerical work.

```mermaid
xychart-beta
    title "Fostex FT17H — digitised impedance magnitude"
    x-axis ["20", "40", "80", "160", "320", "640", "1.28k", "2.56k", "5.12k", "10.24k", "19.33k"]
    y-axis "Impedance (ohm)" 6 --> 9
    line [6.96, 6.97, 7.00, 7.01, 7.04, 7.14, 7.39, 7.92, 8.06, 7.92, 8.80]
```

## Interpretation boundary

The broad impedance elevation and high-frequency rise are observations in the plotted trace. Their causes are not established by this image alone. Do not assign the broad elevation to a particular mechanical resonance or infer a unique voice-coil inductance from the high-frequency rise without a suitable model, measurement conditions and residual analysis.

No equivalent-circuit parameters have been fitted or accepted. No crossover values or design decisions follow from this record.

## Other FT17H chart records

The frequency-response, magnitude/phase, harmonic-distortion, group-delay, burst-decay and sonogram images are now supplied and visually inspected, with separate records where appropriate. The harmonic and group-delay cursor transcriptions are not full trace digitisation. The current state is tracked in the [published driver-measurement charts index](../README.md). The impedance screenshot does not establish the acquisition conditions or data quality of the other charts.

## Source-image preservation

Seven distinct supplied JPG chart images have now been located in the user's Library, inspected and checksummed. Their filenames, dimensions and SHA-256 identities are recorded in the [FT17H source-image inventory](source-image-inventory.md). The distortion image has two Library filenames but the files are byte-identical. These are recoverable chart-image copies, not native ARTA/LIMP numerical exports. The image bytes have not yet been committed to this repository; the inventory makes that boundary explicit.

## Continuity / next action

The companion [FT17H parameter and model-input record](parameter-record.md) inventories available and unknown inputs, records the current state of each chart group, and describes how future provisional scenarios should remain separate from source evidence.

1. Archive the seven identified JPGs in the repository or another durable project-controlled source-artifact store, verifying their SHA-256 hashes after transfer; see the [source-image inventory](source-image-inventory.md).
2. Digitise the harmonic-distortion and group-delay traces only where trace/axis separation and calibration support it; retain unknown test conditions.
3. Revisit the LIMP phase extraction against the original pixels.
4. Continue to seek original numerical exports; if native data becomes available, retain it alongside—not in place of—the chart-derived reconstruction.
5. Only after the observations are stable, consider fitting a candidate electrical model. Keep fitted parameters and residuals in a separate derived-analysis record.


## FT17H numerical source-data availability

The FT17H article page has no identified downloadable `.ZMA`, `.FRD` or other numerical measurement files. The author does provide `.ZMA`/`.FRD` files on some other driver pages (reported examples: Dynaudio Esotar T330D and SEAS Excel W21EX001). This is a publication-level availability finding, not proof that the author no longer possesses the FT17H acquisition data. The chart images and article text are the available source artifacts for this reconstruction. Seven distinct supplied chart-image copies are now located in the user's Library and identified by checksum in the [source-image inventory](source-image-inventory.md); the JPG bytes are not yet committed to this repository. Project CSVs are derived digitisation outputs, not recovered native exports.
