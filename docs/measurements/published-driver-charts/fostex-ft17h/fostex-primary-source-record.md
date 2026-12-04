# Fostex FT17H — manufacturer specifications and response-graph record

_Status: primary-source capture; chart identified, not yet digitised_  
_Source review: 2026-12-04_

## Purpose and source hierarchy

This record captures Fostex-published FT17H specifications and the manufacturer's frequency-response / impedance graph before incorporating independent third-party measurements. It is a source record, not a measurement of either project driver, a completed acoustic characterisation or an accepted crossover design.

The manufacturer sources are retained as separate editions/statements. Where the wording or rating basis differs, values are not silently combined.

## Manufacturer sources

1. [Fostex FT17H product page (English)](https://www.fostex.jp/en/products/ft17h/) — current product-page specification and response-graph link.
2. [Fostex FT17H owner’s manual (PDF)](https://www.fostex.jp/cms/wp-content/uploads/FT17H_OM.pdf) — manufacturer manual, including specifications, dimensions and crossover guidance.
3. [Fostex Speaker Components catalogue, April 2024 (PDF)](https://www.fostex.jp/wp/wp-content/uploads/202404_Speaker_Components.pdf) — catalogue entry for FT17H, including a response/impedance graph and a separately worded rated-input specification.
4. [Fostex FT17H response / impedance graph image](https://www.fostex.jp/cms/wp-content/uploads/2014/08/FT17H_F21.jpg) — image linked from the Fostex product page. The asset path identifies an August 2014 upload; that is an asset-path observation, not necessarily the graph's measurement date.

Fostex states on its product page that its manuals, specifications and product images may be used, while copyright remains with Fostex and redistribution is restricted. This repository therefore records source links and observations rather than copying the image binary.

## Specifications as published

### Current product page and owner’s manual

| Item | Fostex-published value | Source wording / qualification |
|---|---:|---|
| Nominal impedance | 8 Ω | Impedance |
| Reproduction frequency range | 5 kHz–35 kHz | Playback / reproduction frequency band |
| Output sensitivity | 96 dB/W (1 m) | Output sound pressure level |
| Input rating | 30 W | Music input |
| Recommended crossover | 5 kHz or higher | Recommended crossover frequency |
| Cut-off frequency | 2.6 kHz | Fostex specification; definition is not further explained on the page |
| Magnet weight | 113.5 g | Magnet weight |
| Total / net weight | 340 g | Product page says gross weight; manual says total/net weight |

The page and manual agree on the principal acoustic and electrical figures above. The distinction between gross, total and net weight is retained rather than treated as a precision mass specification.

### April 2024 Fostex catalogue

| Item | Catalogue value | Source wording / qualification |
|---|---:|---|
| Nominal impedance | 8 Ω | Nominal impedance |
| Sensitivity | 96.0 dB | SPL (1 m / 1 W) |
| Recommended crossover | More than 5.0 kHz | Explicitly states −6 dB/octave |
| Input rating | 10 W | Rated input |
| Reproduction frequency response | 5 kHz–35 kHz | Reproduction frequency response |
| Weight | 340 g | Weight |

The catalogue's **10 W rated input** and the product page/manual's **30 W music input** are different source statements and rating descriptions. They are not treated as interchangeable or reconciled here. The distinction should remain visible in any power-handling discussion; neither figure alone establishes safe continuous operation for the project system.

## Manufacturer response / impedance graph

The Fostex product page links the graph image recorded above. The image presents:

- a logarithmic frequency axis spanning approximately 50 Hz to 50 kHz;
- a sound-pressure-level axis spanning approximately 60 dB to 120 dB;
- response traces identified for 0°, 30° and 60°;
- an impedance trace with a separate right-hand scale marked 4, 8, 16, 32 and 64 Ω.

The April 2024 catalogue also identifies an FT17H frequency-response graph, with the frequency-response and impedance curves distinguished in its legend. Its stated axes cover 100 Hz–50 kHz, 30–120 dB and 4–1024 Ω. Preserve that catalogue graph as a separate source edition if it is later digitised; do not assume it is pixel-identical to the product-page image.

### Capture status

- Manufacturer source image identified and directly linked.
- Axes, approximate ranges and angular labels transcribed from the visible graph.
- No pixel digitisation or numerical curve extraction has been performed in this work unit.
- No graph measurement distance, baffle, microphone, environment, drive level, smoothing, gating, calibration or production-unit identity is established by the visible image.
- The graph is not raw measurement data and must not be represented as a project measurement.

When digitising, preserve separate traces for each angle and the impedance curve. Record the image edition, axis calibration, sampling method and estimated pixel-extraction uncertainty. Do not fit, smooth or interpolate over the original extracted points.

## Interpretation boundaries for modelling

- The 5 kHz–35 kHz reproduction band is a manufacturer-stated range, not a claim of flat response throughout that band.
- The recommended crossover statement is manufacturer guidance, not a selected crossover for the Open Baffle Lab system. The catalogue's explicit −6 dB/octave wording is retained with that edition.
- The 2.6 kHz cut-off figure is not, by itself, evidence that the driver should be operated at that frequency in this system.
- The nominal 8 Ω rating is not a DC resistance measurement and does not replace the frequency-dependent impedance trace.
- The 96 dB/W (1 m) sensitivity is a sourced nominal figure. The source's exact measurement conditions and reference environment are not established by the product page graph.
- The 0° / 30° / 60° traces provide manufacturer-published angular response evidence, but they do not establish a full three-dimensional directivity field or the project's installed response.
- A magnitude response curve is not a complex acoustic transfer function. It does not supply acoustic phase, time reference, acoustic centre or propagation delay.
- Manufacturer power figures with different rating descriptions must remain separate until their definitions and test bases can be compared.

These sources support a manufacturer-based preliminary FT17H representation and a response-envelope exploration after the graph is digitised. They do not yet support phase-coherent three-driver summation, distortion-limited operating claims, a physical crossover prediction or claims about the project's actual FT17H units.

## Relationship to independent measurements

The existing third-party LIMP impedance screenshot and its 120-point digitisation remain in the [published FT17H measurement record](README.md). They are independent evidence and must not overwrite the manufacturer source record. The LIMP phase extraction remains approximate and unaudited.

The five further third-party chart groups already listed in the [parameter record](parameter-record.md)—frequency response, magnitude/phase, harmonic distortion, group delay, and burst decay/sonogram—remain pending capture and inspection. Their eventual value is comparative: they may add conditions, detail or differences not established by Fostex's published graph.

## Continuity

1. Keep this manufacturer source record distinct from the third-party measurement record.
2. When image-conversion work resumes, digitise the Fostex graph first as a separate source dataset, retaining 0°, 30°, 60° and impedance traces independently.
3. Inspect the 2024 catalogue graph as a separate edition before deciding whether it is a duplicate or a distinct observation.
4. Then process the five additional third-party chart groups, one image at a time, recording their visible conditions.
5. Use manufacturer and independent datasets as separate candidate inputs in exploratory comparisons; do not select one as the truth for the physical pair without project measurements.

No physical measurement, fitted model, crossover, equalisation, attenuation, delay, amplifier or driver-selection decision is established by this record.
