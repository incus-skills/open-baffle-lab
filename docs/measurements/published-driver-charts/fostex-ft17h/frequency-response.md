# Fostex FT17H — published measurement record

## Source identity

The companion [Fostex manufacturer specifications and response-graph record](fostex-primary-source-record.md) captures the primary-source specifications and graph separately from the third-party measurements documented below. The manufacturer graph is not the same source as the ARTA spectrum screenshot recorded here.

- Driver: Fostex FT17H
- Article: [Fostex FT17H — mes enceintes acoustiques](https://www.mes-enceintes-acoustiques.com/2019/09/fostex-ft17h.html)
- Source language: French. Repository documentation is maintained in English; original French chart titles are retained where useful for source identification.
- Impedance image: [Original LIMP impedance screenshot](https://img.over-blog-kiwi.com/2/26/97/89/20190919/ob_93fa2d_z-tw-2.jpg)
- Frequency-response image: supplied by the user as an original-size 1200 × 749 image attachment. The article is the source context; a direct public image URL has not yet been independently established.
- Frequency-response screenshot filename in the supplied attachment: `ob_5d6179_rep-tw-2.jpg`
- Retrieval status: article URL above is the known external retrieval route; a direct public URL for this exact image has not been independently established. The supplied attachment's SHA-256 identifies the captured file but cannot reconstruct it.
- SHA-256 of supplied JPEG: `cea29b92fb241ba7f0daf800b8d1ca3bf6a87b4d7899a7653af36ac885cf033c`
- Visible Windows taskbar date/time: 17/08/2019, 16:38
- Measurement software: ARTA
- Generator: Pink noise
- Sampling frequency: 48,000 Hz
- FFT size: 65,536
- Window: Uniform
- Averaging: Linear, 10 averages
- Spectrum display: magnitude in dB re 20 µPa, 1/6-octave smoothing
- Displayed plot span: approximately 20 Hz–20 kHz; vertical scale 70–140 dB
- Microphone identity/calibration, acoustic measurement geometry, distance, orientation, gating, room conditions and absolute level calibration: not established by this screenshot.

These are published source observations, not measurements made by the Open Baffle Lab project. The screenshot's dB re 20 µPa label is retained verbatim; without microphone and signal-chain calibration and measurement geometry, do not treat the trace as a verified absolute sensitivity or free-field on-axis response.

## Frequency-response screenshot: direct observations

The chart title reads `Spectrum magnitude dB re 20uPa (1/6 oct)`. The displayed trace rises gradually from around 80 dB at the low-frequency edge, rises more steeply through the upper midrange, and forms a broad high-level region between approximately 3.5 and 7 kHz. It then trends downward, with visible local irregularities in the upper treble and a pronounced decline toward 20 kHz.

These are descriptions of the displayed trace only. They do not establish why the response has this shape or whether it represents a calibrated free-field response.

The ARTA cursor readout at the lower left is:

- Frequency: 20.26 Hz
- Spectrum magnitude: 80.29 dB

This is a direct transcription of the instrument display. The nearest digitised curve estimate is approximately 80.4 dB; the small difference is consistent with cursor placement, trace thickness and pixel extraction.

## Digitised frequency-response data

- CSV: [ft17h-frequency-response-digitised.csv](ft17h-frequency-response-digitised.csv)
- Sampling: 120 points at 1/12-octave intervals, from 20 Hz to 19,330.55 Hz.
- Frequency mapping: logarithmic, calibrated to the displayed 20 Hz and 20 kHz plot boundaries.
- Magnitude mapping: linear, calibrated to the displayed 70–140 dB vertical axis and plot bounds.
- Extraction: green trace isolated from the supplied raster image; trace position sampled by image columns and interpolated to the 1/12-octave frequency grid.
- Cursor check: 20.26 Hz / 80.29 dB shown by ARTA; digitised trace near that frequency is approximately 80.37 dB.

The chart itself is displayed with 1/6-octave smoothing. The 1/12-octave CSV sampling is therefore an oversampled representation of the rendered curve, not 120 independent spectral observations and not a claim of 1/12-octave measurement resolution.

The CSV is a digitisation of a rendered spectrum, not raw ARTA measurement data. Pixel quantisation, trace thickness, anti-aliasing, plot-boundary selection, axis calibration and the source's 1/6-octave smoothing all limit precision. A working pixel-extraction uncertainty of roughly ±0.2–0.4 dB and frequency-coordinate uncertainty of approximately ±1–1.5% are provisional estimates only, not experimentally established bounds. Local trace fluctuations smaller than these limits should not be interpreted.

## Compact response chart

The summary below uses approximately octave-spaced samples from the digitised series. The x-axis is categorical, so this is a compact visual summary rather than a continuous logarithmic-axis plot. Use the CSV for numerical work.

```mermaid
xychart-beta
    title "Fostex FT17H — digitised ARTA spectrum magnitude"
    x-axis ["20", "40", "80", "160", "320", "640", "1.28k", "2.56k", "5.12k", "10.24k", "19.33k"]
    y-axis "dB re 20 µPa (display scale)" 75 --> 125
    line [80.37, 81.68, 83.61, 86.17, 89.01, 92.51, 98.44, 111.92, 119.98, 118.00, 107.29]
```

## Interpretation boundary

This record preserves what the chart displays and the visible acquisition settings. It does not establish the microphone calibration, acoustic geometry, room contribution, gating, reference distance, or absolute SPL calibration. Consequently, do not use this trace directly as an absolute driver sensitivity specification, a calibrated free-field response, or a definitive crossover target.

The curve may still provide useful qualitative evidence about the response shape in the conditions of the published measurement. Any future comparison with manufacturer data, other published measurements or Open Baffle Lab measurements must first account for differences in measurement conditions and display processing.

No response equalisation, crossover values or design decisions follow from this record alone.

## Remaining source images

The other chart groups have different capture states; they are not all awaiting initial processing. The magnitude trace from `Mesures Magnitude et Phase` has been digitised, while quantitative phase extraction remains unaccepted. The harmonic-distortion image has been captured and inspected, but its D2/D3/D4 curves have not yet been digitised. Group-delay and burst-decay/sonogram images remain to be supplied and inspected. The [published driver-measurement charts index](../README.md) is the authoritative current inventory.

Do not assume these observations share the ARTA spectrum screenshot's acquisition setup or the LIMP impedance screenshot's measurement conditions.

## Continuity / next action

1. Obtain and preserve the original-size group-delay and burst-decay/sonogram images when available.
2. Establish recoverable direct image URLs or other accessible source artifacts for the already supplied ARTA screenshots; a checksum alone does not make an image recoverable.
3. Inspect each remaining chart's axes, scales, annotations and conditions before deciding whether digitisation is worthwhile.
4. Revisit the phase extraction in the impedance record against its original pixels.
5. If raw ARTA/LIMP data or native exports can be obtained, prefer them over chart digitisation and retain both with provenance.
6. Only after the observations are stable, consider derived modelling. Keep fitted parameters and residuals separate from source observations.
