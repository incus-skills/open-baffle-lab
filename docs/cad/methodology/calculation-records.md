# CAD calculation records and result reuse

_Status: provisional record convention_

## Purpose

Preserve mathematical and geometric operations so later agents can reuse their results without repeating work unnecessarily, while retaining the ability to inspect or independently verify the derivation.

## Required record content

| Field | Required content |
|---|---|
| Operation identity | Stable name or ID and concise purpose |
| Inputs | Values, units, source references and evidence status |
| Method | Equation, geometric construction, algorithm or software operation |
| Conventions | Coordinate frame, origin, axis directions, angle and sign conventions |
| Assumptions | Simplifications, approximations and selected scenarios |
| Tooling | Software, version, script/commit and configuration where relevant |
| Outputs | Values, units, precision and status |
| Dependencies | Inputs and downstream model features/results |
| Verification | Independent check, dimensional check, residual or other test and outcome |
| Limitations | Unresolved ambiguity, uncertainty and domain of validity |

## Reuse states

Use explicit language to distinguish reused (applied without repeating the derivation), reproduced (run again with the same inputs), independently checked (checked by a separate method), recalculated (rerun with changed inputs, assumptions, tooling or conventions), and not verified (no adequate independent or reproducibility check performed).

Reusing a result does not independently verify it. A recalculation with changed inputs creates a new result version; preserve the earlier one and explain the change.

## Dependency and staleness

Record which outputs depend on each input. When an input changes, do not mutate the old result. Mark the affected result as superseded or stale relative to the new input set, then recompute only the affected dependency paths. An output derived from measured inputs remains a derived output; it does not become a direct measurement.

## Existing FT17H calculation/evidence inventory

The CAD investigation begins with an audit, not an assumption that all prior calculations have been recovered.

| Existing operation or numerical record | Current location | What it represents | CAD reuse status |
|---|---|---|---|
| Published LIMP impedance chart digitisation | FT17H published measurement README and its CSV | 120 chart-derived samples; magnitude pixel extraction and approximate phase extraction, with stated mapping and limitations | Not a CAD geometry calculation; preserve as separate driver evidence |
| LIMP cursor transcription | Same README | 4212.48 Hz, 8.24 ohm, 5.3 degrees directly transcribed from the screenshot | Direct source-display observation, not a calculation |
| ARTA response chart digitisation | FT17H parameter record and linked records | 120 interpolated samples for one chart and 66 visible magnitude samples for another, with distinct reference conventions | Not a CAD geometry calculation; retain source-specific provenance |
| Group-delay cursor transcription | FT17H parameter record and group-delay record | 20.1 Hz / 4.626 ms cursor reading | Direct transcription, not a derived delay calculation |
| Burst-decay annotation | FT17H burst-decay record | 2.78 ms visible gating annotation | Source-display observation, not a calculated decay result |
| Distortion cursor/axis check | FT17H parameter record | D3 = 110.80562% remains unresolved against a displayed 100% axis maximum | Existing consistency check; not a CAD geometry calculation |
| FT17H dimension-drawing transcription | FT17H model-input inventory | Previously discussed drawing dimensions; original drawing image has not yet been linked into this CAD record | Recheck source artefact before treating as model-driving evidence |
| PCD radius and hole coordinates | FT17H geometric mounting-pattern record | Derived from the transcribed 76 mm PCD and stated four-hole angular arrangement | Recorded as a geometric derivation; independently verify when implementing in FreeCAD |

This inventory does not claim to enumerate every calculation in the wider repository. Existing acoustic, electromechanical and simulation calculations remain in their domain records and should be referenced there rather than copied into CAD documentation.

## New calculation record

Create a separate result record for each operation when its derivation is substantive, reused by multiple model features, or likely to need independent verification. Small one-off construction expressions may be documented directly in the model-input ledger if their inputs and conventions remain clear.
