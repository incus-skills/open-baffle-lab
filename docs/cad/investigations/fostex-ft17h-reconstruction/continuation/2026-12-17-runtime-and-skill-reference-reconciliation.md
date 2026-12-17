# 2026-12-17 — Runtime and FreeCAD skill-reference reconciliation

## Scope

This increment reconciles two repository references that had not yet caught up with the accepted Debian-default CI decision. It does not alter CAD source, FreeCAD builders, parameters, geometry, tests or workflow behaviour.

## Repository state inspected

- Repository: `incus-skills/open-baffle-lab`
- Branch: `investigation/ft17h-modular-assembly`
- PR #64: open, draft; base `investigation/ft17h-front-case-profile-scaffold`.
- Branch head before this documentation increment: `f04df8fee68981e27b6b6ace809bec8199ebbc53`.
- Read `AGENTS.md`, the agent-handoff continuation skill, the preferred FreeCAD skill reference, FreeCAD compatibility policy, current FreeCAD CI workflow, continuation index and latest exact-head CI continuation.
- Confirmed workflow push/pull-request jobs use the Debian Testing-derived GHCR image by default; manual dispatch defaults to Debian and offers Devuan as an optional alternative.
- Confirmed the exact FreeCAD package target remains `1.1.3+dfsg-3`; the successful exact-source-head Debian run is #49977425809 on source SHA `4e269ba5aa9cda0b6ed27223a190e4face0f21dd`.

## Changes

1. Updated `docs/cad/FREECAD-COMPATIBILITY.md`:
   - Replaced the stale “Devuan local development” baseline with explicit routine Debian CI, optional Devuan compatibility CI and user-managed local interactive environment roles.
   - Made clear that Devuan is not a required PR/push gate and that its package-install step runs only for a manually selected Devuan job.
   - Updated current runtime selection and limitations to reflect the validated full assembly/exploded/persistence suite, while retaining GUI and physical-interface limitations.
2. Updated `docs/cad/FREECAD-SKILL-REFERENCE.md`:
   - Corrected the stale statement that Devuan was the current validation target.
   - Recorded the 2026-12-17 Skillselion retrieval of `skill:github/awesome-copilot#freecad-scripts`.
   - The skill's `SKILL.md` was reviewed. No bundled reference was fetched because this increment made no FreeCAD API or geometry change.
3. Added this continuation record and indexed it.

## FreeCAD skill retrieval

Skillselion MCP search returned the `freecad-scripts` skill, and the exact catalog entry `skill:github/awesome-copilot#freecad-scripts` was loaded. The returned `SKILL.md` covers FreeCAD Python scripting, Part/Mesh/Sketcher geometry, FeaturePython, GUI/PySide, Coin3D and macro practices. This was a documentation reconciliation only; no operation-specific bundled reference was needed or claimed.

## Validation and boundaries

- No FreeCAD source or workflow YAML changed; no new CI run was triggered or claimed.
- The already verified Debian run #49977425809 remains the relevant exact-source-head result; the documentation commits that preceded this increment were documentation-only.
- Local interactive FreeCAD GUI/Neko exploded-view inspection remains outstanding.
- The aluminium-cover underside, seat and physical attachment remain unresolved; the 0.5 mm return remains provisional.
- PR #64 remains open/draft. No merge, rebase or geometry promotion was performed.

## Next action

Keep production cover geometry unchanged until underside/edge-on, section or physical evidence is available. Complete local interactive exploded-view inspection when the user's FreeCAD/Neko environment is available. Revisit the optional Devuan image path only if an actual compatibility comparison is needed; it is not a blocker to routine Debian CI.


## Exact-head PR validation — documentation head

After the documentation/index commits, PR validation run [#49979722095](https://github.com/incus-skills/open-baffle-lab/actions/runs/49979722095) completed successfully on the current branch head `4d099225356647f7ce669f509d1c5ec6e828ecac`.

- Job [154057648175](https://github.com/incus-skills/open-baffle-lab/actions/runs/49979722095) used Debian Testing / FreeCAD `1.1.3+dfsg-3`.
- All 15 job steps passed. The Devuan-only package-install step was skipped as intended.
- Artifact [#17081962339](https://github.com/incus-skills/open-baffle-lab/actions/runs/49979722095/artifacts/17081962339), SHA-256 `95725a343ad2b5315a5de472bc0963a87bf493d1cadfca1f500afdb73c9961fa`, was downloaded and inspected.
- Manifest confirms `debian:testing-slim`, FreeCAD `1.1.3+dfsg-3`, `/usr/bin/freecadcmd` and Python 3.14.11.
- Motor, aluminium-cover, horn/phase-plug, top-level assembly and report-only cover-interface JSON reports each state validation and save/reopen passed.
- Assembly report records 26 objects, 26 persisted members, 23 solid-bearing objects and 20 moved objects in the complete-driver exploded presentation. Detail-view switching and exploded restoration/save-reopen passed.
- The 49.5 mm drawing-governed horn-mouth-to-rear-case distance remains at zero residual; calculated projection beyond the cover rear reference remains 0.1 mm. The former 1.0 mm value remains superseded history.
- This PR-head run validates the current documentation head as well as the unchanged CAD source. It does not replace local interactive GUI/Neko inspection or resolve the physical cover underside/seat/attachment questions.
