# 2026-12-14 — Terminal carrier outline and male spade geometry refinement

## Working position

This increment responds to the user's inspection that the PCB still appeared unshaped, the terminals did not visibly face outward, the current terminal forms remained placeholders, and the 1 mm horn/cover difference plus 0.8 mm mouth edge were not visibly apparent.

PR #64 remains open, draft and unmerged on `investigation/ft17h-modular-assembly`.

## Ingress and inspected evidence

Read the current branch versions of `AGENTS.md`, `skills/agent-handoff-continuation/SKILL.md`, `PROJECT-STATE.md`, latest `PROGRESS.md`, the latest continuation index, the latest 2026-12-14 outward-terminal/horn-mouth trace and the preceding rear/terminal/horn trace. Inspected the current assembly architecture, component inventory, terminal PCB builder, front-case horn builder, aluminium-cover builder, top-level assembly builder and terminal/assembly/headless tests.

Loaded Skillselion `skill:github/awesome-copilot#freecad-scripts` and read `SKILL.md`, `references/geometry-and-shapes.md` and `references/parametric-objects.md`. The skill was used only as API guidance; component builders, evidence policies and pinned FreeCAD runtime remain authoritative.

Inspected the user's Library images `fostex_FT17H.png`, `fostex_ft17h-terminals.jpg` and the current assembly screenshot `Screenshot_2026-12-14_12-04-05.jpg`. The terminal photo is 176 × 78 pixels and has no calibrated scale. It shows a central edge relief on the carrier, two separate terminal attachments at the sides and a central retaining screw. It does not establish exact PCB depth, relief dimensions, corner radii, stamped radii, metal gauge or rivet dimensions.

No local FreeCAD/Neko RPC instance was available. No local GUI rebuild or interactive observation is claimed.

## Terminal PCB changes

Source: `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/components/terminal_pcb.py`.

- The existing user-confirmed 180° in-plane carrier rotation is retained and explicitly applied to the PCB shape, terminal tabs, rivets and retaining-screw centre reference about the carrier centre. The case-owned cutout and shared assembly placement remain unchanged.
- Replaced the plain rounded-rectangle outline with a rounded carrier profile containing a central relief on the terminal-facing edge after the 180° rotation.
- New editable image-derived placeholders: relief width 8.5 mm, relief depth 1.4 mm, relief corner radius 0.35 mm. The existing 29.2 mm opening-derived width, 8.0 mm depth, 1.0 mm thickness and 1.0 mm external corner radius remain preliminary. No millimetre scale was inferred from the low-resolution photo.
- The terminal representation is explicitly a pair of male flat quick-connect spade tabs: 4.0 mm riveted attachment land, tapered shoulder, constant-width 3.0 mm blade, 45° side bend and 35° outward top-view splay from each rivet-centred radial line.
- The shoulder length (0.8 mm) and clipped tip chamfer (0.5 mm) are now explicit editable provisional parameters rather than hard-coded profile details.
- Rivets now have separate shank and low-profile head geometry. The 1.6 mm shank, 2.4 mm head diameter and 0.3 mm head height are provisional visualisation parameters, not measured fastener dimensions.
- The retaining screw remains a centre reference only. Its size, identity and exact location are unresolved. Mating receptacle type/fit, pads, solder joints and lead routing remain outside the model.

## Smoke-test correction

The first BRep test for the new notch attempted a point-in-solid query at the expected terminal-facing relief location. It reported the point as inside the carrier, so the test did not establish the intended cutout. Replaced that point predicate with a small probe solid and a BRep common-volume check against the carrier. The updated assertion expects no common volume at the terminal-facing notch. This test change is pending exact-head execution; do not treat it as passed until the current workflow completes.

The headless test also checks the 180° orientation, the shaped carrier, two separate terminal solids, separate rivets with 2.4 mm provisional heads, and the existing horn mouth BRep land/protrusion assertions.

## Horn mouth and cover axial datum — not silently changed

At source head `c7748c7add2a5631e17f81fa44f4734e67521723`, the top-level assembly places the horn mouth 1.0 mm beyond the cover's local rear/underside face. The exact-head CI run [#49281765381](https://github.com/incus-skills/open-baffle-lab/actions/runs/49281765381) passed; artifact [#16746829941](https://github.com/incus-skills/open-baffle-lab/actions/runs/49281765381/artifacts/16746829941) records the 0.8 mm planar annular BRep face and the 1.0 mm cover-relative axial separation. The preceding detailed trace records the 50.4 mm mouth-to-rear-case distance versus the drawing's 49.5 mm dimension, a 0.9 mm unresolved discrepancy.

The user's current observation says the 1 mm difference and the 0.8 mm flat edge are still not visible. This session has not changed those axial stations or the horn meridian: the previous BRep assertions show that the annular face and 1 mm offset exist in the generated geometry, but they do not establish that the correct cover surface is being used for the user's intended visible/top relationship. The phrase "top of the horn and aluminium cover" may refer to the cover's opposite face from the rear/underside datum currently used. Do not move the horn or cover until the intended face/datum is confirmed. The 49.5 mm drawing relationship must remain separately visible in the decision.

## CI and branch state

