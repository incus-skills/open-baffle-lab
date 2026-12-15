# 2026-12-15 — Registered lateral profile and horn/cover datum reconciliation

## Working position

This is an evidence/reconstruction increment on PR #64, branch `investigation/ft17h-modular-assembly`. The Library raster `fostex_FT17H_3.png` was calibrated and the lateral elevation compared with the current aluminium-cover section and assembly placement logic.

No production geometry, component parameter, placement, or test assertion is changed by this increment. The earlier exploratory profile rewrites were reverted before validation: the final `aluminium_cover.py` and `headless_aluminium_cover_smoke.py` contents were verified byte-identical to their state at source head `eeed411eea9a53ec51a29c5440644499fb6477f7`. Revert commits: `7f2c2fb4d4f68493cd97730b214cedd95f8ccae9` (builder) and `f03fbefe88e0efe209306ea6376bf2482e30f4b0` (smoke test).

## Calibrations

Raster size: 1385 × 626 px. The lateral view was calibrated independently in X and Y; no assumption of isotropic image scaling was made.

Vertical calibration, using the labelled dimension spans:
- 49.5 mm: 308 px, 6.2222 px/mm.
- 38.5 mm: 240 px, 6.2338 px/mm.
- Least-squares scale through the origin: **6.2266 px/mm**.
- Cross-check: the 68 px interval between the two dimension extension levels represents 10.921 mm, against the labelled difference 11.0 mm (residual 0.079 mm).

Horizontal/radial calibration, using the half-diameter spans from the lateral-view centreline near x=1007 px:
- Ø65: 32.5 mm represented by 188 px, 5.7846 px/mm.
- Ø87: 43.5 mm represented by 258 px, 5.9310 px/mm.
- Least-squares scale through the origin: **5.8786 px/mm**.
- The two horizontal calibrations differ by about 2.5%; use this only for provisional radial registration, with approximately ±1.3% scale uncertainty.

## Lateral profile picks

Approximate pixel-centre picks from the right-hand half-profile:
- Upper central edge: (x=1129, y=185).
- Upper outer transition at the Ø65 shoulder: (x=1195, y=228).
- Lower central edge: (x=1138, y=190).
- Lower outer transition: approximately (x=1195, y=233).

Derived provisional observations:
- The two central edge levels are separated by 5 px vertically: **0.803 mm** at the vertical calibration. Allow at least ±0.15 mm for line thickness, raster sampling and edge selection.
- The two outer transition levels are also separated by about 5 px: approximately 0.80 mm.
- The lower central edge is about 9 px farther out radially than the upper central edge: approximately 1.53 mm at the horizontal calibration.
- The upper contour from the central edge to the Ø65 shoulder spans approximately 11.23 mm radially and 6.90 mm axially. The latter is close to, but not identical with, the 7.1 mm cover-section parameter; the difference is within the raster/profile-pick uncertainty.
- The lower contour does not establish a simple uniform normal-thickness offset from the upper contour: its central radial station is displaced as well as its axial level. Do not infer the cover wall gauge from the 0.80 mm vertical separation alone.

These picks support two distinct axial profile levels. The 0.803 mm step is close to the 0.9 mm assembly report discrepancy (difference 0.097 mm) and the nominal 1.0 mm horn projection, but does not by itself identify which line belongs to the horn land, cover edge, underside or another mating feature.

## Current CAD datum chain

At the inspected source head:
- Cover reference placement is Z = -0.8 mm.
- Cover section height parameter is 7.1 mm.
- `assembly/driver.py` calculates `cover_rear_face` as `cover_placement.multVec(Vector(0, 0, -cover_height))`, giving nominal Z = -7.9 mm.
- It places the horn passage mouth at Z = -8.9 mm, exactly 1.0 mm beyond that nominal reference plane.
- The rear-case datum is at Z = 41.5 mm. Thus rear datum to nominal cover reference is 49.4 mm, close to the drawing's 49.5 mm; rear datum to horn-mouth datum is 50.4 mm, exactly the reported 0.9 mm excess.

