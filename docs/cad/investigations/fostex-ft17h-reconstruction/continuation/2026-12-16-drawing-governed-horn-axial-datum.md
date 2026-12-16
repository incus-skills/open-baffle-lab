# 2026-12-16 — Drawing-governed horn axial datum

## Operator decision

The operator explicitly confirmed that the drawing-defined **49.5 mm horn-mouth-to-rear-case distance governs**. The resulting horn-mouth projection beyond the established aluminium-cover rear reference face is approximately **0.1 mm**.

This supersedes the former 1.0 mm user-confirmed projection as an active geometric constraint. The historical value and its 0.9 mm discrepancy remain part of the evidence lineage; they are not averaged, blended, or retained as a second active constraint.

## Parameter and assembly changes

- `front_case.horn_protrusion_from_cover`: changed from 1.0 mm / `user_confirmed` to 0.1 mm / `calculated`.
- Provenance now identifies the drawing-defined 49.5 mm horn-mouth-to-rear-case distance and established cover/rear-case datums as the derivation basis.
- The top-level assembly comment now states that the drawing dimension governs and that the 0.1 mm projection is calculated.
- The assembly continues to derive the horn station from the cover rear face minus the selected projection; no rear-case datum, cover geometry, horn meridian, throat geometry, or component ownership was changed.
- The former 1.0 mm value is retained in the validation report under an explicitly superseded/historical name. The report now distinguishes the active drawing-distance residual from the historical 0.9 mm discrepancy.

## Changed source files

- `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/components/front_case.py`
- `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/assembly/driver.py`
- `docs/cad/drivers/fostex-ft17h/freecad/tests/headless_driver_assembly_smoke.py`

Commits:
- Parameter/provenance: `891aa2e53cc840324246f5d5bf2951dd917d0f9c`
- Assembly placement rationale: `45093d1727d8fbded091ff99a15b8f565162450b`
- Headless smoke expectations/report semantics: `da8a5651c4e7dc55633c719c10d89ef373f389eb`

## Validation boundary

The source and test changes are committed. Exact-head FreeCAD 1.1.3 CI has not yet been observed for this new head; no pass is claimed. The next action is to run/inspect exact-head CI, inspect the resulting JSON/FCStd artifact, and verify that the actual horn-mouth-to-rear-case distance is 49.5 mm and cover-rear-face projection is 0.1 mm while all existing geometry, assembly identity, exploded-view and save/reopen checks remain green.

No Neko MCP / FreeCAD RPC tool is available in this session. No local GUI inspection or physical conformance is claimed.

## Remaining distinctions

- 49.5 mm is the governing drawing-defined distance by explicit operator decision.
- 0.1 mm is the calculated projection implied by that dimension and the established axial datums.
- 1.0 mm is the superseded historical user-confirmed value; the 0.9 mm difference is retained as decision history, not as a live model conflict.
- The horn meridian remains an idealised tractrix first approximation; this axial datum decision does not validate the acoustic profile or physical fit.
