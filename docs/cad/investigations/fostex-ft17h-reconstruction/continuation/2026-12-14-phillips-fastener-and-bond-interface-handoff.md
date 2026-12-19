# FT17H — Phillips fastener and aluminium bond-interface handoff

Date: 2026-12-14

## User-authorised decisions

- User confirmed the visible screws are Phillips crosshead.
- User authorised ISO 7045 M3.5 Phillips pan-head as a **provisional candidate** for the four flange screws.
- Preserve the existing four Ø4.5 mm through-holes, Ø7.0 mm counterbores and 0.8 mm counterbore depth. Do not enlarge or otherwise revise these source/user-established features to suit an assumed screw.
- The three screws beneath the aluminium cover are a separate group. Their exact size, length, thread, head dimensions and receiving thread remain unresolved. They should be represented as Phillips crosshead candidates with independent parameters, not assumed M3.5.
- The three corresponding receiving features belong to the motor front-plate builder. The fastener catalogue/assembly layer must not take ownership of host holes.
- The aluminium cover underside bonds to a mating surface belonging to the mounting flange and its bevel; this mating surface is part of the separately constructed horn. Preserve separate component builders and model the shared contact surface/interface without duplicate coincident solids or an invented cup bottom.

## Repository state checked

Branch: `investigation/ft17h-modular-assembly`
PR: [#64](https://github.com/incus-skills/open-baffle-lab/pull/64)
Head before this increment: `f32155c40d0ebb741648ad73999b511eabd16e9d)

Mandatory ingress checked: `AGENTS.md`, `skills/agent-handoff-continuation/SKILL.md`, `PROJECT-STATE.md`, `PROGRESS.md`, continuation index and latest 2026-12-14 horn/phase-plug/cover trace. Read the fastener-interface and provisional-parameter policies and the preferred FreeCAD skill reference. Loaded Skillselion FreeCAD Scripts skill; relevant bundled API reference retrieval was not available in the tool response. No local FreeCAD/Neko RPC session was available, so the user's local Fasteners Workbench installation and actual GUI/API could not be inspected.

## Change made

Updated `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/components/mounting_flange.py` in commit `149080c72cd86b13d48de252b27394943805745b`:
- Replaced inherited ISO 4762 M4 socket-head candidate metadata with user-authorised ISO 7045 M3.5 Phillips pan-head candidate metadata.
- Kept Ø4.5 mm through-hole, Ø7.0 mm counterbore and 0.8 mm counterbore depth unchanged.
- Explicitly labels the standard as provisional, not confirmed original hardware.

This commit changes the candidate definition only. It does **not** yet create screw solids, receiving threads/holes, the bonded mating face as explicit testable interface geometry, or exploded-view screw instances. Do not describe those features as implemented.

## Existing architecture inspected

- `components/mounting_flange.py`: flange Body owns four through-holes and separate shallow counterbore Pocket. Existing flange section already includes a front-face shoulder/bevel profile, but the exact aluminium bond-face correspondence and contact datum are not yet proven.
- `components/fasteners.py`: creates three motor-pattern datum vertices only; no screw geometry or holes.
- `components/motor.py`: owns three separate motor fixing-registration features; current 1 mm registration feature diameter is explicitly a visual marker, not a hole diameter. The motor also has a distinct three-point driver-to-horn fixing pattern—do not confuse the two.
- `assembly/driver.py`: currently maps the single reference object into both `fasteners` and `hidden_screws` exploded selectors. It must be revised to map distinct screw instances without double-moving a shared object.
- `exploded_views.py`: reversible presentation offsets use saved `FT17H_AssembledPlacement`; extend this mechanism, never mutate authoritative assembled placements.

## Immediate next work

1. Inspect Fasteners Workbench installed locally with the user via Neko/FreeCAD RPC. Identify its actual ISO 7045 Phillips pan-head object creation API and version. Do not guess the workbench API from memory. Check whether its screw solids can be generated headlessly in pinned FreeCAD 1.1.3; keep it optional and provide a repository-owned fallback only if required.
2. Add four distinct flange screw instances, candidate ISO 7045 M3.5 Phillips pan head. Verify head OD/height and tool recess against the retained Ø7 × 0.8 mm counterbore. If the candidate cannot physically fit or seat in that shallow recess, report the conflict; do not alter the observed hole geometry silently.
3. Add three distinct cover-hidden Phillips screw instances with independent editable provisional size/length/thread/head parameters. Preserve the existing motor-owned three-point pattern and investigate image registration before making holes.
4. Add receiving-hole geometry in the motor front-face builder only after resolving screw-axis direction, front-plate depth available for engagement, and the existing motor geometry. Through-hole/counterbore/thread remain distinct features.
5. Model the aluminium bond interface explicitly: identify the exact annular/conical/planar face(s) in flange/horn builders that the cover underside contacts. Add a stable datum/interface description and assembly-level coincidence/contact check. No duplicate surface solid, cup wall, independent base or horn-mouth outer bevel.
6. Map seven screw instances separately into complete-driver and motor-detail exploded views. Verify assembled → exploded → assembled placement restoration, object identity/count, no duplicate geometry, save/reopen persistence.
7. Add focused pinned-FreeCAD CI tests and inspect artifacts/logs. Preserve the PCB relief failure and all other existing assertions.
8. Update this trace, index and provide a new bounded handoff. Do not merge PR #64 without the established integration gates.

## Evidence and stop conditions

- Visible head form: user-confirmed Phillips crosshead.
- Flange candidate: user-authorised provisional ISO 7045 M3.5 pan-head; not physical identification.
- Flange holes and shallow seat: retained existing dimensions as above.
- Hidden screw size and all hidden receiving-hole dimensions: unresolved.
- Aluminium wall thickness 0.5 mm: user-requested provisional placeholder, not measured.
- No claim of actual Fasteners Workbench integration, generated screw solids, bond contact, local GUI validation or current-head CI pass is made by this increment.

## Self-contained continuation prompt

Continue PR #64 in `incus-skills/open-baffle-lab`, branch `investigation/ft17h-modular-assembly`. First re-fetch the live branch head, PR base/head, full diff/history, Actions runs/jobs/artifacts, and inspect current source files; do not trust the head recorded here. Mandatory ingress: read `AGENTS.md`, `skills/agent-handoff-continuation/SKILL.md`, `PROJECT-STATE.md`, latest `PROGRESS.md`, this trace and continuation index, fastener-interface policy, provisional-parameter policy, assembly architecture/component inventory, and latest relevant tests. Load `skill:github/awesome-copilot#freecad-scripts` through Skillselion MCP and read the relevant bundled references before FreeCAD API work. User has installed Fasteners Workbench locally; use their local FreeCAD/Neko MCP session to inspect the actual installed workbench and its API, rather than guessing. The user confirmed visible fasteners are Phillips crosshead and authorised ISO 7045 M3.5 Phillips pan-head as a provisional candidate for four flange screws. Preserve four Ø4.5 through-holes, Ø7 counterbores, 0.8 mm depth. Three hidden screws remain a separate Phillips candidate group with unresolved dimensions. Motor builder owns corresponding receiving features. The aluminium cover underside bonds to the flange/bevel mating surface belonging to the separately built horn. The prior increment only changed candidate metadata in commit `149080c72cd86b13d48de252b27394943805745b`; no screws, receiving holes, explicit bond surface, exploded instances or validation have yet been implemented. Inspect and continue without rebuilding existing components. Ensure screw placements are separate assembly objects, preserve canonical assembled placements, and add reversible exploded presentation tests. Check fit conflicts before changing source-defined holes. The 0.5 mm cover wall remains provisional. Do not weaken the existing PCB relief assertion. Pinned CI target is Devuan Freia FreeCAD 1.1.3+dfsg-3. No merge until diff, CI, base relationship, interactive assembly and exploded behaviour are validated. Finish by updating dated trace/index and supplying exact commit/run/artifact IDs plus one bounded next action. Principle: Do not accept. Do not reject. Reconstruct.
