# 2026-12-14 — Outward terminal carrier and visible horn-mouth revision

## Working position

This increment responds to the user's direct visual review: the PCB terminals must face outward after a 180-degree rotation; the PCB needs a shaped outline and non-placeholder spade tabs; the 1 mm horn projection and 0.8 mm flat horn-mouth edge must be visible in the assembled model, not merely present in parameter records.

PR #64 remains open and draft on `investigation/ft17h-modular-assembly`. The live branch head at trace preparation is `96f9d2caf9f29b55656532e4d18c6d7d18e0564e`. Re-check it before further work.

## Ingress performed

Read the current branch versions of:
- `AGENTS.md` and `skills/agent-handoff-continuation/SKILL.md`
- `PROJECT-STATE.md`, `PROGRESS.md`
- the latest rear/terminal/horn continuation record and continuation index
- assembly README and component inventory
- terminal PCB, front case, aluminium cover, front acoustic stack and top-level driver builders
- terminal PCB, front-stack and top-level assembly tests and the headless assembly smoke test
- current PR #64 metadata/diff and live branch head.

Loaded the repository-pinned Skillselion skill `skill:github/awesome-copilot#freecad-scripts`, including its geometry/shapes and parametric-objects references. The skill was treated as API guidance only; repository builders, policies and the pinned FreeCAD 1.1.3 runtime remain authoritative.

Inspected Library references `fostex_FT17H.png` and `fostex_ft17h-terminals.jpg`. The latter is a low-resolution photograph; it provides qualitative carrier/terminal topology only, not calibrated PCB dimensions. The drawing's side elevation provides the two terminal positions and 45-degree side bend; the user has supplied the 3 mm tab width, 4 mm attachment width and 35-degree top splay.

No local FreeCAD/Neko RPC tool is available in this session. No local GUI inspection or interactive build is claimed.

## Changes made

### Terminal PCB builder

`docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/components/terminal_pcb.py`

- Added a rounded carrier outline using a 1.0 mm corner-radius construction seed. This is a provisional silhouette interpretation of the low-resolution terminal photograph; the radius, board depth (8.0 mm) and laminate thickness (1.0 mm) remain provisional.
- Added the user-directed 180-degree in-plane carrier rotation about the board centre. The PCB, both tabs, both rivets and the retaining-screw centre reference are transformed together; the case-owned opening and shared assembly placement are not changed.
- Replaced rectangular blade envelopes with a recognisable male flat quick-connect spade-tab profile: 4 mm attachment land, tapered shoulder to a 3 mm blade, clipped tip and separate rivet. The 3 mm blade width, 4 mm attachment width, 45-degree side bend and 35-degree top splay remain user-confirmed. Sheet gauge, shoulder/tip details, rivet dimensions and mating receptacle fit remain provisional/unresolved.
- Kept the 4.2 mm parameter as vertical projection; developed blade length is derived for the 45-degree bend.
- Added parameter/evidence properties for carrier outline and orientation.

The rounded outline and tab contour are provisional geometric representations, not claims of exact manufactured profiles.

### Assembly horn placement

`docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/assembly/driver.py`

- The top-level assembly now derives the horn-mouth plane from the actual aluminium-cover rear face and the user-confirmed 1.0 mm protrusion.
- This moves the horn mouth from the former drawing-derived `Z=-8.0 mm` station to `Z=-8.9 mm` with the current cover placement/height.
- The front case and rear housing builders are not moved or redrawn. The cover remains on its existing placement.
- The horn passage builder still owns the horn geometry; the assembly owns the cross-component placement relationship.

### Horn mouth land

`components/front_case.py` already generated a radial 0.8 mm mouth land in its meridian, but the land was masked by the cover in the assembled state. The cover-relative horn placement now exposes it beyond the cover. The headless smoke test now inspects the actual horn BRep for a planar annular face of the expected area, rather than only checking the meridian point coordinates.

### Tests and records

