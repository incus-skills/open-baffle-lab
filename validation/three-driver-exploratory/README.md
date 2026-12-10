# Three-driver exploratory frequency sweep

_Status: preliminary executable sweep; not a predictive three-way acoustic model_

## Purpose

This investigation places the currently available Alpha-15A, Beta-12LTA and FT17H evidence on one frequency axis while keeping unlike evidence types separate. It is intended to expose where the current parameter sets produce different electromechanical projections and where published operating-range statements overlap.

The run is not a three-way loudspeaker simulation. It does not sum acoustic outputs, model a crossover, or predict the response of the physical loudspeaker.

## Execution

Run from the repository root:

```sh
python validation/three-driver-exploratory/run.py
```

The pinned acoustic container is used by the accompanying GitHub Actions workflow. The workflow retains the generated CSV and JSON summary as a 90-day artifact.

- Frequency grid: 301 logarithmically spaced points from 20 Hz to 50 kHz.
- Electrical excitation: ideal 1 V source as a transfer-function normalisation, not an amplifier operating level.
- Medium for the Beta forum-derived quantities: rho=1.22 kg/m³, c=343 m/s.
- Output: complex electrical input impedance, diaphragm velocity, displacement and volume velocity for each executable LEM projection; FT17H impedance chart interpolation; source-range and provisional-window flags.

## Driver representations

### Eminence Alpha-15A

Uses the manufacturer catalogue projection: Re=5.88 Ω, Le=0.84 mH, Mms=59 g, Cms=0.25 mm/N, Qms=7.23, Bl=7.70 T·m and Sd=856.3 cm². Rms is derived from sqrt(Mms/Cms)/Qms.

This is a free-air small-signal LEM. The catalogue says Mms includes air load. No OB-1 radiation impedance is fed back into the driver model; the existing LEM-to-BEM path is one-way. No physical Alpha-15A unit parameters are used.

### Eminence Beta-12LTA — manufacturer datasheet

Uses the manufacturer values Re=7.37 Ω, Mms=36 g, Cms=0.34 mm/N, Qms=6.44, Bl=11.70 T·m and Sd=532.4 cm². Rms is derived from sqrt(Mms/Cms)/Qms.

### Eminence Beta-12LTA — diyAudio two-unit average

Uses the values reported in diyAudio post #52: Fs=53.38 Hz, Re=7.30 Ω, Qms=5.17, Vas=92.19 L, Sd=530.93 cm² and Bl=11.96 T·m. Cms is conditionally derived as Vas/(rho c² Sd²), Mms as 1/((2πFs)²Cms), and Rms as sqrt(Mms/Cms)/Qms.

The forum source's Le is unknown. To compare the two Beta parameter sets without silently borrowing the datasheet Le, **both Beta LEMs use the same Re-only electrical approximation** (Le=0). This isolates the T/S-set differences within the reduced model; it is not a complete frequency-dependent terminal-impedance model. The two parameter sets remain separate and neither is treated as the project's physical driver.

### Source references

