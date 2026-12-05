# Fostex FT17H — harmonic-distortion chart

## Source identity

- Driver: Fostex FT17H
- Article/source: [Fostex FT17H — mes enceintes acoustiques](https://www.mes-enceintes-acoustiques.com/2019/09/fostex-ft17h.html)
- Original chart title: `Frequency Response and Distortions (Untitled)`
- French source caption: `Mesure des taux de distorsion des harmoniques (à niveau moyen +)`
- Source language: French; repository documentation is in English.
- Image supplied in this investigation as a conversation attachment; a direct public image URL and checksum have not yet been established.
- Software visible: ARTA
- Screenshot date/time visible: 17/08/2019, 16:40
- Frequency span: approximately 20 Hz–20 kHz
- Smoothing shown: 1/6 octave
- Magnitude label: `FR Magnitude dB re 20uPa/V (smoothed 1/6 oct)`
- Distortion axis: `D(%)`, logarithmic, displayed from approximately 0.0001% to 100%.
- Visible legend: Mg (green), D2 (light green), D3 (pink), D4 (red).

The article URL is the known external retrieval route. The supplied image itself has not been committed to the repository. The exact direct image URL remains to be established; the article link alone may require manual retrieval of the individual image. Do not treat an image checksum, if later recorded, as a substitute for preserving or recovering the image.

## Directly visible observations

The chart overlays a magnitude trace with three harmonic-distortion traces:

- **Mg** — fundamental response magnitude.
- **D2** — second-harmonic distortion.
- **D3** — third-harmonic distortion.
- **D4** — fourth-harmonic distortion.

The magnitude uses the left-hand dB axis; the harmonic curves use the right-hand logarithmic percentage axis. The curves are therefore not all on the same ordinate scale. The chart title and caption indicate a “medium-plus” measurement condition, but no numeric stimulus voltage, acoustic output level or test-level calibration is visible.

The ARTA cursor readout at the bottom of the screenshot is transcribed as:

- Frequency: 20.2 Hz
- Magnitude: 70.13 dB
- D2: 20.80288%
- D3: 110.80562%
- D4: 93.75046%

These are direct transcriptions of the displayed cursor values, not pixel-derived estimates. The unusually large percentages are retained as displayed; they are not corrected or interpreted here. A subsequent comparison with the visible axes identifies a specific unresolved discrepancy: the D3 cursor value (110.80562%) exceeds the displayed distortion-axis maximum (100%). D3 cannot therefore be independently located within the displayed scale at that cursor position. Preserve the transcription and flag the discrepancy; do not silently clamp, rescale or correct it. The D2 (20.80288%) and D4 (93.75046%) values are within the displayed percentage range.

## Acquisition and interpretation limits

The screenshot does not establish:

- microphone identity or calibration;
- acoustic measurement distance, orientation or environment;
- applied voltage at the driver terminals;
- numeric stimulus or output level represented by “à niveau moyen +”;
- whether the displayed distortion percentages include any specific gating, noise-floor or residual treatment;
- the repeatability or uncertainty of the measurement.

The 1/6-octave smoothing is visible as a display setting. The chart is a rendered display, not native ARTA data.

## Digitisation state

No D2, D3 or D4 pixel-derived dataset has been accepted yet. The traces approach and cross one another in places, and the distortion axis is logarithmic. Extraction must distinguish each trace from the magnitude trace, grid lines, legend samples and anti-aliased pixels. If a trace cannot be separated reliably over a region, retain a gap rather than interpolate through ambiguity.

The magnitude trace is also present, but it is a separate observation from the earlier ARTA spectrum-magnitude chart and the magnitude/phase chart. Its stated reference is dB re 20 µPa/V. Do not combine absolute levels between charts without establishing voltage normalization and measurement conditions.

## Interpretation boundary

This chart may eventually constrain the frequency- and harmonic-order-dependent distortion observed under its own test condition. It does not currently establish a safe lower crossover frequency, a maximum operating level, a transferable distortion limit, or the behaviour of the actual project FT17H units.

The numeric test level is unknown, and no physical FT17H unit has been measured by the project. Any later use in crossover exploration must preserve these conditions and qualifications.

## Continuity / next action

1. Establish a recoverable direct image URL or preserve the supplied original image in an appropriately accessible archive.
2. Digitise D2, D3 and D4 separately against the logarithmic percentage axis, with trace identity and ambiguous regions visually audited.
3. Recover the numeric stimulus/output level and any additional measurement conditions from the article or adjacent source material if available.
4. Keep the fundamental magnitude trace separate from the harmonic percentage traces.
5. Do not convert this chart into a level-independent driver model or crossover limit without additional evidence.


## Cursor/axis validation follow-up

The magnitude axis begins at 70 dB, so the cursor magnitude of 70.13 dB is consistent with the lower end of the displayed magnitude scale. This corrects an earlier concern based on mistakenly assuming a 100 dB magnitude-axis floor. The D3 value remains discrepant with the right-hand distortion-axis maximum, as described above. These are independent checks against separate axes.
