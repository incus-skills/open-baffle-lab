# 2026-12-12 — Hidden motor-fixing reference component

## Working position

The terminal carrier PCB/front-case slot pairing is now represented by a dedicated component builder and composition helper. The next outstanding mechanical interface is the three hidden motor-to-case fixing locations. The repository's local `fastener-interface-policy` was read before modifying this area.

This is a reconstruction, not a new fastener design. The available record identifies three fixing locations and provides an approximate image-registration pattern (radius 24.7 mm, phase 281 degrees). It does not establish the original fastener family, nominal size, head form, shank, thread, engagement, host-hole geometry or seating dimensions.

## Change made

Added `python/ft17h/components/fasteners.py` as a reference-only builder and `build_fasteners.FCMacro` as its standalone inspection entry point.

The builder:
- consumes the motor builder's fixing-pattern parameters rather than maintaining a second independently editable pattern;
- creates three zero-dimensional Part vertex references in the motor-local XY frame;
- accepts a shared assembly placement and optional parent container;
- returns the fixing centres and declares the `motor_hidden_fastener_joint` interface;
- records that screw identity and host-side holes/seats remain unresolved.

No screw solids, shafts, heads, threads, bores, counterbores, spotfaces or engagement geometry were created. The three motor-fixing locations remain distinct from the three central drawing-visible registration features and from the four flange mounting holes.

The component package exports the new builder, the registry now identifies its geometry state as `reference_locations_only`, and the component inventory and FreeCAD README record the evidence boundary. A pure-Python test module covers inheritance of the motor pattern, parameter propagation and the unresolved fastener/host-hole status.

## Validation boundary

The new Python source and macro were committed through the GitHub file API. The test module has not been executed. The container still cannot clone the repository because outbound DNS resolution to GitHub is unavailable, and no FreeCAD 1.1.3 runtime is available here. In particular, the use of a compound of Part vertices, visibility and placement behaviour must be checked in FreeCAD.

This change does not establish physical fastener geometry or CAD validity. The motor fixing-pattern radius and phase remain preliminary image-registration values.

## Resume point

1. Execute the reference macro in FreeCAD 1.1.3 and confirm that all three datum vertices appear at the expected positions and follow the optional assembly placement.
2. Inspect the physical drive-unit and case interfaces, or obtain dimensioned source evidence, before selecting a fastener placeholder or adding host holes/seats.
3. Keep fastener identity unresolved until evidence supports it. If a candidate placeholder is later useful, record its candidate identity, dimensions, source standard and dependent provisional geometry separately.
4. Continue the terminal electrical interface only when the carrier/terminal image or physical board supplies evidence for terminal geometry and lead routing.


## Subsequent image comparison — motor-front heads and case apertures

A direct visual inspection was made of two Library images:

- `fostex_ft17h-bare-drive-without-phase-plug.jpg`: three visible fastener heads on the outer region of the motor-front plate, alongside the separate purple terminal carrier.
- `fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg`: three larger apertures with bright annular rims on the inner circular region of the exposed front case, plus a visually distinct set of smaller dark fasteners.

The two three-feature sets have a broadly similar circumferential arrangement and are a plausible motor-to-case joint correspondence. This remains a topology-level hypothesis only. The photographs have different rotations and have not been registered to a common centre/angular datum. The three motor-front heads cannot yet be assigned one-to-one to the three case apertures. Nor can the smaller dark case fasteners be assigned to this joint.

The interface record now states this as `visual_correspondence_candidate_geometry_unverified`, with common-datum registration, feature identity, fastener direction, retention role, hole/seat geometry and axial contact surfaces explicitly unresolved. The fastener builder metadata carries the same evidence boundary, and a source-level test prevents this interface from being promoted to a verified geometry state.

No host holes or counterbores have been added. No fastener dimensions have been selected. The preliminary 24.7 mm pattern radius and 281-degree phase remain the motor builder's image-registration parameters; this image comparison does not independently validate or refine them. The angular orientation difference between the two photographs prevents an absolute phase comparison, and the images are not used to derive millimetre dimensions.

