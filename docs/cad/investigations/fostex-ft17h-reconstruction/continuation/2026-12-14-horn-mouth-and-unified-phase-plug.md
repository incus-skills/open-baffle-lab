# 2026-12-14 — Horn mouth registration and unified phase plug

## User direction

Compare the technical drawing's side elevation horn section with the top elevation. The tractrix inner curve must terminate at the internal diameter of the horn mouth, not the outermost ring. The phase-plug ring, three radial arms and bullet must be one part. The cylindrical bullet barrel is provisionally 4 mm high, with a rounded taper from full barrel diameter to the forward tip following the isolated phase-plug photograph.

## Evidence inspected

Inspected Library images:
- `fostex_FT17H.png`: technical drawing with top elevation and side elevation.
- `fostex_ft17h-phase-plug.jpg`: isolated front photograph of the phase plug.

In the drawing top view, three closely spaced concentric boundaries surround the horn mouth. Raster registration against the Ø87 flange gives an innermost boundary of approximately Ø40 mm; the two outward boundaries are consistent with the separately modelled 0.8 mm wall offset and 0.8 mm flat annular land. The former Ø43 mm parameter tracked approximately the outermost ring and was therefore not the correct tractrix internal mouth diameter. The side elevation independently shows a narrow flat top edge around the horn mouth. The drawing is not a calibrated CAD source; Ø40.0 remains preliminary/raster-derived pending registration against a known image datum or physical measurement.

The isolated phase-plug photograph shows a central rounded bullet, cylindrical rear barrel, three radial arms and an annular ring. It establishes the connected topology and qualitative barrel-to-tip profile, not any millimetre dimensions.

## Source changes

- `components/front_case.py`: `horn_mouth_id` changed from 43.0 to 40.0 mm. Its status remains preliminary; provenance now identifies the innermost horn-mouth boundary in the top elevation and explicitly distinguishes the former outer-ring interpretation.
- `components/phase_plug.py`: added explicit preliminary `bullet_tip_length=2.0 mm` and user-requested `bullet_barrel_height=4.0 mm`; derived scaffold `bullet_length=6.0 mm`. The meridian has a rounded multi-station taper from 0.35 mm tip radius to 4.2 mm full radius at 2 mm, followed by a constant-radius 4 mm barrel. Support contact is moved to station 5 mm in the barrel.
- Corrected the meridian closure to return along the axis at the rear barrel plane. The previous closure directly from the last barrel station to the tip-axis origin introduced an unintended diagonal section and could leave a multi-solid revolution.
- Added a `Part::MultiFuse` output `PhasePlugUnified` linking the three builder-owned source objects. Source sketches/features remain as hidden editable construction operands; the assembled model exposes one fused part. The fused output receives a stable `ComponentID=phase_plug`.
- Top-level presentation maps the phase-plug component to the unified object. Legacy subcomponent selectors resolve to that same object but named exploded views now move only `phase_plug`, preventing duplicate translations.
- Updated architecture and FreeCAD smoke tests for the 40 mm inner mouth, 4 mm barrel/2 mm provisional tip transition, one valid fused phase-plug solid, and unified exploded presentation.

## Exact source commits

- Horn internal mouth diameter: `8221c113da713deb77c66692dbedcc1b765f465d`
- Initial phase-plug profile and fusion output: `044dc142c0399c681609a74f0fc3b7bf11fc0a98`
- Unified assembly presentation map: `73ae9e65396ea254250910ad7dfa2e6ff5410d64`
- Exploded presentation uses one phase-plug part: `21d200d09bd52431074afca5937632a305be7343`
- Architecture contract tests: `e4de19a4614428e26c54be8982d7b4a0663db4a1`
- FreeCAD BRep smoke assertion: `b5b77605327cc572031aec0850e70d47d1ce5779`
- Meridian closure and explicit barrel/tip checks: `8ee560f9301b8a3ff22f04ba325173c1523c2b99`
- Assembly test double update: `327dbfdc4a69a5369593cda9f654370dc15f9f4c`

## Validation boundary

No local FreeCAD/Neko RPC connection is available in this session. The new `Part::MultiFuse` result has not yet been executed in the pinned FreeCAD runtime. CI must confirm the Boolean is one valid solid and survives save/reopen. The pure-Python contract tests are not yet run in this session. The drawing-derived Ø40 mouth ID and 2 mm tip transition remain provisional; the 4 mm barrel height is the user's requested provisional dimension.

## Bounded next action

Run the exact-head Devuan Freia / FreeCAD 1.1.3 workflow. If the phase-plug Boolean fails to produce exactly one solid, inspect the individual common volumes and placements, and correct only the interface geometry without weakening the one-solid assertion. Then inspect the horn mouth and phase-plug profile in the user's local FreeCAD GUI.
