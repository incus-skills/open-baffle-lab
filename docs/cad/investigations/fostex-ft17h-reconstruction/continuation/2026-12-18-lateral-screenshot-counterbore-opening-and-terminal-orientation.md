# 2026-12-18 — Lateral screenshot counterbore opening and terminal orientation

## User-provided regression evidence

The user supplied two current FreeCAD lateral screenshots in Library / fostex_FT17H / screenshots:

- `fostex_ft17h_lateral_fix-counter-bore_1.jpg`
- `fostex_ft17h_lateral_fix-counter-bore_2.jpg`

The reported defects are (1) the motor-fixing head counterbores are not visibly open through the sloped conical section and the head/cover stack interferes, and (2) the terminal-carrier PCB and its front-case cutout still appear 90 degrees out of the intended orientation.

The screenshots are the visual regression references. The prior headless report's nominal screw/cone and screw/cover checks must not be treated as sufficient evidence of visible counterbore opening if the actual local assembly still shows the defect.

## Ingress and operational reference

Read the repository `AGENTS.md`, mandatory agent-handoff skill, project state, relevant progress/continuation records, fastener and provisional-parameter policies, current component builders and headless assembly smoke test. Loaded the exact preferred Skillselion skill `skill:github/awesome-copilot#freecad-scripts` and read `references/geometry-and-shapes.md`. The pinned target remains Debian Testing / FreeCAD 1.1.3.

## Counterbore defect and source correction

The flange builder's prior counterbore cutter extended only across the candidate head-height interval. Because the host is a sloped conical surface and the screw axis is parallel to motor Z, this cutter was buried beneath the cone over part of the head aperture and did not open visibly through the full sloped surface.

Updated `ft17h.components.mounting_flange.motor_screw_seat_datum()` to calculate:

- the innermost and outermost radial stations across the full counterbore diameter;
- the corresponding minimum and maximum cone-surface Z stations;
- a cutter opening station 0.1 mm outward of the lowest cone-surface station (boolean-opening allowance only);
- the existing head bearing/floor datum at the outermost cone-surface station plus the candidate head depth.

The flange-owned PartDesign counterbore pocket now starts at the head floor and extends outward far enough to break through the entire sloped cone aperture. Its cylindrical axis remains parallel to motor Z. The existing smaller coaxial shank-clearance passage remains a separate feature; the motor builder continues to own blind threaded-pilot representations. Screw centres and phase-plug orientation are unchanged.

The 0.1 mm cutter extension is a CAD boolean-opening allowance, not a physical clearance or manufacturing tolerance. Candidate head/recess dimensions remain provisional. The assembled head/cover fit must still be confirmed by the exact-head BRep checks and the user's local visual inspection.

## Terminal carrier and case cutout

At this branch head, the source already sets the case-owned cutout azimuth to +90 degrees from the former -Y wall to the +X wall. The PCB's combined local carrier/case rotation is 270 degrees (180-degree user-confirmed carrier orientation plus 90-degree case azimuth), which places the PCB's 29.2 mm width axis tangentially along Y and its 8 mm depth axis radially along X. The existing headless smoke test checks the +X entry edge, board bounds, central notch location, and shared case/PCB placement; the pure-Python interface test checks the transform.

The new regression test makes the tangent/radial PCB axes explicit. Do not add another blind 90-degree rotation on top of this established transform: the current screenshots indicate the generated/local assembly is not reflecting the source contract, but the exact screenshot orientation has not been independently re-established in this session. Rebuild the assembly from the current branch macro and inspect the updated output. If the local model still disagrees, compare its saved object placements and BRep bounds against the explicit +X opening / Y-tangent / X-radial contract before changing the angle sign or adding another rotation. Do not rotate only the PCB or only the cutout.

## Changed files

- `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/components/mounting_flange.py`: extend the axial counterbore pocket through the complete sloped cone aperture.
- `docs/cad/drivers/fostex-ft17h/freecad/tests/test_fastener_reference.py`: assert inner/outer cone stations and full counterbore cutter reach.
- `docs/cad/drivers/fostex-ft17h/freecad/tests/test_terminal_pcb_interface.py`: assert PCB tangent/radial axes under the shared 90-degree case rotation.

A temporary attempted change to rotate the retaining-screw centre reference by the combined angle was reverted because a point located at the rotation centre is invariant; it was not a meaningful geometry correction.

## Validation status and next action

The branch head at the time of this record is expected to be refreshed after this documentation commit. A Debian Testing / FreeCAD 1.1.3 exact-head workflow must complete. Inspect the job logs and JSON report, especially:

- counterbore/head cavity opens through the conical BRep over the full aperture;
- screw/flange common volume is zero;
- screw/aluminium-cover common volume is zero;
- shank passes through the cone and cover clearance passages into the motor pilot;
- PCB bounds are 8 mm along X and 29.2 mm along Y, entry edge at +X;
- case cutout, PCB, terminal contacts, rivets and notch all remain registered;
- save/reopen and assembled/exploded persistence remain passing.

Do not claim local GUI inspection. The user should rerun `build_ft17h_driver_assembly.FCMacro` after pulling the exact validated head to confirm the visible lateral counterbores and PCB/cutout orientation. PR #64 remains open, draft and unmerged.

## Exact-head validation result

