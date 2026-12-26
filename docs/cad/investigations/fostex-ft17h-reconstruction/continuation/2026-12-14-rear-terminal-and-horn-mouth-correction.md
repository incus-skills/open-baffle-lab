# 2026-12-14 — Rear feature, terminal assembly and horn-mouth edge correction

## Working position

This increment follows the user-supplied clarification of the terminal photograph and the drawing dimensions. The work remains on PR #64, branch `investigation/ft17h-modular-assembly`. It does not replace any existing component builder or change the native FreeCAD Assembly workbench dependency.

## Mandatory ingress and sources inspected

At ingress, the live branch and PR agreed on head `c1611da9e76c298a009884b75f296a9b396e1c8d`; PR #64 was open and draft, targeting `investigation/ft17h-front-case-profile-scaffold` at `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`. The branch compared as 525 commits ahead and 0 behind at that observation.

Read:
- `AGENTS.md`
- `skills/agent-handoff-continuation/SKILL.md`
- `PROJECT-STATE.md`
- `PROGRESS.md`
- `docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-13-local-assembly-execution-and-clean-handoff.md`
- continuation index `continuation/README.md`
- `docs/cad/drivers/fostex-ft17h/freecad/assembly/README.md`
- `docs/cad/drivers/fostex-ft17h/freecad/assembly/component-inventory.md`
- current terminal PCB, rear housing, front case, aluminium cover, assembly composition modules and associated tests/smoke test.

Inspected Library images `fostex_FT17H.png` and `fostex_ft17h-terminals.jpg`. The drawing was visually inspected in its two elevations. The terminal photograph is a small, low-resolution image; it establishes qualitative topology (PCB carrier, two terminal attachments and a separate retaining screw) but does not calibrate dimensions.

Loaded Skillselion skill `skill:github/awesome-copilot#freecad-scripts` and read `SKILL.md`, `references/geometry-and-shapes.md` and `references/parametric-objects.md`. The repository's provisional-parameter and fastener-interface policies were also consulted. The skill is an API guide, not an authority for physical interpretation or parameter promotion.

No Neko/FreeCAD RPC tool or local FreeCAD instance was available in this session. No claim of interactive inspection or local GUI execution is made.

## User-confirmed constraints recorded

- Horn-mouth top edge to rear-case surface: 49.5 mm.
- Horn projects 1.0 mm beyond the aluminium cover.
- Rear concentric feature: Ø51 mm, projecting 2.0 mm beyond the rear-case surface.
- Horn-mouth top elevation: 0.8 mm flat annular edge.
- Two terminals: 4.0 mm PCB attachment width, 3.0 mm spade width, 45° side-elevation bend, 35° top-view splay from the radial line through each rivet centre.
- The terminal photo shows the carrier shape/topology, riveted terminal attachments and a separate retaining screw.

The terminal blade gauge, rivet diameter, stamped bend radii, PCB laminate dimensions, retaining screw identity/size and pad/solder/lead details remain unresolved or provisional.

## Source changes

1. `components/terminal_pcb.py`
   - Replaced the two rectangular terminal envelopes with two separate simplified bent/splayed spade-terminal solids.
   - Kept the 4 mm attachment land and 3 mm blade widths separate.
   - Applies the 45° side bend and symmetric 35° top splay from each rivet's radial centreline.
   - Adds two separate rivet solids; Ø1.6 mm rivet diameter and 2.0 mm attachment-land length remain preliminary placeholders.
   - Adds a separate PCB retaining-screw centre reference only. Its exact location and fastener identity/size remain unresolved.
   - Retains the case-owned opening and existing preliminary PCB outline/depth/thickness. The photo's qualitative outline has not been used to invent calibrated board dimensions.
2. `components/rear_housing.py`
   - Adds separately identifiable `RearHousingConcentricRearFeature`, a cylindrical Ø51 × 2 mm envelope, with user-confirmed diameter and projection.
   - Keeps the feature under rear-housing builder ownership and shares the rear-housing assembly placement.
   - The cylindrical solid is an envelope representation only; internal bore/closure and material continuity remain unresolved.
