# Alpha-15A catalogue free-air LEM diagnostic

This bounded diagnostic checks the first electromechanical source projection before connecting it to an acoustic radiation model.

## Scope

- Uses the Eminence catalogue small-signal T/S parameter projection.
- Uses a 1 V ideal voltage source only to define a transfer-function normalisation.
- Uses the package's free-air driver LEM, with no enclosure, BEM solve or crossover.
- Retains complex input impedance, displacement, velocity, acceleration and volume velocity over 10 Hz–1 kHz.
- Compares the package outputs with independently evaluated lumped equations.
- Records the exact installed package version and hashes of the installed source files, plus the relevant LEM/BEM coupling code.

The test does not represent a measured physical Alpha-15A unit, nor does it establish the acoustic response of a cone on a baffle.

## Inputs

| Parameter | Value | Unit |
|---|---:|---|
| Re | 5.88 | ohm |
| Le | 0.84 | mH |
| Cms | 0.25 | mm/N |
| Mms | 59 | g |
| Bl | 7.70 | T m |
| Sd | 856.3 | cm² |
| Qms | 7.23 | — |

Rms is not directly included in the cited manufacturer T/S table. For this diagnostic it is derived as sqrt(Mms/Cms)/Qms, matching the Qms relation used by ElectroAcPy. The resulting value is approximately 2.1248 N s/m. It is a derived parameter from rounded catalogue values, not a measured value. The 2.1 N s/m value in the Loudspeaker Database transcription is retained separately.

The package recomputes Fs, Qes, Qms, Qts and Vas from its primitive parameters. Small differences from the rounded catalogue summary are reported, not silently corrected.

## Outputs

- frequency-response.csv: complex input impedance and displacement/velocity/acceleration/volume-velocity magnitudes and components.
- results.json: inputs, package-derived parameters, independent-equation comparison and interpretation limits.
- package-source-audit.json: package version, source-file hashes and relevant implementation excerpts/flags for the installed LEM and LEM-to-BEM path.

## Interpretation

A passing run means the pinned package executes the stated small-signal free-air LEM and agrees with the independently evaluated equations. It does not validate the input data against the actual physical driver, the cone/surround acoustic source, baffle radiation, BEM accuracy or high-level operation. The LEM/BEM relationship is documented from the exact installed source snapshot so that one-way scaling and any absence of acoustic feedback are visible rather than assumed.

The routine test is deliberately small. It is not a frequency/mesh matrix and does not alter the acoustic-validation workflow tiers.
