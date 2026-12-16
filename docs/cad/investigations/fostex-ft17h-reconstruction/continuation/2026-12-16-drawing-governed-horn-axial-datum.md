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

The initial exact-head PR workflow run #49896210416 on commit `e95479589742090afec26ad32da932cd3df2bee4` failed before checkout or FreeCAD installation: the runner could not pull the pinned Devuan Freia container image (`authentication required`). All CAD test steps were skipped; this is an infrastructure failure, not a model/test failure. A rerun was requested, but it must not be treated as validation of the subsequently corrected report source.

Static inspection then found that the internal validation metric keys had been renamed but the JSON serialization dictionary still referenced the old keys. The serializer now exports the explicitly superseded historical 1.0 mm field, the historical 0.9 mm difference, and the active drawing-distance residual under their new names. The report now records the dimension endpoint identity as `horn_mouth`; the superseded discrepancy is not presented as an unresolved active conflict. Correction commit: `2175a009fdb3f370513a3a8d55c4aacc921e175c`.

Current PR head is `2175a009fdb3f370513a3a8d55c4aacc921e175c`. Exact-head FreeCAD 1.1.3 CI has not yet appeared for this corrected head; no pass is claimed. Next: inspect the new exact-head run, then its JSON/FCStd artifact. Verify actual horn-mouth-to-rear-case distance 49.5 mm and cover-rear-face projection 0.1 mm while all existing geometry, assembly identity, exploded-view and save/reopen checks remain green.

No Neko MCP / FreeCAD RPC tool is available in this session. No local GUI inspection or physical conformance is claimed.

## Remaining distinctions

- 49.5 mm is the governing drawing-defined distance by explicit operator decision.
- 0.1 mm is the calculated projection implied by that dimension and the established axial datums.
- 1.0 mm is the superseded historical user-confirmed value; the 0.9 mm difference is retained as decision history, not as a live model conflict.
- The horn meridian remains an idealised tractrix first approximation; this axial datum decision does not validate the acoustic profile or physical fit.
