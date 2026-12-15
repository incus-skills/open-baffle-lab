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


## Follow-up: actual cover-face report — CI run #593

The report-only face diagnostics were successfully exposed in the final `driver-assembly-validation-report.json` by commit `fa87e6432bf324a8e51a8be5c3c843b036bf909c`.

Exact-head CI:
- Run #593: https://github.com/incus-skills/open-baffle-lab/actions/runs/49430000719
- Head: `fa87e6432bf324a8e51a8be5c3c843b036bf909c`
- Result: success; all 11 workflow steps completed, including all 11 pure-Python test modules, motor geometry, aluminium-cover shell, horn/unified phase-plug, top-level assembly smoke and report artifact upload.
- Artifact #16829145655: https://github.com/incus-skills/open-baffle-lab/actions/runs/49430000719/artifacts/16829145655
- The artifact includes assembled and exploded FCStd documents and the JSON validation reports. The assembly smoke stage also retains its save/reopen validation.

### Actual cover BRep extents and faces

The report gives:
- BRep Z maximum: `-0.3864263652 mm`.
- BRep Z minimum: `-7.4864263652 mm`.
- Calculated cover reference plane: `-7.9000000000 mm`.
- Reference plane minus BRep minimum: `-0.4135736348 mm` (the reference plane lies 0.4136 mm beyond the BRep's minimum-Z extremum).
- Horn-mouth plane to cover BRep minimum-Z axial separation: `1.4135736348 mm`.
- Horn-mouth plane to calculated reference plane: `1.0000000000 mm`.
- Drawing-to-reported horn/rear-case distance discrepancy remains `0.9000000000 mm`.

Seven cover faces were reported:
1. Plane, area 1786.4615 mm², constant Z = -0.8 mm, radial bounds approximately 31.6103 mm.
2. Cone, area 1995.2253 mm², Z range -7.4864 to -0.8 mm, radial bounds approximately 31.6103 mm.
3. Cone, area 837.5020 mm², Z range -7.4864 to -1.3 mm, radial bounds approximately 21.7690 mm.
4. Cylinder, area 65.1880 mm², radius 20.75 mm, Z range -1.3 to -0.8 mm.
5. Cone, area 147.5699 mm², Z range -0.8 to -0.3864 mm, radial bounds approximately 32.2190 mm.
6. Cone, area 101.6604 mm², Z range -0.8 to -0.3864 mm, radial bounds approximately 32.5 mm.
7. Plane, area 179.1937 mm², constant Z = -0.8 mm, radial bounds approximately 32.5 mm.

The report explicitly marks the calculated reference plane as **not** a selected BRep face.

### Interpretation boundary

This confirms that the old `cover_rear_face` variable is a construction datum rather than an actual planar cover face. It also confirms that the horn-mouth-to-cover-BRep-minimum axial separation differs from the nominal 1 mm plane-to-plane projection.

However, the BRep's global minimum Z alone is not sufficient to infer a physical clearance: the extremum may be at a different radius from the horn-mouth annular land. Face bounds and centre of mass identify candidate surfaces, but the current report does not give the exact radial section intersection or nearest-point distance between the horn and cover. The face index is diagnostic ordering, not a stable semantic face identity.

Therefore:
- Do not reinterpret 1.4136 mm as a physical clearance.
- Do not change the 1 mm placement or the 49.5 mm drawing dimension.
- Do not select a cover face solely by face index.
- Keep the 0.9 mm endpoint-mismatch hypothesis provisional.
- The profile-orientation mismatch remains a separate open question.

### Local interactive status

No FreeCAD/Neko RPC tools are available in this session, so the user's local FreeCAD document has not been inspected or modified. The FCStd files in the CI artifact are headless outputs, not evidence of local interactive behaviour.

### Next bounded action

Add a geometric registration diagnostic that evaluates the cover and horn meridian boundaries in a shared radial/axial section, and reports nearest distances only between explicitly identified candidate surfaces. Include the drawing's central and outer contour picks as provisional registration targets with their raster uncertainty. This should establish whether the two close raster lines correspond to the cover's two conical surfaces, a horn land, or a different interface before any production geometry or component placement changes.


## Follow-up: shared radial/axial meridian registration diagnostic

Commit `020eb9be5e5bdb22d4fd655bafadf61e12b9065f` adds a report-only diagnostic to `headless_driver_assembly_smoke.py`.

Method:
- Reconstruct the exact cover builder's five meridian vertices from the parameters supplied to the assembly.
- Reconstruct the horn passage meridian from the existing tractrix inner/outer profile samples and explicit mouth-land boundary.
- Transform both polylines into a shared global (radius, Z) section using their actual component placements.
- Compute the minimum 2-D segment-to-segment distance, including segment intersections, and retain the closest points, segment indices and both full transformed polylines in the JSON report.
- Label the result explicitly as a meridian-boundary distance, not a 3-D physical-fit or contact conclusion.

No builder, geometry, placement, dimensional parameter, assertion or exploded-view behaviour was changed. The diagnostic is observational only. Its result is intended to identify which *modelled* profile segments approach or intersect; it cannot decide which surfaces the drawing depicts. Raster picks and their uncertainty remain separate evidence.

Exact-head CI run #596:
- https://github.com/incus-skills/open-baffle-lab/actions/runs/49501908512
- Commit: `020eb9be5e5bdb22d4fd655bafadf61e12b9065f`
- Status at documentation update: in progress; no result or artifact claimed yet.

Local interactive FreeCAD/Neko remains unavailable in this session. The user's local document has not been inspected or modified.

Next bounded action: inspect run #596 and its report artifact. If the meridian diagnostic passes, compare its closest segment pairs against the calibrated raster picks, preserving the distinction between geometric correspondence and physical measurement. Do not change the profile or axial placement until the drawing line ownership is established.


### CI execution status correction

Run #596 attempt 1 was cancelled during the pinned FreeCAD/dependency installation step; all test stages were skipped. This was an infrastructure/installation interruption, not a test failure and not a passing validation. The workflow job was explicitly re-run; attempt 2 is pending on the same exact head `020eb9be5e5bdb22d4fd655bafadf61e12b9065f`. No artifact from attempt 1 is used as validation evidence.

Run #596 attempt 2 was also cancelled at the same pinned FreeCAD/dependency installation step, with all validation stages skipped. A third retry has been requested; attempt 3 is queued. Repeated cancellation at dependency installation means this diagnostic remains unvalidated; do not interpret either attempt as a code/test failure or success.

Run #596 attempt 3 was also cancelled, this time during checkout before the pinned FreeCAD installation. Attempts 1–3 therefore produced no validation-stage execution and no diagnostic artifact. Do not treat run #596 as validation evidence. Repeated cancellation suggests a workflow/runner interruption; pause automatic retries and investigate Actions runner availability before another attempt.