3. `components/front_case.py`
   - Adds an explicit 0.8 mm radial flat annular horn-mouth edge at the mouth station.
   - Adds the user-confirmed 1.0 mm cover-protrusion parameter and records its unresolved axial relationship.
4. `assembly/driver.py` and `assembly/front_case_terminal.py`
   - Compose and expose the rear projection, rivets and retaining-screw reference as builder-owned objects; no duplicate geometry is created.
   - Include the new terminal objects in the terminal presentation grouping and retain shared PCB/case placement.
5. Tests
   - Extend terminal parameter tests to assert widths, angles, evidence statuses and symmetric splay from each rivet radial line.
   - Extend assembly architecture assertions for the rear feature and horn-mouth edge.
   - Extend the pinned-FreeCAD smoke test for terminal solids/rivets/screw reference, rear projection, horn-mouth flat edge and axial datum relationships.
6. Update assembly architecture and component inventory records to distinguish confirmed constraints from preliminary construction values.

## Axial relationship discrepancy — preserved, not silently repaired

Using the current builder parameters:
- Aluminium cover rear face: cover placement `−0.8 mm` plus its `−7.1 mm` local rear station = `−7.9 mm`.
- Horn-mouth station from the existing drawing relationship: `3.0 + 38.5 − 49.5 = −8.0 mm`.
- Calculated horn projection beyond the cover rear face: `−7.9 − (−8.0) = 0.1 mm`.
- User-confirmed projection: `1.0 mm`.
- Unresolved difference: `0.9 mm`.

The existing 49.5 mm horn-mouth-to-rear-case-surface distance and 38.5 mm rear-depth datum are retained. The new 1 mm user-confirmed relationship is recorded but not falsely claimed as geometrically satisfied. The 2 mm rear projection is beyond the rear-case surface; the 49.5 mm distance is tested to that surface, not to the end of the projection. A later increment must reconcile which axial datum/cover surface the 1 mm statement references before moving the horn or rear case.

## Validation state

