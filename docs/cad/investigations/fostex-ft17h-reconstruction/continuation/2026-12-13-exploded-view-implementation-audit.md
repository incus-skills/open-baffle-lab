# 2026-12-13 — Exploded-view implementation audit

## Working position

The bounded task was to establish whether the existing exploded-view implementation could be tested as an already implemented presentation, and whether it preserves authoritative assembled placements.

**Finding: the repository currently contains an exploded-view data-model scaffold, not an executable exploded-view presentation.** The complete-driver and motor/phase-plug view identifiers exist, but both definitions have empty step tuples and retain the default `status="planned"`. There is no FreeCAD presentation adapter or command wired into the top-level assembly macro. Consequently, assembled → exploded → assembled restoration, object identity/count invariance, duplicate-geometry checks and exploded-view save/reopen cannot yet be exercised as implemented behaviour.

No source geometry, component builder, parameter or assembly placement was changed in this increment.

## Ingress and source inspection

Read:
- `AGENTS.md`
- `skills/agent-handoff-continuation/SKILL.md`
- `PROJECT-STATE.md`
- `PROGRESS.md`
- `docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-13-local-assembly-execution-and-clean-handoff.md`
- `docs/cad/investigations/fostex-ft17h-reconstruction/continuation/README.md`
- `docs/cad/drivers/fostex-ft17h/freecad/assembly/README.md`
- `docs/cad/drivers/fostex-ft17h/freecad/assembly/component-inventory.md`
- `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/exploded_views.py`
- `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/placements.py`
- `docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/assembly/driver.py`
- `docs/cad/drivers/fostex-ft17h/freecad/tests/test_assembly_architecture.py`
- `docs/cad/drivers/fostex-ft17h/freecad/tests/test_driver_assembly.py`
- `docs/cad/drivers/fostex-ft17h/freecad/build_ft17h_driver_assembly.FCMacro`
- `.github/workflows/freecad-ci.yml`
- `docs/cad/FREECAD-SKILL-REFERENCE.md`

The complete PR patch and changed-file inventory were retrieved. The review in this increment was focused on assembly architecture, exploded-view source/tests, the top-level macro, inventory, continuity records and CI configuration; this is not a claim of exhaustive line-by-line review of all 76 changed files.

## Live Git and PR state

Repository: `incus-skills/open-baffle-lab`

- PR #64: open, draft; head branch `investigation/ft17h-modular-assembly`.
- Live PR head at inspection: `bbf764e42c66a560e14c2a134060a85a7e245533`.
- PR base: `investigation/ft17h-front-case-profile-scaffold`, SHA `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`.
- Compare result: head is 355 commits ahead of base, 0 behind; merge base is the base SHA above.
- User-supplied local Git head: `61689fc6f9bb04d1d9a09eedd7373b43b2d5b289`.
- Live PR head is exactly three commits ahead of that user-supplied local head and has no divergence from it. The local `origin/investigation/ft17h-modular-assembly` tracking ref shown in the user's terminal was therefore stale relative to live GitHub at inspection.
- PR diff metadata: 76 changed files, 7,093 additions, 4 deletions; PR remains draft and GitHub reports it mergeable.

Do not assume the user's local checkout contains the live PR head until it is fetched and verified. Do not merge this PR on the basis of this audit.

## Exploded-view implementation findings

### Data model

`python/ft17h/exploded_views.py` defines:
- immutable `ExplodedStep` records containing a step ID, stable component IDs and a millimetre translation;
- immutable `ExplodedView` records;
- `EXPLODED_VIEWS` entries named `complete_driver` and `motor_phase_plug_detail`;
- validation for duplicate step IDs, empty component lists and unknown component IDs;
- `component_explosion_offsets()`, which accumulates presentation translation vectors for each component across ordered steps.

Both named views currently have `steps=()`. Neither provides a sequence of component displacements. The dataclass default status remains `planned`.

### Placement helper

`python/ft17h/placements.py` contains pure-Python vector addition, translation accumulation and `presentation_translation(assembled_translation, explosion_translation)`. The latter returns a new vector and does not mutate an input. It does not operate on FreeCAD `Placement` objects or assign any object placement.

### Assembly integration

`python/ft17h/assembly/driver.py` calls the component builders, creates the assembly parent, establishes assembled placements and returns component handles/placement references. It does not import or call `exploded_views` or apply presentation offsets.

`build_ft17h_driver_assembly.FCMacro` builds the assembly and sets an axonometric view/fit-all presentation only. It exposes no exploded-view selector or command.

### Existing tests

`test_assembly_architecture.py` checks:
- accumulation of two pure translation steps for a test-only view;
- rejection of an unknown component ID.

