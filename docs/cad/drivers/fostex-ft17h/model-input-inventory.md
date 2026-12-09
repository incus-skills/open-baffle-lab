# FT17H CAD model-input inventory

_Status: preliminary transcription and scenario inputs; source audit required before detailed modelling_

## Coordinate convention

The proposed initial model convention is:
- flange front face at z = 0;
- positive z points rearwards;
- horn projection extends in negative z;
- the rear housing extends from the rear flange face towards positive z.

This is a modelling convention, not a physical datum established by Fostex.

## Previously transcribed drawing dimensions

The following values were recorded in the preceding reconstruction discussion from a supplied dimension drawing. The drawing image itself has not yet been linked or independently re-audited in this repository record. Treat these as **transcribed but awaiting source-artifact verification**, not as newly measured values.

| Feature | Value | Status | Required follow-up |
|---|---:|---|---|
| Mounting flange outside diameter | 87 mm | Drawing transcription; source image link pending | Reinspect dimension callout |
| Mounting pattern | 4 × 4.5 mm diameter | Drawing transcription; source image link pending | Confirm hole count and diameter |
| Mounting pitch-circle diameter | 76 mm | Drawing transcription; source image link pending | Reinspect PCD callout |
| Horn mouth reference diameter | 65 mm | Drawing transcription; source image link pending | Confirm which view/edge the dimension references |
| Rear housing diameter | 62.5 mm | Drawing transcription; source image link pending | Reinspect dimension callout |
| Rear housing depth | 38.5 mm | Drawing transcription; source image link pending | Confirm datum endpoints |
| Overall depth | 49.5 mm | Drawing transcription; source image link pending | Confirm front/rear endpoints |

These values must not be represented as physical-unit measurements. Their status should be upgraded only after the source drawing is recovered and the callouts are checked.

## Provisional construction assumptions

The following values appeared in an earlier proposed FreeCAD construction scenario. They are estimates/placeholders, not Fostex dimensions:

| Feature | Placeholder | Status |
|---|---:|---|
| Flange thickness | 3.5 mm | Estimated |
| Horn projection | 7.5 mm | Estimated |
| Horn throat reference diameter | 16 mm | Estimated |
| Horn shell radial wall | 2 mm | Estimated |
| Centre clearance | 16 mm | Estimated |
| Terminal block geometry | Unspecified simple blocks | Estimated placeholder |

Do not treat the horn as a validated exponential, tractrix or other acoustic profile. The initial conical shell is only a geometric placeholder.

## Proposed coordinate placement scenario

The earlier construction proposal used:
- flange from z = 0 to z = 3.5 mm;
- rear housing from z = 3.5 mm to z = 42.0 mm;
- horn mouth plane at z = -7.5 mm.

These positions are derived from the estimated flange thickness and horn projection combined with the proposed coordinate convention. They are not independent drawing dimensions. The flange plus rear housing depth gives 42.0 mm, while the horn projection gives a total envelope of 49.5 mm under this particular datum arrangement. This arithmetic closure is a consistency of the placeholder scenario, not evidence that the hidden component geometry matches the drawing.

## Re-entry conditions

Before treating the inventory as driving model input:
1. recover and link the original dimension drawing image and source identity;
2. verify all callouts, endpoints and view correspondence;
3. identify any additional dimensions that constrain the mounting flange and housing;
4. separate drawing-defined envelope geometry from estimated internal/horn geometry;
5. record any changed transcription as a new observation, not a silent edit.
