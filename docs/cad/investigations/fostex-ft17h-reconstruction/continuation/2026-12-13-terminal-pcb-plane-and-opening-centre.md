# 2026-12-13 — Terminal PCB plane and case-opening centre correction

## User correction and retained datum

The user clarified that the front-case opening is correct and must not be moved. The earlier PCB placeholder had the wrong orientation and size. The opening centre was originally measured from the back of the driver case.

Retained case-owned opening parameters:
- width: 29.6 mm, user-confirmed;
- height: 5.3 mm, user-confirmed;
- centreline: 22.0 mm from the rear datum, user-confirmed;
- local centre: X=0, Y=-30.0 mm, Z=16.5 mm, calculated from the case radius and rear-depth datum;
- lower (-Y) face orientation: image-based.

No front-case cutout geometry, dimensions or placement were changed.

## Reference image and construction interpretation

Re-inspected the Library image `fostex_ft17h-bare-drive-with-phase-plug.jpg` (356 × 348 px). It shows the purple terminal carrier at the lower edge of the drive, with the board face parallel to the motor front plate. The image establishes topology/orientation and a qualitative footprint, not a calibrated physical size.

The earlier plate was built in the XZ plane, with its 4.9 mm outline dimension incorrectly taken from the case opening height. The corrected board lies in the motor-front XY plane, normal +Z, and its centre is coincident with the case-opening centre in the case-local datum. The motor front plate is now placed on that same global XY plane, derived from the case placement plus the opening's rear-datum-derived local Z centre. This is an image-observed coplanarity relationship and remains provisional pending local inspection.

Current editable construction parameters:
- X width: 29.2 mm, derived from the user-confirmed 29.6 mm opening width less a preliminary 0.2 mm allowance on each X edge;
- Y depth: 8.0 mm, provisional/image-derived from an approximate 0.27 depth-to-width ratio of the visible purple carrier footprint, scaled to the opening-constrained 29.2 mm width;
- Z thickness: 1.0 mm, provisional placeholder because the photograph does not establish laminate thickness.

The 8.0 mm depth is a construction seed, not a measurement. Its image-space edge picks and perspective remain uncertain; replace it when a physical dimension or calibrated view becomes available. The 0.2 mm edge allowance applies only to X width. It is no longer used to derive the Y depth from the opening height.

With the motor front plane registered to the PCB plane, the dome's horn-facing apex is at global Z=15.0 mm under the current 4.5 mm provisional dome-cap height. The throat-relative phase-plug carrier's backmost axial plane is at global Z=13.128 mm under the current defaults, leaving a derived 1.872 mm axial separation. This makes the phase plug forward of the dome apex in the current parameterised projection; it is not a physical clearance measurement. The previous motor-front placement derived from the phase-plug carrier top is superseded. The carrier's physical retention to the case or another support remains unresolved.

## Source and test changes

Updated:
- `python/ft17h/components/terminal_pcb.py`: constructs an XY plate centred at the case-opening centre; records plane, normal, centre, independent image-derived depth and placeholder thickness.
- `python/ft17h/assembly/front_case_terminal.py`: exposes width/depth/thickness using the corrected axis names.
- `tests/test_terminal_pcb_interface.py`: verifies the case-owned centre/width, independent image-derived depth and thickness constraints.
- `tests/test_front_case_terminal_assembly.py`: verifies the corrected outline contract.
- `tests/headless_driver_assembly_smoke.py`: checks PCB X/Y/Z bounds, opening-centre alignment, case-wall BRep clearance and persisted assembly.

Updated the component inventory, FreeCAD README and component-assembly reconstruction record. The continuation index links this trace.

## Validation boundary

Before this change, the exact prior branch head `6e946bee15ac42dbcbaaa9bf019eb4e5b6828317` passed pinned Devuan Freia / FreeCAD `1.1.3+dfsg-3` run [#49153491613](https://github.com/incus-skills/open-baffle-lab/actions/runs/49153491613), artifact [16693240310](https://github.com/incus-skills/open-baffle-lab/actions/runs/49153491613/artifacts/16693240310). That run validates only the prior source. The new orientation and bounding-box assertions require a new run on the new commit.

No local FreeCAD/Neka session was available to this agent. The user's earlier report that the assembly macro executes locally remains separate from this PCB correction. No local GUI inspection, physical seating, electrical terminal detail or lead routing is claimed.

## Remaining boundaries

- The PCB's 8.0 mm Y depth and 1.0 mm Z thickness remain provisional.
- Terminal blocks, contact/pad geometry, screw/fastener details, solder joints and coil-lead routing remain unmodelled.
- Phase-plug/dome axial separation is now checked from the throat-relative phase-plug envelope and the dome apex. Carrier retention to the case or another support remains unresolved.
- The case opening remains fixed at the user-confirmed rear-datum position.

## Next bounded action

Run the pure-Python PCB/front-acoustic-stack tests and the pinned FreeCAD 1.1.3 top-level assembly smoke test on the new branch head. Inspect the generated FCStd/JSON report, then ask the user to inspect the PCB/motor-front coplanarity, phase-plug/dome separation and unresolved carrier retention in the local FreeCAD document before any further dimension promotion.
