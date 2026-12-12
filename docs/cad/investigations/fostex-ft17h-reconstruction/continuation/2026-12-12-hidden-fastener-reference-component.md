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
