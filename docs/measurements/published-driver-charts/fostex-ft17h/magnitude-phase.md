# Fostex FT17H — ARTA magnitude and phase chart

## Source identity

- Driver: Fostex FT17H
- Article/source: [Fostex FT17H — mes enceintes acoustiques](https://www.mes-enceintes-acoustiques.com/2019/09/fostex-ft17h.html)
- Original image supplied in this investigation: `ob_2ee6ac_m-ph-tw2.jpg`
- Image dimensions: 1200 × 749 pixels
- Image SHA-256: `4cc8d2955e21d96236f175908c7ceefcfb949443e4e6c7c54ca3a88c9fb3bb28`
- Software/title: ARTA, “Smoothed frequency response (Untitled)”
- Screenshot date/time visible: 17/08/2019, 16:41
- Magnitude label: `FR Magnitude dB re 20uPa/V (1/6 oct)`
- Phase label: `Phase (°)`
- Smoothing shown: 1/6 octave
- Displayed frequency range: approximately 20 Hz–20 kHz

The source image was supplied as a conversation attachment. Its checksum is recorded above for identity, but the image binary has not been added to this repository branch. The article URL above is the known external retrieval route; a direct public URL for this exact image has not been independently established. A checksum identifies the supplied artifact but cannot reconstruct it. Do not infer any measurement setup not visible in the screenshot.

## Directly visible source observations

The screenshot presents a green magnitude trace and a pale phase trace against a logarithmic frequency axis.

The magnitude axis is restricted to 100–150 dB. The green trace is clipped at the lower plot boundary at low frequencies; the displayed magnitude trace first becomes visible at approximately 443 Hz. This is a display-range limitation, not evidence that the driver has no response below that frequency.

The right-hand phase axis is labelled in degrees and spans approximately -180° to +180°. The phase trace wraps repeatedly at higher frequencies. The cursor readout at the bottom of the screenshot is:

- Frequency: 20.1 Hz
- Magnitude: 80.39 dB
- Phase: 146.5°

This cursor value is a direct transcription of the screenshot. The cursor magnitude is below the displayed magnitude-axis floor, so it cannot be validated against the visible green trace in this image.

The magnitude unit is dB re 20 µPa/V. It is not the same stated reference as the earlier ARTA spectrum screenshot, labelled dB re 20 µPa. Do not combine or compare their absolute levels without establishing the measurement scaling and conditions.

## Acquisition and display details

Visible information is limited to the labels and controls in the screenshot:

- Smoothing: 1/6 octave.
- Magnitude display: 100–150 dB re 20 µPa/V.
- Phase display: approximately -180° to +180°.
- Frequency display: approximately 20 Hz–20 kHz.

The screenshot does not establish the microphone, microphone calibration, distance, orientation, drive voltage at the loudspeaker terminals, gating/window, environment, driver mounting, reference channel, or whether the magnitude has been normalized. These remain unknown.

## Magnitude digitisation

- CSV: [ft17h-magnitude-phase-digitised.csv](ft17h-magnitude-phase-digitised.csv)
- Sampling grid: 120 points at 1/12-octave intervals from 20 Hz to 19,330.55 Hz.
- Frequency axis: logarithmic, calibrated to the displayed 20 Hz and 20 kHz plot boundaries.
- Magnitude axis: linear, calibrated to the displayed 100–150 dB range.
- Extracted magnitude samples: 66 of 120. Samples below the visible 100 dB display floor are left blank.
- First visible trace region: approximately 443 Hz.
- The 1/12-octave sample spacing is denser than the displayed 1/6-octave smoothing. These samples are interpolated digitisation points, not independent spectral measurements.

The digitised magnitude values are readings from a rendered chart. Trace thickness, anti-aliasing, pixel quantisation, chart-boundary calibration and display scaling contribute uncertainty. No experimentally established uncertainty or calibration accuracy is available.

## Phase assessment

The phase trace is visibly present and its cursor value at 20.1 Hz is 146.5°. The trace wraps repeatedly through the displayed ±180° range at higher frequencies.

A quantitative phase CSV has deliberately not been accepted in this record. The plotted phase contains wrap discontinuities and multiple steep/overlapping segments; a simple continuity-based pixel trace extraction can follow the wrong branch or bridge a wrap. The cursor value is retained as a direct source observation. A phase digitisation should be added only after a visually audited extraction that preserves wrap locations and distinguishes trace pixels from grid and cursor artefacts.

Do not unwrap the phase automatically or interpret it as a causal/acoustic delay without establishing the phase reference and measurement chain.

## Compact magnitude chart

This summary uses equally spaced log-frequency samples selected from the digitised CSV. Its x-axis is categorical and does not represent a continuous logarithmic scale. The CSV remains authoritative for numerical use.

```mermaid
xychart-beta
    title "Fostex FT17H — ARTA magnitude (digitised display)"
    x-axis ["453", "905", "1.81k", "3.62k", "7.24k", "14.48k", "19.33k"]
    y-axis "dB re 20 µPa/V" 95 --> 150
    line [100.2, 112.9, 124.9, 144.6, 144.9, 137.0, 129.5]
```

The chart is a compact display summary, not a calibrated response curve and not a substitute for the source image or CSV.

## Interpretation boundary

The displayed magnitude rises strongly through the midrange into a broad high-level region around several kilohertz, then declines and becomes irregular at the upper end. These are descriptions of the displayed trace only.

No sensitivity value, crossover recommendation, acoustic power response, directivity behaviour, or driver transfer function is established by this image alone. The magnitude unit is per volt, but the applied voltage and measurement normalization are not given. Phase interpretation also requires knowledge of the measurement reference and signal chain.

## Continuity / next action

1. Recover the exact original image from the article or preserve the supplied source artifact in an appropriately accessible location; the checksum alone is not sufficient for reconstruction.
2. If possible, obtain the original ARTA project/export or a higher-resolution uncompressed source image.
3. Revisit phase extraction with explicit wrap detection and visual audit; retain the direct cursor observation in the meantime.
4. Establish whether the earlier ARTA spectrum screenshot and this smoothed magnitude/phase screenshot share calibration, voltage reference, microphone geometry and acquisition conditions before comparing them.
5. Continue with the harmonic-distortion, group-delay, burst-decay and sonogram images as separate source records.
