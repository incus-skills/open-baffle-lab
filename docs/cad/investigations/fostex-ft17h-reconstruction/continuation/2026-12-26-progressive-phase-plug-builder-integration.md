# 2026-12-26 — Progressive phase-plug builder integration

## Scope and decision

The user confirmed the proposed `alpha = 2` initial visual scaffold after reporting that the locally pulled assembly still showed a straight conical nose. This increment closes the gap between the analytical power-law candidate and the actual FreeCAD component builder.

Alpha 2 is a user-approved provisional construction choice only. It is not a measured stock-driver meridian, an image-calibrated profile, or an acoustically optimal/directivity choice. The 3 mm nose transition, 4 mm cylindrical barrel, 7 mm total length and 4.2 mm maximum radius remain scaffold values.

## Source changes

Updated `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/components/phase_plug.py`:

- Added editable `bullet_alpha = 2.0`, explicitly tagged `provisional_model_choice`, with user approval and non-metrology provenance.
- Added an editable numerical sampling count (32) and a pure-Python `progressive_bullet_stations()` helper implementing the existing power-law equation.
- The actual FreeCAD builder now interpolates the sampled nose meridian as a BSpline edge and revolves it with the existing cylindrical barrel and rear closure. It no longer draws the straight axis-to-shoulder cone segment.
- The full contact profile includes the cylindrical barrel, so the existing radial supports still engage the full-radius region at their established station. Support topology, +Y phase, carrier, assembly placement policy and exploded presentation are unchanged.
- Updated the component's visible sketch label and model-boundary metadata to identify the alpha candidate.

Updated `test_assembly_architecture.py` to exercise the generated progressive profile, its sample count, alpha/status, zero-radius tip, full-radius shoulder/barrel and unchanged support contact.

## Validation boundary

No local repository checkout, FreeCAD runtime or Neko MCP is available in this session. The FreeCAD builder has not been executed here, and no claim is made that the generated BRep or the user's local GUI appearance has been inspected. The new and updated tests are source-level changes until an exact-head CI run reports otherwise.

The previous analytical passage model remains separate: its tractrix registration and annular-area calculations do not establish an acoustically optimal alpha. No acoustic simulation, physical measurement or stock-profile calibration was performed.

## Next action

Run the pure-Python suite and pinned Debian Testing / FreeCAD 1.1.3+dfsg-3 workflow on the exact current branch head. Inspect the phase-plug BRep and complete assembly smoke results. If the interpolated edge is rejected by the FreeCAD sketch/revolution kernel, correct the curve construction while retaining the profile equation and tests; do not fall back silently to a straight cone. Then ask the user to reload the macro in a fresh FreeCAD session and inspect the visible bullet shape.