- Branch head: `5a99b272fc8abb2878ca2ba177fe7316fe739f08`.
- Workflow: [Debian Testing / FreeCAD 1.1.3 run 50325189198](https://github.com/incus-skills/open-baffle-lab/actions/runs/50325189198).
- Result: completed successfully; pure-Python suite reported 72 passed and 2 subtests passed. Motor, aluminium-cover, horn/phase-plug and top-level assembly smoke stages all passed. The cover-interface diagnostic also passed.
- Artifact: `freecad-1.1.3-motor-validation`, artifact ID `17237654504`; includes the assembled and exploded FCStd files and JSON validation reports.
- Full assembly report: `validation=passed`, `save_reopen=passed`, 26 persisted objects, 23 solid-bearing objects, 20 exploded moves.
- Concealed screws: three valid separate solids at the unchanged 24.7 mm / 0° registration; report records the axial head seats, rearward +Z shanks and successful screw/host plus screw/cover BRep intersection checks.
- Terminal interface: `pcb_case_opening_brep_clearance=true`, `pcb_case_placement_match=true`, `pcb_centre_matches_case_opening=true`; the carrier's X extent is 8.0 mm and Y extent is 29.2 mm, with its entry edge registered at +X. This confirms the existing shared +90° case azimuth in the generated headless assembly.
- The local screenshot defect is therefore addressed in the source and the exact-head generated assembly. Local GUI inspection remains outstanding; the user should pull this exact head and rerun `build_ft17h_driver_assembly.FCMacro`. If the local file still differs, first verify it is the newly regenerated document rather than an older FCStd, then compare its case/PCB placements and BRep bounds to the artifact report.

No physical fastener identity, thread strength, material engagement, dimensional conformance or real-hardware fit is established by this CAD validation. PR #64 remains open, draft and unmerged.


## Subsequent local visual correction — terminal interface is 180° opposite

After regenerating the assembly, the user identified that the terminal-carrier PCB and its case cut-out were still 180° wrong in relation to the phase-plug radial arms / concealed motor-fixing screws. This supersedes the earlier +90° / +X-wall placement recorded above; that earlier change was source- and headless-test-correct but did not match the latest visual registration.

The paired case-owned azimuth is therefore changed from 90° to 270° about +Z. The opening moves from +X to -X, and the PCB, notch, contacts, rivets and retaining reference continue to consume the same case-owned placement/azimuth. The PCB local 180° carrier rotation remains unchanged. The combined transform is 450° (equivalent to 90°): PCB depth is radial toward -X, width is tangential along +Y, and the 8.0 × 29.2 mm local bounding extents remain on X × Y respectively. The board centre is now (-26, 0, 16.5) mm in case-local coordinates, with the entry edge at X=-30 mm. The slot dimensions and rear-datum centreline are unchanged.

The phase-plug arms, three hidden motor-screw centres/orientations, motor, flange counterbores and aluminium cover are not rotated or otherwise changed. Existing screw/arm registration assertions remain in place. The new terminal tests explicitly require the 270° azimuth, -X opening, -X radial PCB depth axis, +Y tangential width axis, and the 180° difference from the former +X registration. The full assembly smoke now derives the board centre and entry edge from the azimuth vector rather than hard-coding the +X case.

The preferred FreeCAD Scripts skill was reloaded through Skillselion MCP (skill:github/awesome-copilot#freecad-scripts); references/geometry-and-shapes.md was consulted. This is a coordinate/parameter correction, not a new FreeCAD API operation. Exact-head Debian Testing / FreeCAD 1.1.3 validation is required after the source commit. Local visual confirmation remains user evidence; no new local GUI inspection is claimed by this repository update.


## Photographic terminal registration and independent motor-face receiver — 2026-12-18

The user identified two Library photographs as the governing evidence: `fostex_ft17h-terminals.jpg` shows the carrier outline and its central retaining screw; `fostex_ft17h-bare-drive-with-phase-plug.jpg` shows the assembled carrier at the lower (-Y) side of the motor front face. This direct visual evidence supersedes both earlier generated +X and -X wall registrations. The case-owned terminal azimuth is returned to 0°: opening centre (0, -30) mm, PCB centre (0, -26, 16.5) mm, long 29.2 mm board axis horizontal X, 8 mm depth along Y, and entry notch on the lower (-Y) edge. The local 180° carrier rotation remains unchanged. This corrects the prior incorrect claim that the PCB width was along Y and its depth along X.

The small central PCB retaining screw is a distinct fourth fastener, not one of the three concealed motor-to-front-case fixing screws registered to the phase-plug radial arms. The terminal PCB builder already exposes its centre as `TerminalCarrierRetainingScrewReference`; the motor builder now receives that same point transformed from the case placement into motor-local coordinates and cuts a separate blind threaded pilot in `MotorFrontPlate`. The receiver is independent of the three existing M2.5-candidate pilots and remains owned by the motor front face. Pilot minor diameter (2.05 mm) and engagement (2.0 mm) are explicitly provisional construction candidates; the photograph does not establish screw standard, diameter or engagement. The centre position is derived from the paired carrier reference, not separately dimensioned from the low-resolution image.

Tests now assert the lower-wall azimuth, PCB width/depth axes, entry notch, horizontal rivet pair, separate downward-Z side-elevation tab projection, and exact coincidence between the PCB retaining-screw reference and its distinct motor-front receiver. The board's in-plane terminal-tab depth remains a projection assumption rather than a claimed radial extension. The three concealed motor-fixing screw pattern and phase-plug orientation are not changed. Exact-head Debian Testing / FreeCAD 1.1.3 validation is required; previous exact-head run for commit `2da2f7c` failed the assembly smoke because its +X-edge notch expectation was inconsistent with the actual -X placement. No pass is claimed for that commit.