This makes a **dimension-endpoint mismatch** a strong explanation for the reported 0.9 mm: the 49.5 mm drawing dimension may terminate at the cover's inner profile datum, while the report measures from the horn-mouth land. This is a plausible mapping, not yet a confirmed one; the drawing's extension line and the identity of the relevant component edges still need direct registration.

## Important BRep/reference distinction

The current cover builder's actual five section stations, using its defaults (ID 41.5, OD 65, top-land 1.3, height 7.1, wall 0.5), are:
- (20.75, 0.000)
- (32.50, 0.000)
- (32.219, +0.414)
- (21.769, -6.686)
- (20.75, -0.500)

The body placement is -0.8 mm. The BRep's lowest section station is therefore approximately Z = -7.486 mm. The assembly's nominal `cover_rear_face` plane at Z = -7.9 mm is about 0.414 mm beyond that lowest BRep station; it is a calculated reference plane, not a face selected from the actual cover BRep. The report's 1.0 mm projection is therefore a 1.0 mm offset from a nominal plane, not a measured clearance from the cover's actual nearest surface. Relative to the BRep's axial extremum, the nominal horn-mouth plane is about 1.414 mm away.

This distinction must be preserved. Do not call the nominal plane a physical rear face or promote the calculated 1.0 mm to an actual surface clearance without matching the BRep surfaces to the drawing.

## Profile correspondence observation

The lateral raster's upper silhouette has a clear outward-sloping segment from the inner/central boundary to the Ø65 shoulder. The current cover builder instead has a flat section from its inner to outer radius and places the long sloping segment on the opposite side of that section. This is a material profile-correspondence question, independent of the 0.9 mm datum issue.

A trial rewrite of the profile orientation was deliberately not retained. The raster picks do not yet establish unambiguously which lower line is the cover underside, which station is the inner return land, or on which side of the upper contour the provisional normal offset belongs. A candidate profile that looks visually plausible is not enough; it must produce a simple valid meridian and be registered against both component ownership and the assembly datum chain. No parameter or geometry change is justified yet.

## Visual comparison

A local overlay was generated from the calibrated raster:
- Red: current CAD section profile.
- Blue: provisional raster-oriented profile trace, not an adopted CAD design.
- The overlay demonstrates the mismatch between the current flat upper face / underside slope and the drawing's outward-sloping upper silhouette. The blue trace is a registration aid, not a production geometry proposal.

## Validation and limits

Exact-head CI run #589 passed on `f03fbefe88e0efe209306ea6376bf2482e30f4b0`:
- https://github.com/incus-skills/open-baffle-lab/actions/runs/49424632063
- Pinned Devuan Freia / FreeCAD 1.1.3+dfsg-3.
- All 11 pure-Python test modules and the motor, aluminium-cover, horn/unified phase-plug and top-level assembly smoke stages passed.
- Artifact #16827075194: https://github.com/incus-skills/open-baffle-lab/actions/runs/49424632063/artifacts/16827075194
- The assembly report still records 49.5 mm drawing depth, 50.4 mm horn-mouth-to-rear-case distance, 0.9 mm difference and a nominal 1.0 mm horn projection.

The passing run validates the existing model's BRep and persistence; it does not validate the lateral profile's physical correspondence or resolve the datum mapping. No local interactive FreeCAD/Neko document was inspected or modified. Physical fit, actual cover/horn contact, acoustic behaviour and manufacturing thickness remain unvalidated.

## Bounded next action

Register the two central and outer profile lines against the actual cover and horn meridian faces in a common radial/axial coordinate system. The comparison must identify (a) the drawing's 49.5 mm endpoint, (b) the BRep surface used as the cover datum, (c) the horn-mouth land, and (d) the 1.0 mm offset's physical direction. Only after these are identified should the cover section orientation, normal-offset side, or assembly placement be changed. Keep the 0.9 mm discrepancy as a provisional datum diagnosis until that mapping is explicit.