Before this increment, exact-head run [#49251730335](https://github.com/incus-skills/open-baffle-lab/actions/runs/49251730335) passed on head `c1611da9e76c298a009884b75f296a9b396e1c8d` under Devuan Freia / FreeCAD `1.1.3+dfsg-3`.

The source and tests in this increment have not yet completed their exact-head gate. The latest code/test head before this trace is `45e0e6a8c9188756e0d4d8084ddc149a80b56740`; PR workflow [#49266574197](https://github.com/incus-skills/open-baffle-lab/actions/runs/49266574197) and push workflow [#49266564881](https://github.com/incus-skills/open-baffle-lab/actions/runs/49266564881) were in progress when polled. Later documentation and trace commits will move the branch head, so a new exact-head run must be checked. No CI pass is claimed for this increment yet.

## Current branch/PR state

- PR #64: open, draft, unmerged.
- Base: `investigation/ft17h-front-case-profile-scaffold`.
- Base SHA last observed: `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`.
- Last code/test head before this trace: `45e0e6a8c9188756e0d4d8084ddc149a80b56740`.
- Important source commits: `054572afd3c4a6e12052ea16a8c163b33caa35d9` (terminal geometry), `68cce22b9fde1c3d0aa7d987843cd14c71c42aae` (rear projection), `22fd28fe665192168e4c5e3f211dbf6e71450eac` (horn mouth edge/protrusion record), `0963a5e77ec7969d068b78cf3c1b950c03df8038` (headless smoke checks), `a008a30d11e0b8b909ecd53b755e196508df2327` and `bd14333c68c2a734d9808841e9c8648b7fd20bbb` (rivet-centred splay construction), `45e0e6a8c9188756e0d4d8084ddc149a80b56740` (splay regression test).
- Follow-on source/documentation commits are recorded in Git history; re-query the live head before resuming.

## Remaining limitations

- Exact-head CI and artifacts pending.
- Local FreeCAD GUI/Neko execution unavailable here.
- PCB outline/depth/thickness remain preliminary; the low-resolution terminal image is qualitative.
- Rivet diameter/length and retaining screw size remain unresolved.
- Stamped terminal thickness, bend radii and exact manufactured contour remain unresolved.
- Rear concentric feature internal section/material continuity unresolved.
- 1.0 mm horn protrusion conflicts with the current 49.5/38.5/cover station calculation by 0.9 mm.
- No physical measurement, physical fit, electrical continuity or acoustic validation is claimed.

## Bounded next action

Wait for and inspect the latest exact-head Devuan Freia / FreeCAD 1.1.3 CI run and report artifact. Correct genuine source/test failures without weakening assertions. If it passes, have the user inspect the terminal orientation, rivet/screw references, rear projection and horn-mouth edge in their local FreeCAD document. Resolve the 0.9 mm axial discrepancy before changing assembled horn/rear-case placements. Keep PR #64 draft and unmerged.


## Test-fixture correction and terminal projection refinement

The first exact-source runs for the new paired helper (#49266397982 and #49266482382) failed in the pure-Python test stage, not in geometry execution. The helper evidence-boundary assertion still required the drawing filename `fostex_FT17H.png`; the rewritten prose had retained the terminal photograph but accidentally omitted the drawing filename. The failure was one assertion (`38 passed, 1 failed`); the motor geometry and top-level assembly stages were skipped. Restored the drawing filename in the helper's evidence statement in commit `889ae0db764822b3758cd995087e5ac3e6b3a5a3`. No geometry or parameter changed in that correction.

The terminal construction was then refined so the existing 4.2 mm side-elevation parameter continues to mean **vertical projection** after the user-confirmed 45° bend. The blade's developed length is derived as `vertical_projection / cos(bend_angle)`, while the blade base remains registered at the rivet centre. The top-view orientation is centralised in `terminal_plan_angle()`: the right terminal centreline is 35° from +X and the left is 145° from +X, i.e. each is splayed outward by 35° from its own radial centreline. The attachment land and blade share that plan orientation. Commits: `537aef9cc8869211e00d163b83c50210d6af01df` and `b37b989578b6e04c357f34a0b80f85a5a6f17d93`; the splay helper/test commits are `a008a30d11e0b8b909ecd53b755e196508df2327`, `bd14333c68c2a734d9808841e9c8648b7fd20bbb` and `45e0e6a8c9188756e0d4d8084ddc149a80b56740`.

At the last poll, push workflow [#49266941897](https://github.com/incus-skills/open-baffle-lab/actions/runs/49266941897) was running against the current code/test head `b37b989578b6e04c357f34a0b80f85a5a6f17d93`; pinned FreeCAD installation had not yet completed. Re-check the branch head and PR workflow after this trace/index commit. The run is pending evidence, not a pass.


## FreeCAD BRep clearance failure and correction

The top-level smoke test on source head `889ae0db764822b3758cd995087e5ac3e6b3a5a3` reached the new terminal BRep check and failed because the bent blade's finite sheet thickness projected slightly above the PCB lower-face datum after the 45° rotation. The same failure was present on source head `b37b989578b6e04c357f34a0b80f85a5a6f17d93`; the test correctly rejected the terminal/laminate common volume. No acceptance check was weakened.

Corrected the blade's pre-rotation placement so the sheet thickness lies entirely on the underside of the PCB plane while its upper edge remains registered to the rivet centre. The attachment land and bent blade still overlap to form one terminal solid. The 4.2 mm side-elevation parameter remains the vertical projection; the developed blade length is derived for the 45° bend. This correction is commit `7acaeecd958c66aa66d05ed529219f817efbd5ab`.

Exact-head Devuan Freia / FreeCAD 1.1.3 runs for `7acaeecd958c66aa66d05ed529219f817efbd5ab`:
- [PR run #49267204719](https://github.com/incus-skills/open-baffle-lab/actions/runs/49267204719)
- [Push run #49267196501](https://github.com/incus-skills/open-baffle-lab/actions/runs/49267196501)

Both were in progress at the last poll. The branch head was `7acaeecd958c66aa66d05ed529219f817efbd5ab` at that observation. Re-check after the documentation update; no green exact-head result is yet claimed.
