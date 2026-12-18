# 2026-12-18 — Parameterized integral horn-rim junction

## User direction

The user reaffirmed the intended construction method: construct the parameterized geometry now, use explicit provisional values where direct measurements are absent, and preserve the ability to revise those values and their relationships later. No further geometric confirmation was required.

The physical correction remains: the horn rim and its sloping external profile are one continuous part; the rejected overhang rendering is not source geometry. The removable aluminium cover remains a separate component. The three motor-fixing screws remain aligned to the phase-plug radial-arm pattern and enter from the motor-face side through the integral conical section.

## Source changes

Updated `freecad/python/ft17h/components/mounting_flange.py`:

- Added explicit `front_cone_rim_radius` (32.5 mm default, calculated relationship initially derived from Ø65 interface) and `front_cone_rim_station_z` (0 mm default, flange-front datum).
- The conical external meridian now terminates at that named rim radius/station. It does not insert a second radial lip or independent rim segment between the slope and the rim.
- The rearward annular continuation remains in the existing `MountingFlange` PartDesign Body, preserving the integrated one-body construction and full-OD flange.
- Motor screw-seat slope, head-seat axial coordinates and opening coordinates now use the named rim radius and axial station, so changing the rim parameters propagates to the three counterbores and shank-clearance relationship rather than leaving fastener seats tied to a stale Ø65-derived expression.
- Existing 7.5 mm cone rise remains an image-derived estimate; the 32.5 mm rim radius is a calculated relationship; the 0 mm station is a datum. None is promoted to a physical measurement.

Updated `freecad/tests/test_mounting_flange_profile.py`:

- Added checks that the external slope terminates directly at the named rim, with no intermediate ledge segment in the conical meridian.
- Added parameter-perturbation coverage for rim radius/station and screw-seat slope propagation.
- Existing flange-hole, cone-height, and motor-seat expectations remain in place.

The previous drawing-defined flange OD/PCD/hole geometry, shallow flange counterbores, distinct aluminium cover, and three motor-screw orientation/pattern contracts were not intentionally changed.

## Validation boundary

The source and pure-Python regression tests have been committed to the feature branch. The tests have **not yet been executed** in the pinned FreeCAD runtime at this handoff. Exact-head CI and the headless BRep/one-solid/assembly/exploded/save-reopen checks remain the next validation gate. No local FreeCAD GUI inspection, Neko MCP session, physical measurement, or manufactured-part conformance is claimed.

The Skillselion FreeCAD scripts skill and its geometry/scripting references were consulted earlier in this investigation; the implementation follows the repository's existing component-builder and evidence-metadata pattern.
