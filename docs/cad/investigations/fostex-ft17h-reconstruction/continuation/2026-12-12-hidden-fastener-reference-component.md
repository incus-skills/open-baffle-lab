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
