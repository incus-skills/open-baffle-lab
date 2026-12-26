# 2026-12-17 — FT17H aluminium-cover teardown-photo evidence

## Purpose and ingress

Continue the bounded cover/interface evidence investigation without changing production geometry.

Inspected on exact branch head `fc8b6d3250a9f1580a83fc58ace356934eea0434`:

- `AGENTS.md`, `skills/agent-handoff-continuation/SKILL.md`, `PROJECT-STATE.md`, `PROGRESS.md`, the current CI-runtime continuation and continuation index.
- FT17H assembly architecture and component inventory.
- Production `aluminium_cover.py`, `front_case.py`, top-level `assembly/driver.py`, cover-interface diagnostic and headless assembly smoke test.
- The Library engineering drawing and original teardown photographs listed below.
- Current PR #64 metadata, branch comparison, latest exact-head Actions run and its uploaded validation artifacts.

The preferred Skillselion FreeCAD Scripts skill was not needed for this increment: no FreeCAD API, macro or builder code was edited. No local FreeCAD GUI/Neko MCP/RPC connection was available; no local document inspection is claimed.

## Source artifacts inspected

| Library image | SHA-256 | Role |
|---|---|---|
| `fostex_FT17H.png` | `9e0624ff60d30e6f89736bf28e9b6fef20d3137a19aba07ed5d5a99d7cc79ed1` | Dimensioned top view and side elevation |
| `fostex_ft17h-ldsound.ru-3.jpg` | `33a23d54503dc16ae780402a76e174f24094eeb578e7bdebd8845efed1e1aca6` | Two assembled views and loose annular component |
| `fostex_ft17h-ldsound.ru-4.jpg` | `91938eacd2ac3f449af4f4d3282a81abb906db5840bbffe93042423662bf1f1e` | Disassembled front assembly, loose annular component and separate screws |
| `fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg` | `2c61ea907cfc21ad1a7a0855ff8d9bc30de8af2a88ef7a6f05130c674ced7bdd` | Exposed front-case/horn face with internal and outer fixing patterns |

The original files remain in the user's Library; they were materialized only for inspection. They were not recompressed or added to the repository.

## Direct observations

1. The teardown views show a bright annular metal component physically separate from the main front assembly.
2. A separate assembled example shows a visually corresponding bright annulus installed around the central horn opening.
3. With the annulus absent, three internal fixing positions are visible around the horn passage. These are distinct from the four outer flange fastener positions.
4. The loose annulus has a continuous annular planform and a broad exposed face. The views are face-on or oblique; they do not provide a calibrated edge-on section or reveal the underside.

## Interpretation boundary

- **Supported:** the CAD should retain the aluminium cover as a distinct annular component. The teardown views support its broad role as a cover over the three internal fixing positions, around the central horn opening.
- **Not established:** whether it is bonded, press/interference fitted, mechanically retained or simply seated; the exact mating land; underside topology; sheet versus machined construction; actual wall/material thickness; edge radii and tolerances.
- **Not a dimensional source:** no millimetre values were derived from image proportions. The drawing-defined Ø65 / 49.5 mm relationships remain separate from qualitative photo correspondence.
- The 0.5 mm normal-offset return in the current builder remains `provisional_placeholder`. The existing CAD inner annular closure is a fact about the builder topology, not proof of the physical underside section.

## Axial datum consistency correction

The current production source and CI report use the operator-confirmed 49.5 mm horn-mouth-to-rear-case surface dimension and calculate 0.1 mm horn-mouth projection beyond the cover rear reference face. The former 1.0 mm projection is superseded historical evidence. Two documentation locations still stated the old 1.0 mm placement as active:

- `freecad/assembly/component-inventory.md`
- `freecad/assembly/README.md`

Both were corrected to the 0.1 mm calculated projection and to identify the 1.0 mm value as superseded. No parameter, placement or geometry changed.

## Repository changes

- `docs/cad/drivers/fostex-ft17h/aluminium-cover-section.md`: added source hashes, observations, evidence boundaries and next evidence requirement; clarified that internal fasteners are visible beneath the removed cover region, without inferring their seats.
- `docs/cad/drivers/fostex-ft17h/freecad/assembly/component-inventory.md`: corrected stale 1.0 mm horn projection statement to 0.1 mm calculated.
- `docs/cad/drivers/fostex-ft17h/freecad/assembly/README.md`: corrected stale axial datum narrative and added teardown evidence summary.
- No component builder, test, parameter, assembly placement or production geometry changed.

## Exact-head CI before documentation-only changes