## Next reconstruction operation

Establish the front-case centre and motor centre independently from their existing component datums, then compare the three-feature patterns in a common local frame using rotation-invariant angular spacing first. Only after the corresponding feature identities are established should the pattern be transformed into a shared angular datum. A dimensioned drawing or physical inspection is still required before assigning aperture diameter, depth, counterbore, thread or fastener geometry. Keep the case apertures and motor-side features owned by their respective component builders; the fastener interface coordinates them but does not author either host's geometry.


## Centre-relative image registration — first quantitative pass

The two original Library JPEGs were materialized at their native resolutions (bare drive 444 × 439 px; exposed front case 460 × 458 px) and inspected directly. No image was rescaled or treated as a calibrated drawing. Approximate pattern centres and feature centres were manually picked in source-image pixel coordinates:

| Image | Pattern centre (px) | Three candidate feature centres (px) |
|---|---:|---|
| Bare drive | (222, 219) | (220, 31), (94, 357), (400, 277) — three visible motor-front screw heads |
| Exposed front case | (230, 229) | (245, 87), (331, 310), (107, 270) — three larger bright-rimmed apertures |
| Exposed front case | (230, 229) | (180, 95), (355, 167), (207, 354) — three smaller dark fasteners, comparison set |

These are manual pixel picks, not metrology. The centres are estimated from the visible circular envelopes; uncertainty from glare, perspective, edge selection and imperfect centring has not been quantified.

The angular intervals (sorted around each centre) are approximately:
- Motor-front heads: 136.5°, 114.8°, 108.7°.
- Larger case apertures: 114.5°, 122.8°, 122.7°.
- Smaller dark case fasteners: 84.1°, 149.1°, 126.8°.

The larger-aperture set produces the better of the two tested shape matches to the motor-front heads under an unordered, rotation-plus-uniform-scale fit: normalized RMS residual approximately 0.108 of the pattern RMS radius, versus approximately 0.185 for the smaller-dark-fastener set. The best larger-aperture candidate permutation maps motor points (top, lower-left, right) to case points (lower-left, lower-right, top), with a fitted image-plane rotation of approximately -101.3° from case-image coordinates to motor-image coordinates. These residuals are not physical tolerances. They indicate a better candidate than the smaller dark set, but the angular-gap mismatch is material and may indicate incorrect point picks, perspective/centre error, or genuinely different patterns. No one-to-one mechanical correspondence is accepted.

Added `python/ft17h/evidence/pattern_registration.py`, a pure-Python helper that enumerates point correspondences and fits rotation plus uniform image-space scale without reflection. It requires independently established pattern centres and manually selected feature coordinates. It explicitly reports that no physical scale is available. Added tests for rotation recovery, pattern mismatch, invalid point counts and non-finite inputs. The rotation convention is observed-image points rotated into the reference-image frame.

## Current conclusion and next evidence requirement

The two patterns are both three-feature arrangements, but their measured angular spacing is not the same. The larger case apertures remain the stronger candidate correspondence only because their fitted normalized residual is lower than the smaller dark fastener set; this is not sufficient to identify the joint. Do not change the motor fixing-pattern phase/radius, add case apertures, or create physical fasteners from this comparison.

The next useful evidence is a second independently selected centre/point annotation (preferably using circular edge fitting rather than visual point estimates), plus an image showing the motor and case in a known relative orientation or direct physical inspection. Re-run the helper with the refined image coordinates and record sensitivity to centre/point selection. A dimensioned drawing or physical measurements are still required for all hole, seat, thread and fastener dimensions.


## User-defined motor-front topology A–D — 2026-12-12

The user supplied a new by-eye, explicitly provisional interpretation of the bare-drive photograph `fostex_ft17h-bare-drive-without-phase-plug.jpg`. This supersedes the previous generic treatment of the central carrier recess and lead-relief topology:

