# Clean-session continuation prompt — FT17H Phillips fasteners and bonded cover interface

Repository: https://github.com/incus-skills/open-baffle-lab
PR: https://github.com/incus-skills/open-baffle-lab/pull/64
Branch: `investigation/ft17h-modular-assembly`

Start by verifying the live branch head, PR base/head, full diff/history, CI and working tree. Do not assume any SHA in this prompt is current.

## Mandatory ingress
Read `AGENTS.md`, `skills/agent-handoff-continuation/SKILL.md`, `PROJECT-STATE.md`, latest `PROGRESS.md`, continuation index, and:
`docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-14-phillips-fastener-and-bond-interface-handoff.md`.
Read fastener-interface and provisional-parameter policies, assembly architecture/component inventory, and relevant tests. Load Skillselion skill `skill:github/awesome-copilot#freecad-scripts` and relevant bundled references before FreeCAD API work.

## User decisions
- Visible screws are Phillips crosshead.
- User authorised ISO 7045 M3.5 Phillips pan-head as a provisional candidate for four flange screws.
- Preserve four Ø4.5 mm through-holes, Ø7 mm counterbores, 0.8 mm depth.
- Three screws under aluminium cover are separate Phillips candidates; size/length/thread/head dimensions unresolved.
- Motor builder owns corresponding receiving features.
- Aluminium cover underside bonds to mating surface on flange/bevel which belongs to separately built horn. Keep builders separate and do not add a cup base, duplicate solids or horn-mouth outer bevel.
- Cover wall 0.5 mm remains provisional.

## Current source change
Commit `149080c72cd86b13d48de252b27394943805745b` updates only flange fastener candidate metadata. Commit `c46263c8539ebe73fb0e610f5a27284709890caa` records the detailed continuation trace. Recheck actual branch head; index update follows these commits.

## Work required
1. Inspect user's locally installed Fasteners Workbench through their FreeCAD/Neko MCP session. Do not invent its API. Establish exact ISO 7045 M3.5 object creation and whether it can run in pinned FreeCAD 1.1.3 headless CI.
2. Add four separate flange screw instances. Verify head fit against Ø7 × 0.8 mm seats. Do not silently change retained holes if the candidate doesn't fit.
3. Add three separate provisional Phillips hidden screw instances with independently editable dimensions.
4. Add motor receiving-hole features in motor builder only when axis, engagement and evidence support the geometry. Existing 1 mm motor registration marker is not a hole diameter. Distinguish motor-to-cover hidden screws from the separate motor-to-horn three-point fixing pattern.
5. Explicitly identify the flange/bevel/horn bond face(s), provide stable interface datum and assembly coincidence/contact test. Do not add duplicate geometry.
6. Add the seven screws separately to complete-driver and motor-detail exploded mappings. Preserve canonical assembled placements and test assembled→exploded→assembled, identities/counts, no duplicate geometry and save/reopen.
7. Add focused pinned FreeCAD tests, run current-head CI and inspect logs/artifacts. Preserve existing PCB relief assertion.
8. Update trace/index and report exact commits, CI evidence, local GUI evidence and remaining unknowns. Do not merge until integration gates are met.

## Current constraints
Pinned primary CI: Devuan Freia FreeCAD `1.1.3+dfsg-3`. No local GUI or Neko MCP inspection was available to the previous session; user has installed Fasteners Workbench locally. Component macros/builders remain construction authority; FCStd files are validation artifacts. Do not claim implementation or test success without evidence.

One bounded next action: establish live repo and local FreeCAD/Workbench connectivity, then inspect the actual Fasteners Workbench ISO 7045 API and compare the generated M3.5 head against the existing 7 mm × 0.8 mm flange seats before adding geometry.

**Do not accept. Do not reject. Reconstruct.**