- Branch head: `fc8b6d3250a9f1580a83fc58ace356934eea0434`.
- PR #64 exact-head Debian run [#49953108866](https://github.com/incus-skills/open-baffle-lab/actions/runs/49953108866): **success**.
- Job: Debian Testing / FreeCAD `1.1.3+dfsg-3`. All steps passed: container initialization, pure-Python motor/voice-coil interface tests, motor geometry smoke, aluminium-cover smoke, horn/phase-plug smoke, complete-driver assembly smoke, cover-interface diagnostic and artifact upload.
- Artifact #17068794387, digest `sha256:f12556ea8976a2f97f84ead6cc70af7ae1f8a4987e015b15035cac61c7c1b58e`, downloaded and inspected. It contains assembled and exploded FCStd documents plus component, assembly and cover diagnostic reports. Cover, motor, horn/phase-plug and assembly reports all record `validation=passed` and `save_reopen=passed`.
- The assembly report records 49.5 mm horn-mouth-to-rear-case distance, zero residual and 0.1 mm calculated projection. It also records successful exploded presentation and persistence checks.
- The cover diagnostic still reports ~14.220 mm³ common volume between the cover and horn passage. This remains a BRep overlap, not an accepted physical interface or bond criterion. Cover/flange common volume remains zero with near-zero distance. No acceptance criteria are defined.

## PR and branch relationship at inspected head

- PR #64 is open and draft, targeting `investigation/ft17h-front-case-profile-scaffold`.
- Compare: 775 commits ahead, 0 behind. The base is an ancestor; this is a stacked integration branch, not merge approval.
- Exact branch head at the start of this increment: `fc8b6d3250a9f1580a83fc58ace356934eea0434`.
- The documentation commits in this increment are recorded in Git history and the final exact head/CI result must be appended after the documentation writes complete.

## Next bounded action

Wait for the exact-head Debian CI run triggered by these documentation-only changes. If it passes, proceed to an evidence-gated search for an edge-on/underside photograph, manufacturer section drawing or physical measurement of the loose annulus and its seat. Do not alter the cover builder until that evidence resolves whether the current shallow-cap/0.5 mm return represents the physical component. Devuan manual dispatch and local GUI inspection remain separate outstanding checks.

## Documentation commit identities and exact-head validation

Documentation commits for this increment:

- Cover section photo evidence: `8a34d964a230466f9ca35f7b473839e0dcc2ba80`.
- Component inventory axial correction: `ab2ee30cc99fda533bb7eb2b989b17b158f2022e`.
- Assembly architecture correction/evidence: `074861262b679ac9c718bc9989c68707d174c9bf`.
- This continuation record: `cd327346c7f9c8bced0118882f57e22d1d2d570e`.
- Progress trace: `3b5063119aa3e399d7888127b6efa436d9a86d1c`.
- Continuation index: `eaf84727c5f068e6d6bad709e0d56dfdf8cb820a`.

The exact current PR head `eaf84727c5f068e6d6bad709e0d56dfdf8cb820a` passed Debian Testing / FreeCAD `1.1.3+dfsg-3` run [#49965736200](https://github.com/incus-skills/open-baffle-lab/actions/runs/49965736200). All workflow steps passed, including container initialization, pure-Python tests, motor, cover, horn/phase-plug, complete assembly, cover-interface diagnostic and artifact upload.

Artifact #17075794057 (digest `sha256:21cf778993941bd5ba8f6bde4a72fd538dbf73b77b12d26ce9e3b14b538bb6ce`) was downloaded and inspected. The motor, cover, horn/phase-plug and assembly JSON reports all record `validation=passed` and `save_reopen=passed`. The assembly report confirms 49.5 mm horn-mouth-to-rear-case distance, 0.1 mm calculated cover projection, 19 exploded presentation moves and successful exploded restore/save/reopen. The cover-interface diagnostic confirms the builder's existing 0.5 mm inner closure and records ~14.220 mm³ cover/horn common volume; that overlap remains a diagnostic BRep relationship, not a physical fit/bond acceptance result.

Compare from the prior code-validation head `fc8b6d3250a9f1580a83fc58ace356934eea0434` to this documentation head shows six documentation-only commits and changes to no builder, test or workflow source. PR #64 remains open/draft and stacked on `investigation/ft17h-front-case-profile-scaffold`; it is not approved for merge. Local GUI/Neko inspection and Devuan manual-dispatch validation remain outstanding.

The next bounded action remains evidence-gated: obtain an edge-on/underside image, authoritative section or physical measurement of the loose annulus and its seat. Do not alter the production cover builder from face-on photographs alone.