- **A — voice-coil magnetic gap:** the central feature. It is the functional gap associated with the voice-coil former/winding fit. No new dimensions were supplied for A.
- **B — carrier locating relief:** the next concentric feature, locating the dome/voice-coil carrier. Its depth is provisionally **1.0 mm**.
- **C and D — wire reliefs:** two separate features at the floor of B. Each is provisionally **0.5 mm deep** and intersects the lower circumference of B.

These are user-observed topology and user-supplied construction placeholders, not measured section dimensions. The count of two for C/D and their relationship to the floor/lower circumference of B are carried as observed topology. Their angular positions, width, radial extension, exact plan shape, and relation to A's pole/gap boundaries remain unresolved. A's radial and axial dimensions remain governed by the existing voice-coil/motor fit contract and require later measurement.

Updated `components/motor.py` to replace the former three radial lead slots with two separate relief cuts beginning at the floor of B. The provisional depth is 0.5 mm; width and radial extension are explicitly retained as unmeasured construction placeholders. The carrier recess depth is tagged as a user-supplied provisional 1.0 mm. Superseded legacy radial-slot start/end parameters were removed. Updated the `voice_coil_magnetic_gap_fit` interface description to name A, B, C and D and preserve the distinction between the magnetic gap and carrier/lead-routing features.

No dimensions for A, no angular positions for C/D, and no physical screw or counterbore geometry were inferred. The new relief geometry has not been executed in FreeCAD; its cut intersection, validity and orientation still require visual inspection. In particular, the placeholder plan dimensions must be revisited against the photograph and physical unit before being treated as representative.


## Motor-front A–D construction and coupled fit increment — 2026-12-12

The user's A–D topology is now reflected in the component geometry and assembly contract.

**A — magnetic gap.** The motor builder now subtracts a separate annular clearance volume from the motor front plate, bounded by the current preliminary pole-piece OD Ø13.3 mm and outer gap ID Ø16.2 mm. The clearance volume is also returned as its own inspectable reference object, while the pole-piece envelope and outer boundary remain separate objects. The voice-coil fit contract consumes these exact motor-owned radial and axial parameters rather than its former unrelated fallback defaults. With the current construction seeds (former ID/OD Ø13.7/14.1 mm and winding OD Ø15.8 mm), the calculated radial clearances are 0.2 mm on the pole side and 0.2 mm on the outer-gap side. These are coupled preliminary fit values, not measured or accepted manufacturing clearances. The winding axial interval is checked against the motor gap interval.

**B — carrier locating relief.** The motor builder retains the concentric annular recess at radii 11.5–12.5 mm and depth 1.0 mm. Its dimensions remain preliminary except for the user's provisional 1.0 mm depth. The cardboard carrier-surround builder continues to inherit the motor-owned recess radii and uses a 0.8 mm preliminary thickness. The exact identity and seating relationship between this cardboard surround and the dome/voice-coil carrier remain to be confirmed; the two concepts are not silently collapsed into one component.

**C and D — wire reliefs.** The motor builder now has exactly two separately parameterized relief cuts. Each begins at the floor of B and cuts a further provisional 0.5 mm into the plate, with a placeholder 1.0 mm width and 1.0 mm radial extension across the annular recess. C and D have independent angular parameters. The previous implementation forced three slots at 120-degree intervals; that was inconsistent with the user's observation and has been removed. The present C/D angles (281° and 101°) are construction-only placeholders, not image-derived, and do not assert that the two features are diametrically opposed. The carrier-surround builder consumes the same radial extension, width and independent angular positions so its two interruptions align with the motor-owned wire-relief references.

The motor parameter validator now checks that C/D radial extension does not exceed B's annular width and that the extra 0.5 mm depth remains within the front-plate envelope. Source tests now cover the two-feature count, independent angular overrides and shared motor/surround parameters.

