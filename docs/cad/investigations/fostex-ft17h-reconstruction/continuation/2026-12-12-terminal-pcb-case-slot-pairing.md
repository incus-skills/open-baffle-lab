# 2026-12-12 — Terminal PCB and front-case cutout pairing

## Working position

Continue the FT17H component-builder restructure on `investigation/ft17h-modular-assembly` and PR #64. Component builders remain the authoritative geometry sources; assembly helpers own composition and placement. Preliminary values are valid construction inputs but must remain visibly distinct from measured or user-confirmed evidence.

The immediate task is the terminal carrier PCB, previously represented only by the integrated macro's `TerminalBoardPlaceholder`. The front case already owns a user-confirmed cutout of 29.6 × 5.3 mm, horizontally centred, with centreline 22.0 mm from the rear datum. The earlier 19.3 mm value is superseded. The lower (-Y) orientation is still photo-based.

## Evidence inspected

Loaded the Skillselion `freecad-scripts` skill (`skill:github/awesome-copilot#freecad-scripts`) for FreeCAD Python API patterns. Its relevant guidance confirms the use of `FreeCAD`, `Part`, document objects, placements, recompute and BRep topology inspection. It does not provide physical dimensions or override the repository's builder contract.

Inspected the Library image `fostex_ft17h-bare-drive-without-phase-plug.jpg`. It shows the distinct purple carrier-board topology beneath the drive and its relationship to the terminal carrier. It does not calibrate board dimensions, laminate thickness, terminal positions, pads, solder joints or the electrical route.

Inspected the current `front_case.py`, which already owns the 29.6 × 5.3 mm case opening and derives its local axial centre from the 22 mm rear-datum relationship.

## Changes made

1. Added `front_case.terminal_cutout_interface()` as a public read-only interface resolver. It returns the opening dimensions and centre in front-case local coordinates; it does not alter case geometry.
2. Added `components/terminal_pcb.py`. The PCB outline is derived from the case-owned opening with a separately editable 0.2 mm preliminary edge clearance on each side. The current carrier plate is therefore 29.2 × 4.9 mm. Board thickness is a preliminary 1.0 mm. The carrier is a separate `Part::Feature` with stable identity `TerminalCarrierPCB`.
3. The PCB is constructed in the front-case local frame. Its plate spans the shell-wall direction and is centred on the case-owned opening. The paired assembly helper applies the same placement to the PCB and front case.
4. Added `assembly/front_case_terminal.py` and `build_ft17h_front_case_terminal_interface.FCMacro` to compose the case and PCB without duplicating geometry.
5. Added the independently executable `build_ft17h_terminal_pcb_component.FCMacro`.
6. Registered the new builder, exported it from `ft17h.components`, and added the named `front_case_terminal_cutout` interface.
7. Added source-level tests for opening-to-board parameter propagation, edge-clearance validity, the case-owned centre datum, and shared assembly placement.
8. Updated the component inventory, assembly README, FreeCAD README, and this continuation trace.

## Parameter/evidence state

| Parameter | Current value | Status | Basis |
|---|---:|---|---|
| Case opening width | 29.6 mm | user_confirmed | User-specified |
| Case opening height | 5.3 mm | user_confirmed | User-specified |
| Opening centreline from rear | 22.0 mm | user_confirmed | User correction; supersedes 19.3 mm |
| Opening horizontal position | centred | user_confirmed | User-specified |
| Opening face/orientation | lower (-Y) | preliminary | Photograph-based |
| PCB edge clearance | 0.2 mm per edge | preliminary | Editable fit allowance, not measured |
| PCB outline | 29.2 × 4.9 mm | derived from preliminary input | Opening minus twice edge clearance |
| PCB thickness | 1.0 mm | preliminary | Visual construction placeholder |

The board is deliberately only a carrier plate. Terminal blocks, copper pads, holes, solder joints, terminal count/positions, coil-lead routing and laminate specification have not been invented.

## Validation and tooling

The FreeCAD Scripts skill was inspected. No live FreeCAD/NEKA instance was available in this session. A shallow clone attempt failed because the environment could not resolve github.com, so the Python unit tests could not be executed locally. The GitHub PR workflow query returned no Actions runs for the inspected head. Therefore no claim is made about FreeCAD execution, recompute, shape validity, contact/seating, save/reopen or repeat-run behaviour.

## Changed artefacts

- `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/components/front_case.py`
- `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/components/terminal_pcb.py`
- `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/assembly/front_case_terminal.py`
- `docs/cad/drivers/fostex-ft17h/freecad/build_ft17h_terminal_pcb_component.FCMacro`
- `docs/cad/drivers/fostex-ft17h/freecad/build_ft17h_front_case_terminal_interface.FCMacro`
- `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/component_registry.py`
- `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/interfaces.py`
- `docs/cad/drivers/fostex-ft17h/freecad/tests/test_terminal_pcb_interface.py`
- `docs/cad/drivers/fostex-ft17h/freecad/tests/test_front_case_terminal_assembly.py`
- `docs/cad/drivers/fostex-ft17h/freecad/tests/test_assembly_architecture.py`

## Next useful work

Run the standalone paired-interface macro in FreeCAD 1.1.3 and inspect the PCB's orientation, through-slot relationship, local placement and actual shell intersection. Do not promote the 0.2 mm edge allowance or 1.0 mm board thickness without evidence. Then inspect the terminal carrier's contacts and lead attachment topology in the photograph and other available views before adding terminal solids or routing. The motor-front relief-to-PCB electrical path remains a separate coupled interface to resolve.