- Pure-Python terminal tests now cover the 180-degree carrier rotation and outward tab direction.
- Top-level driver composition tests now check the horn mouth is placed 1.0 mm beyond the cover rear face.
- Headless FreeCAD smoke checks now validate the rounded PCB shape, outward terminal projection, male spade-tab identity, actual planar annular BRep face and 1.0 mm cover-relative horn projection.
- Assembly README and component inventory updated.

## Axial datum conflict retained

With the current unchanged rear-case end station, the horn mouth moving from `Z=-8.0` to `Z=-8.9 mm` changes the assembled horn-mouth-to-rear-case distance from 49.5 mm to 50.4 mm. The user-confirmed 1.0 mm protrusion is now made visible, but this no longer satisfies the drawing-stated 49.5 mm relationship; the 0.9 mm discrepancy is explicitly reported by the smoke-test output.

No rear-case geometry or placement was altered to conceal this conflict. A later reconstruction must determine whether the drawing's 49.5 mm dimension references another horn/cover surface or whether another axial datum needs revision.

## Validation and failure history

The previous baseline run [#49267290075](https://github.com/incus-skills/open-baffle-lab/actions/runs/49267290075) passed at old head `7acaeecd958c66aa66d05ed529219f817efbd5ab`; it does not validate this increment.

The first run for the new carrier work, [#49279962906](https://github.com/incus-skills/open-baffle-lab/actions/runs/49279962906), failed in pure-Python tests:
- the rounded-corner validation referenced `width` before it was calculated;
- top-level assembly unit tests required a mocked FreeCAD placement module after the assembly began deriving the cover-relative horn placement.

The width calculation order was corrected in commit `278e97193d17711905a8b8c401977f7e53e1726f`; FreeCAD placement test doubles and a cover-relative placement assertion were added in `133d8b28b92d79533a0b307bdfca80077a9ab4fe` and `08bf3fb62df54321807102e86f90f11d8cb54689`.

A potential terminal/PCB clearance issue was pre-emptively addressed by placing the bent tab sheet thickness fully below the PCB lower face in commit `6f2b95928b9b72cd043fdc7a67452e19efa89ad7`.

At the last poll, exact-source Devuan Freia / FreeCAD 1.1.3 workflows [PR #49280493427](https://github.com/incus-skills/open-baffle-lab/actions/runs/49280493427) and [push #49280486280](https://github.com/incus-skills/open-baffle-lab/actions/runs/49280486280) were still running against code/test head `08bf3fb62df54321807102e86f90f11d8cb54689`. Later source/documentation commits advanced the branch to `96f9d2caf9f29b55656532e4d18c6d7d18e0564e`; an exact-head run for that SHA must be checked before claiming validation. No green result is claimed for this increment.

## Current state and limitations

- PR #64 remains open, draft and unmerged.
- Branch head at trace preparation: `96f9d2caf9f29b55656532e4d18c6d7d18e0564e`.
- No local FreeCAD/Neko GUI validation is available.
- PCB outline radius, depth, thickness, exact manufactured contour and board screw location remain provisional.
- Tab sheet gauge, stamped bend radius, tip details, rivet dimensions and receptacle mating fit remain unresolved.
- Horn annular land BRep and visible 1 mm projection now have explicit headless assertions, but await exact-head execution.
- The actual horn-mouth-to-rear-case distance is now 50.4 mm against the 49.5 mm drawing datum; discrepancy 0.9 mm remains unresolved.
- No physical measurement, physical conformance, electrical continuity or acoustic validation is claimed.

## Bounded next action

Inspect the latest exact-head Devuan Freia / FreeCAD 1.1.3 run and artifacts. Correct genuine geometry/test failures without weakening assertions. If the headless gate passes, ask the user to inspect the rotated PCB, tab profile, visible 0.8 mm annular land and 1 mm projection in their local FreeCAD GUI. Keep PR #64 draft and unmerged until those interactive observations are recorded and the 0.9 mm axial datum conflict is reconstructed.


## Horn annular-face assertion correction and successful headless validation

Exact-head PR workflow [#49280529038](https://github.com/incus-skills/open-baffle-lab/actions/runs/49280529038) failed at the first annular-face assertion on source head `96f9d2caf9f29b55656532e4d18c6d7d18e0564e`. The failure message suggested a missing face, but the assertion had only accepted a face centre at local Z=0. The PartDesign Body's face centre was in its placed assembly coordinate frame at the mouth station, so this was a test-coordinate-frame error—not proof that the BRep lacked the annular land.

The diagnostic assertion in `f6622d71a3ea807a29b32d62c23bba56d4a652a1` inspected face surface type, area, centre and axis, and accepted either the local or placed mouth-plane Z. It then found the planar annular face with the expected area. Both exact-source workflows passed:
- [PR run #49280885015](https://github.com/incus-skills/open-baffle-lab/actions/runs/49280885015)
- [Push run #49280874464](https://github.com/incus-skills/open-baffle-lab/actions/runs/49280874464)

The run used Devuan Freia `freecad 1.1.3+dfsg-3`, FreeCAD 1.1.3 revision 20260725 and Python 3.14.10. Pure-Python tests, motor geometry smoke, top-level assembly smoke and save/reopen all passed. Artifact [#16746559415](https://github.com/incus-skills/open-baffle-lab/actions/runs/49280885015/artifacts/16746559415) contains assembled and exploded FCStd documents plus JSON reports. The report records the horn body bounds with mouth at global Z=-8.9 mm and cover rear face at Z=-7.9 mm, confirming the 1.0 mm separation; it also records PCB/case BRep clearance, two separate terminal solids and save/reopen passed.

The report initially omitted some new terminal-orientation and horn-datum metrics despite the smoke test calculating them. Commit `3c3b4f30010168ebdfd8adc58f135aed498351a4` adds those values to the final JSON report. A new exact-head run is required for that reporting-only change and the current trace/index commits.


## Reporting metrics and exact-code-head validation

Commit `3c3b4f30010168ebdfd8adc58f135aed498351a4` adds the terminal orientation/type, carrier outline, annular-land area and axial discrepancy values to the final JSON report (not just to transient test variables).

Exact-code-head Devuan Freia / FreeCAD 1.1.3 run [#49281386069](https://github.com/incus-skills/open-baffle-lab/actions/runs/49281386069) passed at `3c3b4f30010168ebdfd8adc58f135aed498351a4`. The pure-Python suite, motor smoke, top-level assembly smoke, and upload all succeeded. Artifact [#16748668310](https://github.com/incus-skills/open-baffle-lab/actions/runs/49281386069/artifacts/16748668310) was downloaded and its JSON report inspected.

Observed report values:
- FreeCAD package: `1.1.3+dfsg-3`; FreeCAD runtime 1.1.3 revision 20260725; Python 3.14.10.
- PCB: 29.2 × 8.0 × 1.0 mm provisional outline; 1.0 mm provisional corner radius; 180° carrier rotation.
- Terminals: two male flat spade quick-connect tab solids; 4.0 mm attachment width; 3.0 mm blade width; 45° side bend; 35° top splay; two rivets and one retaining-screw reference.
- Horn mouth: actual planar annular BRep face area 110.08140658178641 mm², corresponding to 0.8 mm radial width; calculated cover-rear-face projection 0.9999999999999991 mm.
- Axial conflict: assembled mouth-to-rear-case distance 50.4 mm against the drawing-stated 49.5 mm; difference 0.8999999999999986 mm.
- Top-level assembly: 25 objects; validation passed; save/reopen passed.

The branch subsequently received only continuation/index documentation commits. Live head at the latest check is `f9b0bba14062a4d8e77b5713846c66096ed4bf1f`; re-query before resuming. The latest trace/index workflow is pending or in progress and does not change the tested CAD source. PR #64 remains open, draft and unmerged.

## Interactive evidence still outstanding

The CI BRep and persistence checks do not replace the user's local GUI inspection. The next user-side observation should confirm the carrier is visibly reversed with the tabs facing out, the tab silhouette is recognisable, and the 0.8 mm annular mouth land plus 1.0 mm projection are visible in the assembled view. The low-resolution photo still does not calibrate the PCB perimeter or the exact manufactured spade-tab shoulder, sheet gauge, bend radius or mating fit.