**Assembly coupling.** The front acoustic stack now invokes the voice-coil builder alongside the motor builder and passes the motor's pole-piece OD, outer gap ID and axial gap stations into it. The voice-coil former, winding envelope and dome are grouped under the front acoustic assembly and receive the motor placement. The voice-coil builder now honours assembly parent and placement context. The front-stack test covers propagation of A's shared parameters.

**Evidence boundary.** A's topology is user-identified, but its current radial/axial dimensions remain preliminary construction seeds from the existing image-derived registration work. B's depth and C/D's count/depth are user-supplied by-eye placeholders. B's radii, C/D width, radial extension and angles remain preliminary. The calculated 0.2 mm radial clearances are only consequences of the current paired placeholder values. The dome's axial seating on B and whether the cardboard carrier surround is the same carrier feature remain unresolved. No physical dimensions have been inferred from image proportions.

**Validation boundary.** The source-level changes and tests are committed, but tests have not been executed in this session. The motor Boolean, the two C/D intersections, carrier-surround continuity, A-gap clearance shape, FreeCAD recompute/shape validity and save/reopen behaviour remain to be inspected in FreeCAD 1.1.3. In particular, the C/D angles are explicitly provisional and should be adjusted after visual comparison in the assembled front view.


### Follow-up correction: shared fit defaults

The FreeCAD-independent `VoiceCoilGapFit.DEFAULT_FIT` defaults previously retained the superseded 15.0/15.4/15.8/16.6/17.2 mm set even though the motor builder and assembly context used the 13.3/13.7/14.1/15.8/16.2 mm set. This fallback inconsistency is now corrected. The default fit contract and its test now both expect 0.2 mm inner and 0.2 mm outer radial clearance, with 2.5 mm axial overlap. This ensures standalone voice-coil construction and direct interface tests use the same preliminary pair as the motor builder; it does not promote those values to measured dimensions.


## C/D semicircular relief geometry and A-centred angular datum — 2026-12-12

The user clarified the plan geometry and angular definition of C and D:

- C and D are semicircular features, not rectangular/radial slots.
- For each semicircle, the farthest tangent point from the centre of magnetic gap A defines its angular position.
- That radial direction is referenced on the circumference of A.

The motor builder now creates each relief as an outward-facing half-disc. Its farthest radial point is placed at the outer circumference of locating recess B. The angular parameter is the direction from A's centre through that farthest point. The builder projects that direction onto A's outer circumference and returns the resulting XY tangent/reference points as `lead_relief_tangent_points_on_A`. Thus the angular datum is no longer an arbitrary rectangle orientation: it is explicitly the A-centred ray through the farthest tangent point of the semicircular feature.

The semicircle diameter is tied to the existing 1.0 mm provisional relief width, giving a 0.5 mm radius construction seed. This radius is derived from the placeholder width, not measured. The two angles remain independently parameterized (currently 281° and 101°) and remain unregistered construction placeholders. No symmetry or diametric opposition is asserted. The 0.5 mm additional depth from B's floor remains the user's provisional value.

The motor front-plate cuts and the cardboard carrier-surround through-cuts now use the same semicircular profile helper and shared motor parameters. The carrier-surround builder returns the same projected tangent references on A. The former rectangular-slot radial-extension parameter has been removed from the builder.

Source tests now verify that the semicircle radius is half the provisional width and that both projected tangent points lie on A's outer circumference. These tests have not been executed in this session. The FreeCAD Part arc/wire/face construction, Boolean validity, orientation and actual C/D-to-B intersection still require execution and visual inspection in FreeCAD 1.1.3. The exact semicircle radius, angles and width remain provisional until physical measurement or better registered imagery.


### Visible angular datum objects

The two projected C/D tangent references are now also created as a dedicated FreeCAD feature, `MotorCDTangentDatumPoints`, containing two Part vertex references on A's outer circumference in the motor-local front datum plane. This makes the angular construction inspectable in the document rather than exposing the coordinates only through the Python builder return value. The reference object is grouped with the motor component and records its meaning in metadata. The point placement and visibility still require inspection in FreeCAD 1.1.3.
