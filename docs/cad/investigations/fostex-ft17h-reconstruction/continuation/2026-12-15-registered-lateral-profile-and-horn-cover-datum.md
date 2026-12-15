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


## Superseding validation result — 2026-12-15

The exact-head CI run [#495028](https://github.com/incus-skills/open-baffle-lab/actions/runs/49502811818) completed successfully against commit `ce4831cfd86ada4a07cf9a94354e35ea9748c967`. The sole FreeCAD 1.1.3 job passed every stage: pinned dependency installation, pure-Python motor/voice-coil interface tests, motor geometry smoke test, aluminium-cover shell smoke test, horn/unified phase-plug smoke test, and top-level driver assembly smoke test. The validation report and native FreeCAD documents were uploaded in artifact `freecad-1.1.3-motor-validation` (artifact ID `16859953354`).

### Exact report findings

- Assembly validation: `passed`.
- Save/reopen persistence: `passed`; 26 persisted objects and 26 assembly members.
- Exploded presentation: detail-view switch passed; 19 objects moved for presentation; restore/save/reopen passed. This supports separation of exploded presentation offsets from the restored assembled state in the tested macro path.
- PCB/case BRep clearance, voice-coil-former/pole BRep clearance, winding/gap containment and phase-plug axial ordering: passed.
- Phase-plug/dome axial clearance: 0.5000000000000009 mm.
- Horn mouth planar annular land width: 0.8000000000000007 mm; reported land area: 106.56282280976583 mm².
- The cover reference plane is not an actual selected BRep face. Its Z datum is -7.9 mm; the cover BRep Z minimum is -7.4864263652234975 mm, a 0.413573634776502 mm difference. The horn-mouth to cover BRep Z-min axial separation is 1.413573634776501 mm. Do not relabel this axial projection as a radial or physical clearance.
- The shared meridian diagnostic reports a minimum 2-D boundary distance of 1.3373030668620143 mm. Closest cover point: (r=21.769007386898256, Z=-7.4864263652234895) mm on cover segment 2. Closest horn point: (r=21.164494332868777, Z=-8.679298303088784) mm on horn segment 80. This is a minimum between the sampled modelled section polylines, not proof of a mating interface or physical clearance. It is not the previously hypothesised 0.9 mm raster discrepancy.
- The drawing-defined rear distance remains 49.5 mm while the modelled surface distance is 50.4 mm (0.9 mm difference). This is a separate rear-case datum discrepancy; it must not be conflated with the 1.3373 mm front meridian distance.
- Calculated horn protrusion from cover and user-confirmed protrusion both report 1.0 mm.

### Interpretation and limits

The test failure was resolved by fixing the diagnostic implementation, not by altering geometry. The successful report gives a reproducible geometric comparison, but the nearest points lie on specific sampled boundaries whose correspondence to the drawing's visible lateral lines is not yet established. The user's approximate 0.9 mm raster observation remains provisional; the 0.9 mm rear-case distance conflict is independently reported. No dimension should be promoted to a physical measurement from this CI result.

The artifact's `FT17H_modular_driver_assembly.FCStd` and `FT17H_modular_driver_assembly_exploded.FCStd` are headless CI outputs. No local interactive FreeCAD/Neko session was available; the user's local document has not been inspected or changed.

### Exact integration state

- PR #64 head at validation: `ce4831cfd86ada4a07cf9a94354e35ea9748c967`.
- PR base: `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`.
- PR #64 remains draft/open and unmerged. PR #62 remains part of the stacked integration sequence.
- Validation run: [#495028](https://github.com/incus-skills/open-baffle-lab/actions/runs/49502811818), success; artifact ID `16859953354`.
- Diagnostic source commit: `020eb9be5e5bdb22d4fd655bafadf61e12b9065f`.
- Diagnostic correction commit: `ce4831cfd86ada4a07cf9a94354e35ea9748c967`.

### Remaining uncertainties

Physical seating and clearance of the front acoustic clamp stack; exact drawing ownership of the cover/horn profile lines; the 0.9 mm rear-case drawing/model distance conflict; unresolved magnet, back plate and lower pole-piece termination; exact motor fixing hardware; counterbore fastener identity/head clearance; terminal stamped profile, gauge, pads, solder joints and lead routing. No physical-fit, acoustic, thermal, magnetic or electrical validation is claimed.

### Next bounded action

Use the CI artifact's native assembled and exploded FCStd files to inspect the exact meridian closest-point neighbourhood and the exploded/restore presentation, then compare the candidate contours with the calibrated lateral drawing. Keep all current dimensions unchanged until the drawing feature ownership is established.


## Drawing registration follow-up — provisional conical orientation observation

The original Library image `fostex_FT17H.png` (technical drawing, lateral view) was inspected alongside the successful CI meridian report.

Image-derived estimate, not a drawing-defined dimension:
- The side-view flange span is approximately 516 px for the labelled Ø87 mm, giving about 5.93 px/mm.
- The upper central plateau spans approximately 247 px, corresponding to about 41.7 mm diameter (radius about 20.8 mm).
- The lower outer end of the sloping silhouette spans approximately 379 px, corresponding to about 63.9 mm diameter (radius about 32.0 mm).
- The vertical separation between those approximate contour levels is about 44 px, or 7.4 mm.

This raster reading suggests the visible conical silhouette expands radially outward as it descends from the smaller upper plateau toward the larger lower perimeter. The current cover meridian's long conical segment runs from approximately (r=32.219, Z=-0.386) to (r=21.769, Z=-7.486): it contracts radially as it descends. The magnitudes are broadly comparable (about 10.45 mm radial change and 7.10 mm axial change), but the radial direction is opposite to the provisional raster reading.

This is a potentially important profile-orientation mismatch, not yet proof that the builder is wrong: the drawing has overlapping boundaries and does not label the ownership of each line. The observed upper plateau and lower perimeter may belong to different components or mating surfaces. Do not flip the cover, reverse the profile, or modify the horn on this evidence alone.

The CI meridian minimum (1.337303 mm) is between cover segment 2 and horn segment 80, with closest points recorded above. It should not be interpreted as the spacing between the two visible drawing lines until feature ownership is established. The drawing's approximate 0.9 mm observation, this 1.3373 mm modelled boundary distance, the 1.4136 mm axial projection, and the independent 0.9 mm rear-case distance conflict are four distinct quantities.

### Revised next bounded action

Identify the ownership of the two sloping lateral-drawing contours by registering the flange, horn and aluminium-cover outlines independently to the labelled Ø87/Ø65 references and the shared centreline. Compare the projected component silhouettes in the drawing plane without changing component builders, assembled placements, or exploded presentation. Only then decide whether the cover conical segment is reversed, belongs to another component, or is being compared against the wrong contour.


## Registered lateral contour ownership — 2026-12-15

The original technical drawing `fostex_FT17H.png` was re-inspected directly, and the saved comparison overlay `ft17h_lateral_cover_profile_comparison.png` was examined. The side elevation is sufficient to make a stronger provisional assignment than the previous note, although not to promote raster values to drawing-defined dimensions.

### Drawing registration

- The labelled Ø87 flange spans approximately 516 px: scale = 5.931 px/mm.
- The labelled Ø65 raised-feature base spans approximately 379 px: raster diameter = 63.9 mm, consistent with Ø65 at this image resolution.
- The upper plateau spans approximately 247 px: raster diameter = 41.6 mm, consistent with the independently modelled preliminary cover ID Ø41.5.
- The plateau-to-base axial pixel separation is approximately 46 px: 7.75 mm. This is an image-derived estimate and includes line thickness/edge-selection uncertainty.
- The Ø65 dimension extension lines terminate at the two lower ends of the raised conical feature, not at the Ø87 flange perimeter. The raised feature is therefore bounded by a roughly Ø41.5 upper plateau and a roughly Ø65 lower perimeter in this side elevation.

### Component ownership assessment

The most coherent provisional assignment is that the lateral raised plateau and its outward/downward conical flank are the aluminium cover's external profile, seated on the larger mounting flange. This assignment is supported by the Ø65 lower boundary, the Ø41.5 plateau correspondence to the cover's current ID parameter, and the separate Ø87 flange boundary. It does not require assigning the conical flank to the horn's internal tractrix wall.

The horn's Ø40 preliminary mouth ID is close to, but distinct from, the cover's Ø41.5 inner opening; these are separate concentric interface boundaries. The 0.8 mm horn-mouth wall and 0.8 mm flat annular land remain horn-owned features. The cover's own 1.3 mm top-land value remains provisional and must not be silently conflated with the horn land.

### Exact comparison with the current cover builder

Current cover parameters: ID 41.5 mm, OD 65.0 mm, height 7.1 mm, top-land radial width 1.3 mm, provisional wall 0.5 mm, assembly seat offset -0.8 mm.

The builder currently creates this local meridian, in order:
- (20.750, 0.000)
- (32.500, 0.000)
- (32.219, +0.414)
- (21.769, -6.686)
- (20.750, -0.500)

The long outer sloping segment is therefore from approximately (r=32.219, z=+0.414) to (r=21.769, z=-6.686). Its radial direction is opposite the drawing's raised-feature flank: in the drawing, the smaller-radius plateau is axially forward/up, and the larger-radius Ø65 perimeter is axially rear/down. The current builder also includes a broad coplanar radial top segment from r=20.75 to r=32.5 at z=0, which is not the narrow plateau shown in the side elevation. The existing geometry is not simply an accurately oriented cover with an uncertain 0.9 mm offset; its section topology/contour assignment is inconsistent with the registered lateral silhouette.

A first-order raster candidate is an upper plateau around Ø41.5, an outward/downward flank terminating around Ø65, and a lower annular seating region on the Ø87 flange. The measured 7.75 mm plateau-to-base drop is near the existing 7.1 mm cover-height parameter but does not validate it. Preserve the 7.1 mm value as provisional until the exact drawing datum and face ownership are checked against the orthogonal view and assembly stack.

### Decision boundary

This resolves the earlier ambiguity sufficiently to identify the likely owner of the visible cone: the aluminium cover, not the horn's tractrix passage. It does **not** yet authorise replacing the cover builder profile. The candidate must first be expressed as an explicit closed thin-shell meridian with separate upper plateau, outer conical flank, flange seating land and inner return; wall offset and bond face must be checked for self-intersection, thickness consistency and actual mating with the horn/flange. The current assembled placements and exploded presentation must remain independent.

The 1.337303 mm report value remains only the minimum distance between the old sampled cover/horn meridians; it is not the drawing's apparent cover/flange interface gap. The 0.9 mm user observation remains provisional and is not needed to explain the contour-direction/topology mismatch.

### Next bounded action

Construct a report-only candidate closed cover meridian from the registered upper plateau and Ø65 base, offset it by the existing provisional 0.5 mm wall, and calculate its assembled relationship to the horn-mouth land and flange seating face. Do not replace the component builder until the candidate is closed, non-self-intersecting, and its interfaces are geometrically unambiguous.


## Report-only closed cover-section candidate — 2026-12-15

Using the registered raster interpretation, a closed thin-shell meridian can be constructed without changing the current component builder. This is a geometric candidate, not a replacement model.

### Candidate inputs

- Inner plateau radius: 20.75 mm (current Ø41.5 cover ID parameter).
- Plateau radial width: 1.30 mm (current provisional cover top-land parameter).
- Outer base radius: 32.50 mm (current Ø65 cover OD parameter).
- Plateau-to-base axial drop: 7.10 mm (current cover height parameter, still provisional).
- Normal wall thickness: 0.50 mm (current provisional sheet placeholder).

The outer contour is:
- (20.750, 0.000) upper plateau inner edge.
- (22.050, 0.000) upper plateau outer edge.
- (32.500, -7.100) lower outer perimeter / seating plane.

The inner conical return is a 0.50 mm normal offset toward smaller radius and lower Z. Its intersection with the lower seating plane z=-7.100 is r=31.6103 mm. The inner plateau return is (21.7690, -0.4136) to (20.750, -0.500).

The resulting closed section, in order, is:
`(20.750,0), (22.050,0), (32.500,-7.100), (31.6103,-7.100), (21.7690,-0.4136), (20.750,-0.500)`.

Calculated properties:
- Normal offset is exactly 0.500 mm by construction along the conical flank.
- Lower radial seating land width: 0.8897 mm.
- Upper plateau width: 1.3000 mm.
- Closed meridian section area: 6.6565 mm².
- The polygon is ordered as a single non-crossing loop by the construction; a FreeCAD BRep validity/revolution check remains required before accepting it.

### Assembly relationship to check before builder replacement

With the existing cover seat placement z=-0.8 mm, the candidate lower seating plane is at global z=-7.9 mm. The existing horn-mouth plane is placed at global z=-8.9 mm from the 1.0 mm user-confirmed protrusion. Their axial datum difference is 1.0 mm. The candidate's lower seating annulus (r=31.6103–32.5 mm) and horn mouth land (r=20.8–21.6 mm) are radially separate; the current report does not establish a direct cover-to-horn contact. The mounting-flange top/bevel faces must therefore be inspected in the same global meridian before deciding which face the candidate lower land mates with.

The previous cover BRep Z-min discrepancy (0.4136 mm) is explained by the old profile's normal-offset endpoint and is not a valid target to preserve if the profile topology is replaced. Do not carry the old cover/horn 1.3373 mm minimum forward as an interface clearance.

### Decision

The raster registration and candidate section support the interpretation that the cover is a thin conical annular cap: narrow upper plateau, outward/downward outer flank, and lower seating land. They do not yet prove the correct axial datum, exact plateau width, or flange mating face. No component builder, parameter, assembly placement, exploded offset, or test was modified in this increment.

### Next bounded action

Project the candidate cover, current horn, and mounting-flange/bevel meridians into one common global (r,Z) frame and report all candidate face overlaps, separations and contact intervals. Only if that interface map is coherent should a separate implementation increment replace the cover profile and add focused BRep tests.


## Flange cross-check of the candidate — interface not yet coherent

The current mounting-flange builder was inspected in the same radial/axial section. Its revolved section is:
`(20.75,0), (32.50,0), (32.50,-0.80), (43.50,0), (43.50,3.00), (20.75,3.00)`.

The flange is currently placed at the assembly origin. The cover's default reference placement is z=-0.8 mm. Therefore the candidate cover's global section spans z=-0.8 to -7.9 mm, while the flange solid occupies:
- r=20.75–32.50 mm: z=0 to +3.0 mm;
- r=32.50–43.50 mm: between the bevel line z=-0.8 at r=32.50 and z=0 at r=43.50, extending to z=+3.0 mm.

The report-only candidate cover and this flange section share, at most, the single radial/axial point (r=32.50, z=-0.80); they do not share a finite seating face. The candidate's lower seating annulus at global z=-7.9 is 7.1 mm behind the flange's inner lower face. Thus the candidate contour cannot be installed at the current cover placement and treated as a flange-mating replacement. A builder change would require an explicit reconciliation of the component stack and reference datum, not just reversing the meridian.

This is a decisive interface constraint. It also means the earlier visual inference about which side of the drawing corresponds to negative CAD Z is not yet enough to select the candidate as final geometry. The drawing's lateral projection establishes the visible silhouette, but the cover/flange contact topology and assembly axial direction still need to be registered together. Preserve the current builder and all placements until that is resolved.

### Revised next bounded action

Reconstruct the drawing's lateral axial datum chain from the labelled 49.5 mm overall and 38.5 mm rear-depth dimensions, then register the flange plate, its 0.8 mm bevel, the cover silhouette and horn-mouth 1.0 mm protrusion in one signed Z coordinate frame. Determine which component surface occupies the Ø65 base and which axial face is the cover's flange seat. Only then decide whether the discrepancy is profile orientation, cover placement, or component ownership.


## Signed axial datum-chain reconstruction — 2026-12-15

The original drawing image was re-opened at full resolution. The two vertical dimensions have distinct start planes:
- 49.5 mm runs from the top of the raised Ø65 feature to the rear/bottom datum of the housing.
- 38.5 mm runs from the rear face of the mounting flange to that same housing datum.

Therefore the drawing directly establishes the axial separation between the raised feature top and the flange rear face:
`49.5 - 38.5 = 11.0 mm`.

The flange builder establishes its front face at assembly Z=0 and its rear face at local Z=+3.0 mm (3.0 mm remains a preliminary, raster-derived thickness, not a drawing callout). The cover's reference placement is Z=-0.8 mm, and the current cover height is 7.1 mm. The horn protrusion beyond the cover rear face is 1.0 mm. The front-case builder begins at Z=+3.0 mm and uses 38.5 mm from flange rear as the rear-depth datum.

### Axial chain in the existing CAD sign convention

Taking the flange front face as Z=0 and positive Z toward the rear:
- Flange front face: Z=0.0 mm.
- Flange rear face: Z=+3.0 mm (provisional thickness).
- Cover's outer/base reference plane: Z=-0.8 mm (derived from user-confirmed 0.8 mm bevel height).
- Cover's raised top plateau: Z=-0.8-7.1 = -7.9 mm.
- Horn-mouth top edge: Z=-7.9-1.0 = -8.9 mm.
- Rear housing datum from drawing: Z=3.0+38.5 = +41.5 mm.
- Predicted overall top-to-rear distance: 41.5-(-7.9) = 49.4 mm.

The 49.4 mm assembled chain differs from the drawing's 49.5 mm by 0.1 mm, which is consistent with the displayed dimensions' rounding and the provisional 3.0 mm flange thickness. This is a coherent datum chain, unlike the previous comparison that treated the 38.5 mm dimension as starting at the flange front face.

The 49.5 mm and 38.5 mm dimensions do **not** imply an 11 mm cover height. They imply 11 mm from the raised-feature top to the flange rear face; subtracting the provisional 3.0 mm flange thickness gives approximately 8.0 mm from the raised-feature top to the flange front face. The current 7.1 mm cover height plus the 0.8 mm bevel offset gives 7.9 mm, agreeing within the 0.1 mm rounding residual.

### Corrected interpretation of the drawing's slope in CAD coordinates

The drawing's raised-feature contour runs from the small-radius upper plateau toward the larger-radius Ø65 perimeter as it descends toward the flange. In the CAD convention (positive Z toward the rear), this is **increasing** Z, not decreasing Z. The earlier report-only candidate used the opposite signed Z direction and must be treated as superseded.

The corrected report-only outer contour in cover-local coordinates is:
- (r=20.750, z=-7.100) upper plateau inner edge.
- (r=22.050, z=-7.100) upper plateau outer edge.
- (r=32.500, z=0.000) Ø65 lower perimeter / cover base reference.

With the existing cover placement Z=-0.8 mm, this projects to global Z=-7.9 at the plateau and Z=-0.8 at the Ø65 perimeter. The Ø65 perimeter therefore coincides with the lower endpoint of the flange's user-confirmed 0.8 mm transition bevel at (r=32.5, Z=-0.8). The drawing, axial stack and existing placement are now mutually consistent to the precision of the available evidence.

A 0.5 mm normal-offset inner contour can be calculated, but its endpoint/interface with the flange bevel and horn still requires a BRep-level contact/overlap check. In particular, a normal offset of the conical flank does not automatically create a finite mating face with the flange; the current flange bevel and the cover contour meet at a perimeter datum. Do not claim bonded-area contact or physical sealing from this section construction alone.

### Corrected decision

The previous conclusion that the candidate cover sat 7.1 mm behind the flange face was based on a reversed signed axial direction and is withdrawn. The axial datum chain now supports the existing cover placement and 7.1 mm height as a coherent provisional reconstruction. The drawing also supports the outward/downward conical silhouette as cover-owned. The remaining discrepancy is therefore primarily the current builder's **section orientation/topology**, not a reason to move the assembled cover or alter the 49.5/38.5 mm case datums.

No component builder, assembly placement, exploded offset, or test has been changed. The corrected candidate remains report-only pending a closed-section BRep and interface validation.

### Next bounded action

Build a report-only candidate using the corrected signed contour and current 0.5 mm wall placeholder; calculate its revolved BRep validity, flange-bevel intersection/contact interval, horn-mouth land relationship, and save/reopen persistence in an isolated test document. Do not change the production builder until those checks establish a coherent, non-interfering interface.


## Corrected signed thin-shell candidate — report-only calculation

Using the established cover-local datum (outer Ø65 base at local z=0; raised plateau at local z=-7.1), the outward/increasing-Z flank has:
- `dr = 32.50 - 22.05 = 10.45 mm`
- `dz = 7.10 mm`
- meridian length `L = 12.633784 mm`
- unit normal toward the shell interior `(-0.561985, +0.827147)`.

A 0.5 mm normal offset gives:
- outer-base inner-side point: (32.219007, +0.413574) mm;
- plateau-side offset point before corner miter: (21.769007, -6.686426) mm.

The inner conical offset intersects the top plateau's 0.5 mm underside (z=-6.6 mm) at r=21.896212 mm. A closed, mitered report-only section is therefore:
`(20.750,-7.100), (22.050,-7.100), (32.500,0.000), (32.219007,0.413574), (21.896212,-6.600), (20.750,-6.600)`.

Calculated:
- conical normal wall: 0.500 mm;
- top plateau wall: 0.500 mm;
- plateau width: 1.300 mm;
- outer slope length: 12.633784 mm;
- closed meridian area: 6.840467 mm²;
- cover global plateau plane after placement Z=-0.8: Z=-7.9 mm;
- cover global Ø65 base perimeter after placement: Z=-0.8 mm;
- global inner offset base-side point: (r=32.219007, Z=-0.386426) mm.

This polygon is a report-only mathematical construction. The endpoint at (r=32.219007, Z=-0.386426) lies radially inside the flange's Ø65 bevel start; it does not establish a finite mating surface with the flange. The outer cover perimeter and flange bevel meet at their common perimeter datum (r=32.5, Z=-0.8). The candidate's actual BRep intersection/contact and its relationship to the horn must be tested before any implementation decision. No production geometry or placement has changed.

The previously documented opposite-signed candidate (plateau at local z=0, base at local z=-7.1) is superseded by this corrected signed construction. The earlier flange mismatch conclusion based on that opposite-signed section is likewise superseded; the remaining question is whether the corrected shell thickness and horn/flange interfaces form valid non-interfering BReps.


## Isolated candidate-test preparation — source-of-truth discrepancies found

Before generating another cover BRep candidate, the current implementation and its component reconstruction record were compared directly. They are not equivalent. This invalidates the assumption that the previously calculated three-station conical shell is already a faithful candidate for the documented cover.

### 1. Current builder section versus documented drawing section

The modular builder `freecad/python/ft17h/components/aluminium_cover.py` currently constructs these five local meridian points (mm), using defaults Ø65 OD, Ø41.5 ID, 7.1 mm height, 1.3 mm top-land width and 0.5 mm provisional wall:

- (20.750000, 0.000000)
- (32.500000, 0.000000)
- (32.219007, +0.413574)
- (21.769007, -6.686426)
- (20.750000, -0.500000)

The middle two points are a 0.5 mm normal offset of one straight segment from the outer radius to the top-land radius. The builder has no intermediate station at (23.35,-6.3), and its profile does not contain the documented upper bevel / plateau contour.

The reconstruction record `docs/cad/drivers/fostex-ft17h/aluminium-cover-section.md` instead records this five-station outer silhouette (mm):

- (20.750, -7.100) upper inner edge
- (22.050, -7.100) upper land / bevel transition
- (23.350, -6.300) upper bevel / main bevel transition
- (32.500, 0.000) lower outer edge
- (20.750, 0.000) lower inner edge

These two polygons are not equivalent descriptions of the same section. In particular, the builder's current minimum local Z is -6.686426 mm, whereas the documented outer silhouette reaches -7.1 mm. The builder's 0.5 mm wall placeholder is not a substitute for the missing two-bevel station geometry. The 1.3 mm top-land radial width is provisional; the 0.8 mm bevel height is user-confirmed and must not be confused with that radial width.

### 2. Actual assembly placement versus the 1.0 mm protrusion requirement

The current assembly driver computes the horn-mouth placement using the drawing dimensions:
`mouth_global_z = flange_thickness + rear_depth_from_flange_rear - overall_depth_drawing`.

With current defaults (3.0, 38.5, 49.5 mm), this is:
`3.0 + 38.5 - 49.5 = -8.0 mm`.

The cover reference placement is -0.8 mm. The driver computes its cover rear-face reference as:
`cover_placement_z - cover_height = -0.8 - 7.1 = -7.9 mm`.

Therefore the implemented axial separation between the horn-mouth datum and the cover rear-face reference is **0.1 mm**, not the user-confirmed **1.0 mm** protrusion. To satisfy the 1.0 mm protrusion at the same cover datum, the horn-mouth plane would be -8.9 mm. The difference between these two horn-mouth stations is exactly 0.9 mm.

This is the actual code-level form of the unresolved 0.9 mm conflict. The assembly driver already documents that it preserves the drawing-derived mouth station rather than hiding the conflict by moving the rear case. The previous report's use of -8.9 mm as though it were the current assembled horn placement was incorrect and is withdrawn.

There is a further distinction: the driver's cover rear-face datum is computed from the nominal cover height; it is not proven to coincide with the minimum-Z face of the current cover BRep. Given the section discrepancy above, that coincidence must not be assumed.

### 3. Interface validation boundary

The next isolated FreeCAD diagnostic must preserve three separate objects:
1. Current production cover BRep, built unchanged by the existing component builder.
2. Documented five-station drawing silhouette, revolved as a separate report-only candidate.
3. Existing flange and horn BReps at their actual assembly placements.

It should report, not prescribe:
- validity, solid count, volume and bounds for both cover shapes;
- actual cover/horn/flange placement datums;
- pairwise BRep common volumes and minimum distances after applying component placements;
- the 0.1 mm drawing-derived versus 1.0 mm user-confirmed horn-mouth datum discrepancy;
- save/reopen persistence for the diagnostic document and candidate feature.

The five-station silhouette is an image/drawing-derived envelope, not yet a complete manufacturable thin-shell section. Do not silently add the 0.5 mm wall, infer a bonded surface, or treat its revolved volume as physical material. If the candidate envelope overlaps the flange or horn, report that as a topology/ownership question rather than weakening a test or moving a component.

### Decision

No production builder, assembly placement, exploded offset, parameter classification, or existing assertion is changed in this increment. The previous three-station thin-shell candidate and the claim that the existing assembly satisfies the 1.0 mm protrusion are both superseded. The next implementation step is an isolated diagnostic of the current BReps and a separately named drawing-envelope candidate; no geometry replacement is authorised until that report exists.


## Correction after direct assembly-placement source inspection — 2026-12-15

The preceding subsection claiming that the current assembled horn-mouth plane remains at the drawing-formula station Z=-8.0 mm is incorrect for the actual top-level assembly path and is withdrawn.

The current `assembly/driver.py` explicitly computes the cover rear-face reference with `cover_placement.multVec(Vector(0,0,-cover_height))`, then supplies an explicit `horn_passage` placement at `cover_rear_face.z - horn_protrusion`. The front acoustic stack honours that explicit placement. With the current default cover reference Z=-0.8 mm, height 7.1 mm and user-confirmed protrusion 1.0 mm:
- cover rear-face reference: Z=-7.9 mm;
- actual assembled horn-mouth plane: Z=-8.9 mm;
- actual reference-to-mouth separation: 1.0 mm;
- independent drawing-formula station: Z=-8.0 mm;
- actual assembled horn-mouth minus drawing-formula station: -0.9 mm.

Thus the current assembly deliberately prioritises the user-confirmed 1.0 mm protrusion and records the 0.9 mm disagreement with the drawing's 49.5/38.5 mm overall/rear-depth datum. The prior statement that the actual assembly had only 0.1 mm protrusion was based on reading the front-case builder's default reference placement while overlooking the explicit top-level override. It is withdrawn. The actual cover BRep minimum-Z face is still not assumed to coincide with the nominal rear-face reference; the diagnostic records both.

### Report-only BRep diagnostic added

`freecad/tests/headless_cover_interface_diagnostic.py` builds the existing production assembly unchanged, creates a separately named five-station drawing-envelope candidate, transforms each relevant shape into assembly coordinates, and records pairwise BRep common volumes and minimum distances for cover/flange/horn/candidate pairs. It records actual placements and both axial datum interpretations, then saves, closes and reopens the FCStd document to verify persistence.

The candidate is an image/drawing-derived envelope, not a thin-shell material definition. No overlap or distance is automatically labelled acceptable: the report is diagnostic evidence for the next geometry decision. The diagnostic is added to the pinned FreeCAD CI workflow and emits `cover-interface-diagnostic-report.json` plus an FCStd artifact. It does not change production builders, assembly placements, exploded offsets or existing test assertions.


## Diagnostic coordinate correction — 2026-12-15

The first successful CI execution of the report-only diagnostic revealed that the drawing-envelope candidate's cover axial placement was applied twice: once to its vertices and again through the feature placement/global-shape transform. Its initial reported bounds (-8.7 to -1.6 mm) were therefore invalid for assembly comparison. Those candidate intersection and clearance figures are withdrawn and must not be used.

The diagnostic is corrected by expressing the candidate vertices directly in assembly Z (drawing station Z plus the cover placement offset) while retaining identity feature placement. It now asserts the expected global candidate bounds Z=-0.8 to -7.9 mm before computing pairwise relationships and repeats the save/reopen volume comparison in assembly coordinates. Production component placement handling is unchanged. The next CI run, not the first successful run, is the authority for candidate interface measurements.


## Corrected diagnostic results — CI run #49524339504

Exact-head validation completed successfully on `1a4aac51f0a9e6d43b3749c952654b051edbce4a` using Devuan Freia / FreeCAD 1.1.3+dfsg-3. All 15 workflow steps passed, including pure-Python motor/voice-coil tests, motor geometry, cover, horn/phase-plug, top-level assembly, corrected cover-interface BRep diagnostic, artifact upload and cleanup. Artifact ID `16871500271`, name `freecad-1.1.3-motor-validation`; SHA256 `fbaf1043c3c273de30ac5a3df2b838271787409257b19ca5317834930b662efa`.

The corrected diagnostic candidate global bounds are X/Y ±32.5 mm, Z=-0.8 to -7.9 mm; it is valid, one solid, volume 7263.6156369 mm³. Save/reopen passed and preserved the candidate volume and bounds. These are drawing-envelope diagnostic results only.

### Actual placed production BRep observations

- Production cover: valid BRep, two solids, volume 5707.9566848 mm³, global bounds X/Y ±32.5 mm and Z=-1.1864264 to -8.2864264 mm. Its body placement is Z=-0.8 mm. The BRep's lowest point is 0.3864264 mm below the nominal cover rear-face reference Z=-7.9 mm. Do not conflate the nominal reference plane with the actual BRep boundary.
- Flange: valid BRep, one solid, volume 14523.9708336 mm³, global Z=-0.8 to +3.0 mm.
- Horn passage: valid BRep, one solid, volume 1232.0861937 mm³, global Z=-17.8 to -5.4438719 mm; object placement Z=-8.9 mm.
- Cover-to-flange minimum BRep distance: 0.47778885 mm; common volume zero.
- Cover-to-horn minimum distance: 8.78044034 mm; common volume zero.
- Flange-to-horn minimum distance: 12.79479862 mm; common volume zero.
- Flange-to-drawing-envelope candidate minimum distance: numerical zero (4.44e-16 mm).
- Cover-to-candidate common volume: 5418.1115177 mm³. This is not a wall-thickness or conformance metric: the candidate is a filled solid envelope and the production cover is a thin shell. The intersection is expected to be interpreted only as an envelope-containment comparison, not as a physical interference.

### Profile reconciliation

The source builder confirms the production cover is a thin annular cap with a single straight offset outer slope. Its section points are derived from OD 65 mm, ID 41.5 mm, height 7.1 mm, provisional top-land width 1.3 mm and provisional wall 0.5 mm. The documented drawing silhouette instead has a main-bevel/upper-bevel transition at (r=23.35,z=-6.3), an upper-bevel/top-land transition at (r=22.05,z=-7.1), and a top land to r=20.75. The production builder's offset of one straight slope does not reproduce those two distinct drawing segments. The current BRep results establish a genuine profile-definition mismatch, but do not by themselves justify changing the builder: the drawing stations remain raster-derived and the thin-wall offset/material boundary needs a separate explicit construction decision.

### Axial interpretation retained

The top-level assembly places the horn mouth at Z=-8.9 mm, giving the user-confirmed 1.0 mm projection relative to nominal cover rear-face reference Z=-7.9 mm. The independent drawing formula gives Z=-8.0 mm, a 0.9 mm conflict. The actual cover BRep minimum Z=-8.2864264 mm is an additional distinct observation; the nominal reference is not the BRep boundary.

No production geometry, component builder, assembled placement, exploded offset or test assertion changed in this increment. The corrected candidate report is now suitable for comparison within its stated envelope-only limits.

## Next bounded action

Construct and test a separate two-bevel thin-wall *candidate section* from the documented five stations, using an explicit normal offset of the polyline by the provisional 0.5 mm wall thickness. Keep the drawing envelope, inner/outer material boundaries, nominal reference plane and production cover as separate objects. Compare candidate section stations and BRep distances/volumes to the production cover and flange; do not promote raster-derived stations or placeholder wall thickness to measured values and do not replace the production builder in that experiment.


## Two-bevel normal-offset candidate — diagnostic increment

A report-only thin-wall *profile strip* candidate is added to the existing FreeCAD diagnostic. The four drawing-derived stations are treated as an ordered meridian from the outer rim toward the axis:
`(32.50,0.0)`, `(23.35,-6.30)`, `(22.05,-7.10)`, `(20.75,-7.10)` mm.

The diagnostic computes a mitered right-hand normal offset of each segment by the existing provisional 0.5 mm wall value, using line intersections at the two bevel junctions. It revolves the closed strip between the original and offset polylines and records both station sets, BRep validity, solid count, volume, bounds and pairwise relationships to the production cover, flange, horn and filled drawing envelope. It saves/reopens the candidate and checks that its volume and validity persist.

This is deliberately a *profile strip*, not a complete cover: it does not assume or invent the annular cap's inner closure, bond face or attachment topology. The right-hand offset side is explicitly the material-side convention for the ordered outer-to-inner meridian. The station positions remain raster-derived provisional evidence; wall thickness remains a placeholder. No operator input is required for this diagnostic convention because it is isolated, reversible and does not change production geometry. It must not be promoted to the production builder unless subsequent interface comparison supports the same construction and the cap closure is independently resolved.

The CI workflow now asserts that the candidate is a valid single solid with four offset stations. Await exact-head CI and inspect the resulting report before deciding whether the drawing profile itself is consistent with the production cover's outer material boundary.


## Coordinate-frame correction to the BRep diagnostic — 2026-12-15

Inspection of the successful two-bevel artifact exposed a second diagnostic-only coordinate error. The helper applied `obj.Placement` to every object's `Shape`. The top-level assembly smoke test's `shape_record` reads `PartDesign::Body.Shape.BoundBox` directly; for the cover Body, this is already in its placed assembly coordinate frame. Applying the Body placement again shifted the reported production cover by a second -0.8 mm. The earlier production-cover global bounds and all pairwise relationships involving that Body are withdrawn.

The helper now treats `PartDesign::Body.Shape` as already placed and applies `Placement` exactly once only to standalone feature objects such as the horn passage and diagnostic candidates. Exact-head assertions tie the production cover bounds to the top-level assembly smoke-test observations: Zmax=-0.3864263652 mm and Zmin=-7.4864263652 mm. The drawing-envelope candidate remains an identity-placed standalone feature whose vertices already include the -0.8 mm cover seat offset. The profile-strip candidate also has identity placement.

This correction does not change production geometry or placements. The previous candidate itself remains valid and save/reopen-persistent, but no pairwise result involving the production cover is authoritative until the corrected helper passes CI and its artifact is inspected.


## Complete annular-cap candidate — diagnostic follow-on

The corrected exact-head report establishes that the drawing-envelope candidate is 0.5078 mm from the placed horn passage, while the existing production cover is 1.3373 mm from it. Their difference is 0.8295 mm, close to the approximately 0.9 mm scale discrepancy noted in the lateral drawing. The two-bevel profile-strip candidate is also 0.5078 mm from the horn. This is a strong provisional indication that the current single-bevel cover profile is responsible for most of the observed discrepancy, but it is not yet a production acceptance result.

The diagnostic now adds a *complete annular-cap candidate* to test the section interpretation without modifying the production builder. It retains the existing builder's annular top face and shallow inner return at the provisional wall thickness, replaces the single straight bevel with the four drawing-derived outer stations, and uses the same mitered 0.5 mm normal offset for the underside return. It does not add a deep cup wall or independent base. The candidate is separately named, compared against the production cover, flange and horn, and checked for valid single-solid BRep and save/reopen persistence.

This candidate is an evidence-led reconstruction experiment: the four outer stations remain drawing/image-derived provisional values; the 0.5 mm wall remains provisional; the shallow inner return is inherited from the existing builder's architectural interpretation. The candidate must not replace production geometry until its BRep, interface and section comparisons pass exact-head CI and the remaining drawing correspondence is reviewed.


## Production cover two-bevel reconstruction — pending exact-head validation

The complete two-bevel annular-cap candidate passed FreeCAD 1.1.3 BRep validation and save/reopen in run #49533017192. It is a valid single solid, volume 1164.0680584 mm³, global bounds Z=-0.3881761 to -7.9 mm. Its horn clearance is 0.5077651 mm and its flange relationship is zero-distance contact without common volume. The production cover's horn clearance is 1.3373031 mm; the 0.8295379 mm difference is close to the approximately 0.9 mm lateral-drawing discrepancy. The candidate's provisional normal offset remains 0.5 mm.

On that evidence, the production builder is now being reconstructed using the recorded five-station drawing section, the user-confirmed 0.8 mm upper-bevel axial height, a raster-derived provisional main/upper junction radius of 23.35 mm, and the provisional 0.5 mm normal offset. The section retains the existing shallow annular-cap architecture: top annular face, two-bevel outer contour, offset return, and short inner-edge closure. No deep cup wall, independent base, change to the flange builder, or assembly placement change is introduced.

The aluminium-cover smoke test now checks the four drawing-derived outer stations, four normal-offset stations, 0.5 mm normal separation and segment parallelism. The assembly BRep diagnostic now requires the production cover to coincide with the separately generated full-cap candidate, including volume equality. This adds an explicit builder-to-reference geometry contract; it does not weaken any prior test. All source stations remain image-derived provisional except the 0.8 mm upper-bevel axial height; wall thickness remains provisional. Exact-head CI must pass before the builder reconstruction is accepted.


## Corner-miter correction — production smoke passed, interface diagnostic exposed self-intersection

Exact-head CI run [#49534014951](https://github.com/incus-skills/open-baffle-lab/actions/runs/49534014951) completed with the motor, cover, horn/phase-plug, full assembly, exploded-view and save/reopen smoke steps passing; the report-only interface diagnostic failed. The artifact shows the production cover as a valid BRep but with three solids (volume 1523.0991884 mm³). Its section's first normal-offset point was calculated from the bevel segment alone, without the adjoining top-face segment. This placed the offset point above the top-face datum and caused the section polygon to self-intersect. A valid BRep and passing save/reopen were therefore insufficient to accept the profile.

The diagnostic's full-cap candidate is corrected independently: the outer corner offset is now the line intersection of the top-face offset and first-bevel offset. The diagnostic requires a valid section face and a valid single-solid revolved candidate; it reports, but does not yet assert, equivalence with the production cover. The production builder remains unchanged in this increment. The coordinate assertion is also updated to the new production-cover bounds Z=-0.3881761 to -7.9 mm, as recorded by the exact-head assembly smoke test.

Next bounded action: run the corrected mitered candidate through FreeCAD CI, inspect its section and interface distances, then promote that exact validated section into the production builder and require a single-solid BRep plus candidate equivalence. Do not relax the existing validity, placement, exploded-view or persistence checks.


## Validated outer-corner miter and production promotion — 2026-12-15

The mitered complete-cap candidate passed exact-head CI run [#49535457520](https://github.com/incus-skills/open-baffle-lab/actions/runs/49535457520). FreeCAD 1.1.3 produced a valid one-solid BRep, volume 1976.1809776 mm³, global Z bounds -0.8 to -7.9 mm; save/reopen preserved volume and bounds. The outer corner miter is (r=30.8921335,z=-0.5) mm in the local section. The candidate-to-horn minimum meridian/BRep distance remains 0.5077651 mm; candidate-to-flange is zero-distance contact with no common volume. The source stations and 0.5 mm wall remain provisional as previously classified.

The earlier complete-cap candidate without the top-face miter was a self-intersecting section: its offset endpoint was (r=32.2164491,z=+0.4118239), above the top-face plane. It produced a valid-looking one-solid Part.Face result, but the production PartDesign Revolution interpreted the crossing as three solids. That candidate is withdrawn. The corrected miter intersects the top-face offset line and first-bevel offset line, yielding a simple section face and a one-solid revolved candidate.

The exact validated miter is now promoted into the production cover builder. The builder's smoke test requires one connected solid, four source stations, four offset stations, parallel offset segments, 0.5 mm normal separation and the correct outer-corner miter. The assembly diagnostic requires the production cover to coincide with the independently constructed mitered cap candidate, including one-solid topology and volume equality. The top-level assembly smoke test must still pass unchanged, including assembled placements, exploded presentation restoration and save/reopen.

The 0.8295 mm cover-to-horn meridian clearance delta and the 0.9 mm horn-to-rear-case axial drawing conflict are distinct observations. The first concerns section-boundary proximity (existing production profile 1.3373 mm versus drawing envelope 0.5078 mm); the second concerns the axial distance from horn mouth to rear-case end (actual 50.4 mm versus drawing 49.5 mm). The user-confirmed 1.0 mm horn protrusion from the cover reference remains separately preserved. Do not conflate these values or change the horn/rear-case assembly datum while resolving the cover profile.

Next bounded action: validate the promoted production builder at exact head. If the builder-to-candidate equality, one-solid topology, assembly, exploded-view and persistence checks all pass, proceed to the separate axial-datum investigation without changing the user-confirmed horn protrusion.


## Axial horn / rear-case datum conflict isolated — no geometry change

The exact-head production-cover run [#49536304318](https://github.com/incus-skills/open-baffle-lab/actions/runs/49536304318) passed all 15 workflow steps. The mitered production cover is one valid solid (1976.1809776 mm³), matches the independent candidate with zero minimum distance and equal common volume, and preserves save/reopen. The complete-driver and detailed exploded presentation tests also passed; 19 presentation objects were moved and restored without changing canonical assembled placements.

A separate axial datum calculation now distinguishes the 1.0 mm user-confirmed horn protrusion from the 49.5 mm drawing-defined horn-mouth-to-rear-case distance. With rear-case end Z=41.5 mm, the drawing implies horn-mouth Z=-8.0 mm. The cover rear-face reference is Z=-7.9 mm, so the drawing-implied projection is 0.1 mm. The assembled model retains mouth Z=-8.9 mm and 1.0 mm projection, producing 50.4 mm overall and a 0.9 mm conflict. This is not the same measurement as the 0.8295 mm radial/meridian cover-to-horn clearance delta.

No production horn placement or rear-housing dimension has been changed. The assembly smoke report now records the drawing-implied mouth station and 0.1 mm projection alongside the user-confirmed 1.0 mm projection. This exposes the exact evidence conflict without silently overriding either source. It is a genuine operator decision whether the drawing-defined 49.5 mm overall dimension should supersede the earlier user-confirmed 1.0 mm projection, or whether the 1.0 mm projection should remain authoritative and the 0.9 mm drawing conflict be retained.

All other bounded actions remain authorised and will continue. The axial datum itself cannot be reconciled without choosing between those two conflicting constraints.


## Axial-datum report serialization guard — 2026-12-15

The first CI execution after adding the drawing-implied axial calculations passed the assembly smoke test, but artifact inspection showed the three new values were present in the internal `validation_metrics` map and omitted from the final JSON report serialization. The report dictionary now explicitly exports the drawing-implied mouth Z, drawing-implied cover projection, and difference from the user-confirmed projection. The workflow asserts -8.0 mm, 0.1 mm and 0.9 mm respectively. This does not change geometry or the retained 1.0 mm assembled projection; it ensures the evidence conflict is visible in the artifact.


## Axial drawing endpoint ambiguity — 2026-12-15

The previous interpretation that the drawing's 49.5 mm dimension necessarily begins at the horn mouth was too strong. Inspection of the lateral drawing shows two closely spaced horizontal lines at the upper profile, separated by approximately 0.9 mm at the available raster scale. The dimension extension endpoint is not unambiguously attributable to the horn mouth versus the aluminium-cover surface from this image alone.

The assembly report now records both conditional interpretations:
- If 49.5 mm references the horn mouth: mouth Z=-8.0 mm and projection from cover rear reference Z=-7.9 mm is 0.1 mm.
- If 49.5 mm references the aluminium-cover surface: actual cover-to-rear-case distance is 49.4 mm, only 0.1 mm from the drawing value.
- The actual model horn-mouth-to-rear-case distance remains 50.4 mm, while the user-confirmed horn protrusion magnitude remains 1.0 mm.
- The image-derived horn/cover offset magnitude is provisionally estimated at 0.9 mm; the model magnitude differs by 0.1 mm. Direction and which line represents which component remain unresolved.

The prior report labels that treated the 0.1 mm projection as an unconditional drawing requirement are superseded. No horn placement, rear-case dimension, cover geometry or exploded offset is changed by this interpretation review. CI asserts both conditional calculations and the unresolved endpoint identity rather than selecting one.

Operator input is now genuinely necessary: identify whether the 49.5 mm dimension extension line references the horn mouth or the aluminium-cover surface (or identify the two upper horizontal lines by component). Until then, preserve the current 1.0 mm user-confirmed horn projection and do not claim axial drawing consistency.
