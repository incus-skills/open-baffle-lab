# 2026-12-17 — FT17H investigation-state reconciliation

## Scope and branch state

This is a documentation reconciliation on `investigation/ft17h-modular-assembly`, PR #64. It updates the current-state entry points that still described the early flange-only stage or stated that FreeCAD execution had not occurred. It does not change component builders, parameters, tests, workflow configuration or geometry.

- PR #64 was open/draft at branch head `71960c8eb82d444facf4183bcc5df768bf8f671b` before this documentation increment.
- Validated CAD source head: `4e269ba5aa9cda0b6ed27223a190e4face0f21dd`, exact-head Debian push run #49977425809 passed.
- Validated documentation head: `4d099225356647f7ce669f509d1c5ec6e828ecac`, exact-head Debian PR run #49979722095 passed all 15 steps. Subsequent changes before this increment were continuation/index documentation only.
- Runtime: Debian Testing-derived pinned image, FreeCAD `1.1.3+dfsg-3`; Devuan Freia remains optional/manual only.

## Reconciliations

1. `INVESTIGATION-STATE.md` now describes the current modular-builder/top-level-assembly stage and records the current CI evidence, governing 49.5 mm axial datum, 0.1 mm calculated projection, remaining cover-interface uncertainty and separate local GUI gate. The original flange-only macro is retained as historical development, not the next action.
2. `aluminium-cover-section.md` no longer says the modular cover builder has not been executed. It distinguishes hosted BRep/save-reopen validation from local GUI inspection, drawing correspondence and physical conformance.
3. `freecad/assembly/README.md` and `freecad/assembly/component-inventory.md` now identify the earlier motor/relief FreeCAD-validation-pending statements as superseded by later pinned-runtime smoke validation, while preserving provisional parameter and physical-fit boundaries.
4. This record is indexed in the continuation directory.

## Current engineering boundary

- The complete-driver and motor/phase-plug exploded presentations have passed headless placement, object-inventory, BRep-volume, detail-switching and assembled/exploded persistence checks.
- The 49.5 mm horn-mouth-to-rear-case surface distance is the governing axial relation; the calculated cover-rear-reference projection is 0.1 mm. The former 1.0 mm value is superseded history.
- The separate aluminium annulus is supported by teardown-photo evidence, but its underside section, seat, attachment method and physical wall thickness remain unknown. The 0.5 mm return is a provisional model parameter only.
- Local interactive FreeCAD GUI/Neko inspection remains unperformed. No local document was opened or visually inspected in this increment.
- No CAD source, workflow, geometry, physical-measurement claim or evidence classification was changed.

## Next action

Perform the local interactive exploded-view inspection when the user's FreeCAD/Neko environment is available. In parallel, obtain edge-on/underside or physical section evidence for the cover before changing its production builder. No further CI runtime migration or Devuan dispatch is needed for the default validation path.
