# 2026-12-18 — Cone-recessed motor fastener interface

## User-confirmed physical arrangement

The user confirmed the following fastener stack:

- The three motor-fixing screw heads are recessed into the front-case conical transition.
- The recesses are cylindrical counterbores with axes parallel to the motor axis, not countersinks normal to the sloped cone.
- The recess depth must allow the separate aluminium cover to fit unobstructed when the screws are tightened.
- The screws extend rearward into receiving threaded holes in the motor front plate.
- The motor front plate therefore does not own head counterbores; it owns the receiving threaded holes.
- The phase-plug radial-arm orientation and three-screw pattern remain unchanged. The three centres remain on the 0°, 120°, 240° pattern, each on a bisector between adjacent flange mounting holes.

## Source changes

The modular component builders now express that ownership:

- `mounting_flange.py` adds three axial cylindrical PartDesign pockets to the integral front conical transition. Their XY centres, candidate head diameter and head-depth inputs are read from the motor builder so the fixing pattern is not duplicated as an independent parameter source.
- `motor.py` removes the three head counterbores and replaces the former clearance bores with blind threaded-pilot representations opening from the motor front face. Thread helices are not modelled.
- `fasteners.py` places the head at the cone-facing outer surface and extends the shank rearward (+Z) from the head bearing face.
- `assembly/driver.py` derives the installed under-head screw length and component placement from the conical surface datum, motor-front placement and blind-hole engagement depth.
- The physical stack metadata and tests now describe blind threaded receivers rather than motor-face clearance bores.

## Provisional numerical construction values

These are editable construction seeds, not physical measurements or confirmed hardware identity:

- Motor fixing radius: 24.7 mm, image-derived preliminary; angular phase 0°, user-constrained to the unchanged phase-plug arms and flange-hole bisectors.
- Cone profile: inner radius 20.75 mm, outer radius 32.5 mm, axial height 7.5 mm (image-derived estimate).
- At screw radius 24.7 mm, the calculated cone-surface station is approximately Z = -4.9787 mm in the flange-local datum.
- Candidate head diameter: 4.7 mm; candidate recess diameter: 4.9 mm.
- Candidate head height / recess depth: 1.8 mm.
- Candidate motor-face threaded pilot diameter: 2.05 mm; engagement depth: 2.5 mm within the 3.0 mm provisional motor front plate.
- The default 8.0 mm screw length is no longer used as the installed length. The assembly derives the under-head length from the actual component placements and engagement depth; with the current 10.8 mm motor-front datum it is approximately 16.48 mm.

The 2.05 mm pilot and 2.5 mm engagement are only an M2.5-scale thread candidate. The exact thread, motor-plate material, minimum safe engagement, screw catalogue identity and cover clearance are not established. The aluminium-cover fit must be verified geometrically in the assembled BRep and ultimately against physical evidence.

## Validation boundary

The source-level tests were updated to check the revised screw direction, blind-pilot parameter relationships, conical surface calculation and derived under-head length. A pinned Debian Testing / FreeCAD 1.1.3 headless run was triggered for the evolving source head; its result and artifact must be checked against the final documentation/source head before claiming validation.

No local GUI/Neko inspection is claimed. PR #64 remains open and unmerged. Exploded presentation offsets remain separate from assembled component placements.