- Alpha-15A manufacturer parameter set and published range: [Eminence datasheet copy](https://audiosila.com/published/publicdata/AUDIOSILAUDIOSILA/attachments/SC/images/eminence/pdf/American%20Series/alpha-15a-specifications.pdf); parameter transcription and source distinctions are in [docs/eminence_alpha-15a_TS.md](../../docs/eminence_alpha-15a_TS.md).
- Beta-12LTA manufacturer values: [Eminence-branded datasheet mirror](https://eminence.com.mx/files/Beta_12LTA.pdf) and [Parts Express copy](https://www.parts-express.com/pedocs/specs/290-409--eminence-beta-12lta-spec-sheet.pdf); repository transcription is in [docs/eminence_beta-12lta_TS.md](../../docs/eminence_beta-12lta_TS.md), with the separate-source and derivation record in [the preliminary Beta-12LTA source record](../../docs/design/beta-12lta-preliminary-source-record.md).
- Beta-12LTA two-unit average: [diyAudio thread, page 3, post #52](https://www.diyaudio.com/community/threads/eminence-beta-12lt-system.111255/page-3). The post identifies an average of two units; the measurement chain and conditions are not established in the cited post.
- FT17H manufacturer values: [Fostex product page](https://www.fostex.jp/en/products/ft17h/), [owner's manual](https://www.fostex.jp/cms/wp-content/uploads/FT17H_OM.pdf) and [April 2024 Speaker Components catalogue](https://www.fostex.jp/wp/wp-content/uploads/202404_Speaker_Components.pdf). The repository's [manufacturer source record](../../docs/measurements/published-driver-charts/fostex-ft17h/fostex-primary-source-record.md) preserves differing power-rating statements and graph limitations.
- FT17H impedance interpolation input: [existing third-party LIMP chart digitisation](../../docs/measurements/published-driver-charts/fostex-ft17h/ft17h-impedance-digitised.csv); its phase remains approximate and unaudited.

### Fostex FT17H

No complete FT17H T/S or LEM model is available. The sweep carries the existing 120-point third-party LIMP impedance magnitude and approximate phase trace, interpolated linearly in log-frequency. Interpolation does not improve the approximate/unaudited phase evidence. No FT17H acoustic response curve is yet digitised.

Fostex's manufacturer-published nominal data are recorded separately: 8 Ω nominal impedance, 96 dB/W (1 m) sensitivity and 5–35 kHz reproduction range. Sensitivity is not applied as a flat frequency response. The product-page response/impedance graph has 0°, 30° and 60° traces but has not yet been digitised.

## Source-reported ranges and provisional investigation windows

The script records two distinct sets of frequency intervals:

| Driver | Source-reported frequency range | Initial provisional investigation window |
|---|---:|---:|
| Alpha-15A | 46 Hz–3.5 kHz | 40–200 Hz |
| Beta-12LTA | 48 Hz–8 kHz | 200 Hz–5 kHz |
| FT17H | 5–35 kHz | 5–35 kHz |

The Alpha and Beta source ranges are transcribed from the cited datasheet/database records; FT17H is from Fostex. These are published reproduction/usable-range statements, not flat-response bounds or project-validated limits. The initial investigation windows are inherited hypotheses, not selected operating bands, crossover frequencies or recommendations.

The interval arithmetic shows:
- Alpha-15A / Beta-12LTA source-reported range intersection: 48 Hz–3.5 kHz.
- Beta-12LTA / FT17H source-reported range intersection: 5–8 kHz.
- Alpha-15A / FT17H: no intersection in the stated source ranges.

These intersections are only a prompt for further investigation. They do not establish usable acoustic overlap, phase coherence, directivity compatibility, distortion or excursion headroom. The provisional windows meet at their nominal boundaries (200 Hz and 5 kHz); that does not mean the physical acoustic responses meet there.

## Reading the outputs

`frequency-sweep.csv` contains complex components and magnitudes for each LEM projection. The displacement column is normalised per volt. It must not be read as a predicted excursion at a real amplifier output without a verified source voltage and a model whose load assumptions are appropriate.

FT17H impedance values are blank outside the original third-party digitisation's 20 Hz–19.33 kHz domain; no extrapolation is performed. The manufacturer 5–35 kHz response range is carried as a separate flag. No numerical acoustic response is invented for the undigitised manufacturer graph.

`run-summary.json` records the inputs, derivations, source identities and model exclusions.

## Interpretation limits

- No baffle geometry, driver coordinates, OB-1 acoustic transfer function or room/floor model is included.
- No acoustic phase, acoustic centre or propagation delay is available for all three drivers.
- No coherent acoustic sum, crossover filters, equalisation, attenuation or delay optimisation is calculated.
- No physical project-driver measurements are included.
- No power, thermal, distortion or nonlinear excursion prediction is made.
- The 1 V normalisation is not a recommended drive level.
- The published response ranges and nominal sensitivities are not converted into flat acoustic transfer functions.
- The Beta forum-average set is a secondary source with incomplete measurement provenance; its derived values depend on the declared medium.
- The Alpha catalogue Mms air-load convention remains unresolved for target-baffle coupling.

The next useful inputs are the digitised Fostex manufacturer response curves and the additional third-party FT17H chart groups, followed by project-unit electrical and acoustic measurements. Complex acoustic summation should remain deferred until common phase/time references, driver geometry and baffle/environment transfer are available.