- Before this increment, exact source head `c7748c7add2a5631e17f81fa44f4734e67521723` passed Devuan Freia / FreeCAD `1.1.3+dfsg-3` in run [#49281765381](https://github.com/incus-skills/open-baffle-lab/actions/runs/49281765381).
- New PCB outline test at head `562f29f8c104346a1fa8d4b453bd693e68295ebe` failed in the top-level smoke test because the point-in-solid notch probe did not identify the intended relief. The probe was changed to a BRep common-volume check.
- The rivet-profile and report changes are in `d237df274d79f51fc077009edf72e01cc35b58cb`, `f7ce5d54e46a38a7ad2342aadb86365146d1034d`, `245ec8e2d0dd1b8c68e227102782c42c6c52674a` and `719e5d42de28e905046a41886d637f7532867e1f`.
- Inventory/documentation update: `8faaba3e054a7ab51d54fc5c30461f1a83cf0a09`.
- Exact-head PR and push workflows for `719e5d42de28e905046a41886d637f7532867e1f` were in progress at last poll: [PR #49284859214](https://github.com/incus-skills/open-baffle-lab/actions/runs/49284859214), [push #49284849202](https://github.com/incus-skills/open-baffle-lab/actions/runs/49284849202). No green result is claimed for this new PCB increment.
- PR #64 remains draft and unmerged; no branch merge or base change was made.

## Remaining uncertainties

- The PCB relief width/depth/radius, laminate thickness, overall depth and exact perimeter remain provisional image-derived construction values.
- The terminal tab profile is a constructed male flat quick-connect spade approximation. The confirmed blade/attachment widths and bend/splay angles are retained; exact manufactured sheet gauge, bend radii, nose/shoulder contour, plating, receptacle family and fit remain unresolved.
- Rivet shank/head dimensions are visualisation placeholders.
- The correct cover face for the user's visible 1 mm horn projection needs confirmation. Existing 0.8 mm annular face and 1 mm rear-face offset are present in the previous generated BRep, but the user reports they are not visibly apparent.
- The 50.4 mm versus 49.5 mm axial relationship remains a 0.9 mm conflict.
- No local FreeCAD GUI validation, physical fit, electrical continuity or acoustic validation is claimed.

## Bounded next action

Inspect the exact-head FreeCAD CI result and report for the shaped carrier, notch BRep, spade-tab solids and rivet heads. Then obtain the user's confirmation of which aluminium-cover face defines the 1 mm horn projection, or an updated side-elevation screenshot showing the intended visible relationship. Only then revise the horn/cover axial placement; preserve the drawing's 49.5 mm datum and report any resulting discrepancy rather than hiding it.


## Follow-on BRep validation and mouth-land display refinement

The exact-head run for `719e5d42de28e905046a41886d637f7532867e1f` reached the terminal BRep construction. The new probe-solid/common-volume assertion for the terminal-facing PCB relief passed; execution then stopped because the builder referenced `rivet_head_diameter` before binding it from the resolved parameter set. The parameter resolution already contained the value; the component builder now binds both rivet head diameter and height before creating the rivet solids. Correction commit: `d447fbcdb0adfcf1ca119d2e7f93b57399128072`.

The horn-mouth land was already verified by the previous exact-head BRep test as a planar annular face with the expected 0.8 mm radial width. To make this narrow flat easier to distinguish in the GUI, the front-case builder now applies a contrasting per-face display colour to that existing planar face. This is presentation only and does not add geometry or change its dimensions. Commit: `d5f8514dabfbcfb8fb48854433c679b025305c57`.

Exact-source push workflow [#49285327422](https://github.com/incus-skills/open-baffle-lab/actions/runs/49285327422) was in progress against `d5f8514dabfbcfb8fb48854433c679b025305c57` at the last poll. The preceding PR/push runs for `d447fbcdb0adfcf1ca119d2e7f93b57399128072` were also in progress. No pass is claimed for the latest source.

The 1 mm axial relationship remains referenced to the cover rear/underside face in source. The user's statement that the 1 mm difference at the horn/cover top is not visible is not silently reinterpreted; a different face reference may be intended. The 49.5 mm drawing datum and the 0.9 mm conflict with the current 50.4 mm assembled distance remain open.


## Rotation defect found in pinned FreeCAD BRep test

The BRep probe at head `d447fbcdb0adfcf1ca119d2e7f93b57399128072` found the central relief still on the wrong edge: its probe volume was 4.368 mm³ at the terminal-facing edge. This was not a bad notch dimension. The builder called `TopoShape.rotate()` without using its return value. The 180° rotation therefore did not reach the PCB shape in the tested FreeCAD runtime; the same unchecked pattern affected terminal attachment, blade, rivet and final terminal rotations.

Added `_rotate_shape()`, which uses a returned transformed shape when the API returns one and retains the original shape when the API mutates in place and returns `None`. Applied it consistently to the PCB, attachment lands, blades, fused terminals and rivets. This is commit `4146a9be9cd008d1cc889b31d051536ed422798d`.

The existing BRep notch probe now provides a direct check that the 180° rotation has moved the central relief to the terminal-facing edge. The terminal assembly smoke check also retains the outward tab projection requirement. Exact-head push workflow [#49285601914](https://github.com/incus-skills/open-baffle-lab/actions/runs/49285601914) was in progress at the last poll; no pass is claimed yet.

This is the first implementation change that addresses the underlying reason the 180° carrier rotation was not visible in the generated BRep. It also applies the same corrected transformation handling to the tab geometry rather than relying only on the parameter record.
