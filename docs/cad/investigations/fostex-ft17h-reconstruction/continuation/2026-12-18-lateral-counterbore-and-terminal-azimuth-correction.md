# 2026-12-18 — Lateral counterbore and terminal azimuth correction

## New visual evidence

The user supplied two current-assembly screenshots from Library:

- `screenshots/fostex_ft17h_lateral_fix-counter-bore_1.jpg`
- `screenshots/fostex_ft17h_lateral_fix-counter-bore_2.jpg`

The lateral view shows that the previous nominal head-seat feature did not produce a fully recessed screw head in the assembled cone/cover relationship. The front view also shows that the terminal carrier and case opening remain at the previous azimuth. The user explicitly instructed that the PCB and its case cutout both be rotated 90 degrees.

These screenshots are visual regression evidence for the current CAD state. They do not supply calibrated dimensions for the screw head, counterbore or PCB outline.

## Geometric diagnosis and source correction

### Motor fixing screws

The former pocket used the cone surface Z station at the screw centreline as the flat head datum. This is insufficient because the cone is sloped and the screw axis is parallel to the motor axis. Across a flat head diameter, the conical surface changes axial station; the centreline datum therefore leaves part of the head proud of the mating envelope.

The flange builder now owns one shared datum calculation, `motor_screw_seat_datum()`:

- It derives the highest cone-surface station at the outer edge across the candidate counterbore radius, at radial station `fixing_pattern_radius + counterbore_diameter / 2`.
- The flat head outer face is placed at that station.
- The head counterbore remains a cylindrical axial pocket parallel to motor Z, not a countersink normal to the cone.
- A second, coaxial axial clearance passage is cut through the remainder of the integral conical transition. This was missing from the previous implementation; without it the rearward screw shank would intersect the cone after leaving the head counterbore.
- The separate aluminium cover now has three Ø2.7 mm axial shank-clearance holes through its 0.5 mm top land. The head remains behind the cover underside; the shank passes through these cover holes and the cone clearance passages to the motor.
- The motor front plate remains the owner of blind threaded-pilot representations. The assembly composition layer uses the flange-owned seat datum and motor placement to derive installed under-head length.

The present candidate inputs remain provisional: Ø4.7 mm head, Ø4.9 mm counterbore, 1.8 mm head/recess depth, Ø2.7 mm cone and cover shank-clearance passages, Ø2.05 mm motor pilot and 2.5 mm candidate engagement. With the current cover placement and 0.5 mm top-land profile, the derived head-to-cover underside clearance is approximately 0.315 mm; this is a geometric candidate, not a physical tolerance. No physical thread or screw identity is promoted.

At the current provisional geometry the derived values are:
- Cone centreline surface station at screw radius 24.7 mm: approximately -4.9787 mm.
- Head outer-face seat datum using the candidate 4.9 mm counterbore diameter: approximately -3.4149 mm.
- Installed under-head length at the current motor-front datum: approximately 14.9149 mm.

These are calculations from provisional geometry, not measured dimensions.

### Terminal carrier and case opening

The case builder now owns a `terminal_cutout_azimuth_deg` parameter. The user-directed +90° rotation from the former lower (-Y) wall places the opening on the +X wall in the established +X-right / +Y-up frame. The case slot cutter is rotated about the driver axis; the PCB builder consumes the same opening azimuth and applies it to the board outline, tabs, rivets and retaining-screw reference.

The previous 180° local carrier orientation remains intact so the tabs still point outward. The combined in-plane transform is now 270° (180° local carrier orientation plus the shared +90° case azimuth). This is a paired interface transform; the PCB and opening are not independently repositioned.

## Source and test changes

- `components/mounting_flange.py`: shared seat-datum calculation; axial head counterbores; new shank-clearance passages through the cone; final Body feature is the clearance-pocket result.
- `assembly/driver.py`: consumes the flange-owned datum for screw placement and derived under-head length; reports the paired terminal azimuth.
- `components/front_case.py`: case-owned 90° terminal opening azimuth and rotated slot cutter.
- `components/terminal_pcb.py`: shared azimuth applied to the board, tabs, rivets and retaining-screw reference while preserving the local 180° tab orientation.
- Tests: terminal opening/PCB registration, cone-seat datum, derived screw length, and the full headless assembly smoke's screw/host, screw/cover BRep intersections and rotated PCB bounds.

The FreeCAD Scripts skill was loaded through Skillselion MCP using `skill:github/awesome-copilot#freecad-scripts`; the bundled `references/geometry-and-shapes.md` and `references/scripting-fundamentals.md` were consulted. The pinned project runtime remains Debian Testing / FreeCAD 1.1.3+dfsg-3.

## Validation boundary and resume point

The source edits and test definitions are committed on `investigation/ft17h-modular-assembly`. The latest exact branch head and corresponding push workflow must be checked before claiming execution success. The headless smoke now fails if the screw solids intersect either the flange/cone host or the separate aluminium cover, verifies the cover's three shank-clearance holes, and checks the PCB/case 90° azimuth and transformed bounds. This is geometric BRep validation only; it does not establish physical fit, original fastener identity, thread suitability or physical PCB dimensions.

No local GUI/Neko session was available or inspected. PR #64 remains open, draft and unmerged. Do not merge. Next action: inspect exact-head Debian Testing / FreeCAD 1.1.3 CI logs and the generated assembly report; correct any real geometry failures without weakening the assertions. Then the user can rerun the assembly macro and visually confirm the corrected side and front views.