It does not test the two named views for non-empty content, map component IDs to FreeCAD objects, alter or preserve FreeCAD placements, restore assembled state, preserve object identity/count, detect duplicate geometry, or save/reopen an exploded presentation.

The top-level assembly tests cover composition and placement hand-off, not exploded presentation. The current CI smoke tests build/save/reopen the assembled document but do not invoke an exploded-view path.

## Presentation and assembly boundary

The documented contract is correct and remains governing:
- assembled component placements are authoritative;
- exploded offsets are presentation-only;
- presentation offsets are not physical dimensions, clearances, tolerances or disassembly evidence;
- the initial data model is independent of the native Assembly workbench.

However, the source currently contains no implementation that enforces this contract in a FreeCAD document. A future adapter must make the assembled transform recoverable without reconstructing or changing component geometry. It must also prove that applying and removing presentation offsets leaves the authoritative assembled state unchanged.

No native Assembly workbench dependency is justified by the inspected source. Do not add one by default. First establish a compatible presentation mechanism in the pinned FreeCAD 1.1.3 runtime and document its object/placement semantics.

## Skillselion FreeCAD reference

Loaded the exact repository-mandated skill:
- `skill:github/awesome-copilot#freecad-scripts`

Read the bundled references:
- `references/gui-and-interface.md`
- `references/geometry-and-shapes.md`
- `references/scripting-fundamentals.md`

These are operational guidance only. No FreeCAD API implementation was written in this increment, and version-sensitive placement/presentation behaviour still requires direct testing in the pinned runtime.

## CI evidence at the inspected source head

GitHub Actions run [#49103160938](https://github.com/incus-skills/open-baffle-lab/actions/runs/49103160938) was returned for exact commit `bbf764e42c66a560e14c2a134060a85a7e245533`.

- Workflow: FreeCAD headless validation.
- Job: Devuan Freia / FreeCAD `1.1.3+dfsg-3`.
- Job conclusion: success.
- Pure-Python test step passed, including `test_assembly_architecture.py` and `test_driver_assembly.py`.
- Motor geometry smoke test passed.
- Top-level driver assembly smoke test passed, including its save/reopen assertion.
- Artifact: `freecad-1.1.3-motor-validation`, artifact ID `16671242940`, SHA-256 `2403dd25f4229cbc107d2eff85d2b16ed50872df2063ff6b3d2a9b0c191da7cc`; expires 2027-03-13.

This is exact-head CI evidence for the assembled build and the limited pure-Python exploded data-model tests. It is **not** evidence that an exploded FreeCAD presentation exists or works. The artifact is the motor/assembly validation report package, not an exploded-view validation report.

## Interactive/local evidence and tool availability

- User-reported observation retained from the preceding trace: `build_ft17h_driver_assembly.FCMacro` was executed in the user's FreeCAD GUI and the assembled model became visible in the Part Design workbench.
- User has not reported trying an exploded view.
- Exact local FreeCAD version, console diagnostics, repeat-run behaviour and local save/reopen behaviour remain unreported.
- No Neko/FreeCAD RPC tool or connected local FreeCAD instance is exposed in this session. I did not inspect or manipulate the user's local document and did not claim interactive exploded-view validation.

## Remaining uncertainties

1. Which stable component IDs should move together in each exploded view, and in what ordered sequence?
2. Which actual FreeCAD document objects correspond to all registry IDs in the complete-driver and motor/phase-plug views?
3. Which FreeCAD 1.1.3 presentation mechanism can apply temporary display offsets while preserving authoritative assembled placements and avoiding duplicate geometry?
4. How will the presentation state be cleared/restored after partial failure, repeated invocation, document recompute, save and reopen?
5. Does the carrier surround's potentially segmented topology affect presentation grouping? This remains a geometry observation, not a reason to change its construction.
6. No exploded-view offsets or physical disassembly sequence have been accepted.

## Next bounded action

Design and implement only the FreeCAD 1.1.3 presentation adapter and its focused tests after the local document/object mapping and placement semantics are established. Keep component builders untouched. The adapter must support assembled → exploded → assembled restoration, stable object identity/count, no duplicate BRep geometry, failure-safe restoration and a clearly defined save/reopen policy. First validate the mechanism in the user's live FreeCAD instance if Neko becomes available; otherwise use the pinned CI runtime and explicitly request the user's GUI execution for the final interactive check.

Stop if the chosen presentation mechanism cannot preserve the assembled placements independently, or if it requires rebuilding component geometry. Do not introduce native Assembly workbench dependencies without a demonstrated need.
