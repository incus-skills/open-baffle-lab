# 2026-12-14 — Horn-mouth annular face boundary and exact-head validation

## Working position

This increment began by establishing the live PR/repository state before editing geometry. It remains on PR #64, branch `investigation/ft17h-modular-assembly`. PR #64 remains open, draft and unmerged. No merge, rebase, force-push or base-branch change was performed.

## Mandatory ingress and sources inspected

Inspected:
- `AGENTS.md` and the PR #64 source/continuation policy.
- PR #64 metadata, complete changed-file inventory, current diff metadata, PR #62 metadata and the branch comparison.
- `components/front_case.py`, `tests/headless_horn_phase_plug_smoke.py`, `tests/headless_driver_assembly_smoke.py`.
- `assembly/driver.py`, `exploded_views.py`, `placements.py`, the exploded/restore macro entry points and `.github/workflows/freecad-ci.yml`.
- Exact-head FreeCAD CI run #572 and #573 job steps, failure logs and artifact listings.

Loaded Skillselion skill `skill:github/awesome-copilot#freecad-scripts` and read `references/geometry-and-shapes.md`. The official FreeCAD PartDesign Revolution documentation confirms the feature has a `Refine` Boolean property; the PartDesign Refine option removes redundant edges. References:
- https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/PartDesign_Revolution.md
- https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/PartDesign_Pad.md

The skill is operational guidance only. The pinned FreeCAD 1.1.3 CI runtime remains the compatibility authority for this change.

No Neko MCP connection or local FreeCAD RPC tool was available in this session. The user's local FreeCAD instance/document was not inspected or modified. No local GUI observations are claimed.

## Repository and stacked PR state at completion

- PR #64: open, draft, unmerged; head `055c81a936c1b7e39eddbefeefeae344fe302fcf`.
- PR #64 base: `investigation/ft17h-front-case-profile-scaffold`, SHA `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`.
- PR #62 remains open and targets `main`; its head is the PR #64 base SHA above.
- Branch comparison: 680 commits ahead, 0 behind; merge base equals the PR #64 base SHA.
- PR #64 remains mergeable according to GitHub metadata, but CI and the complete diff review are not complete. Do not merge.

## Horn-mouth topology diagnosis

At starting head `358e0f3d78a9ebbe5477db17e6da84614d89d2fd`, the builder's meridian closed directly from the tractrix mouth radius 20.0 mm to the outer mouth radius 21.6 mm. The standalone horn smoke test accepted the combined planar annulus:
- Combined face area: 209.104407 mm².
- Radial span: 20.0–21.6 mm (1.6 mm total).

The assembly test instead derives the intended distinct 0.8 mm radial land from:
- Tractrix mouth radius: 20.0 mm (Ø40 mm preliminary/raster-derived).
- Wall offset: 0.8 mm (user-confirmed first-pass assumption).
- Wall outer radius: 20.8 mm.
- Land outer radius: 21.6 mm.
- Land face area: 106.562823 mm².
- Adjacent wall-top annulus area: 102.541584 mm².

The 0.8 mm land is not an additional measured dimension; it remains the user's confirmed radial land width. The Ø40 mm mouth remains provisional. No tractrix dimensions, mouth/throat dimensions, wall thickness, axial placements or outer envelope were changed in this increment.

## Source/test commits and exact CI results

1. Starting head: `358e0f3d78a9ebbe5477db17e6da84614d89d2fd`.
   - Run #572: https://github.com/incus-skills/open-baffle-lab/actions/runs/49403319705
   - Result: failed at the first horn-mouth annular-land assertion in the top-level assembly smoke test. The pure-Python, motor, cover and targeted horn/phase-plug stages passed. The PCB placement/edge-relief probes were passed before the horn assertion.
   - Artifact #16813647389, `freecad-1.1.3-motor-validation`, 122,464 bytes, not expired: https://github.com/incus-skills/open-baffle-lab/actions/runs/49403319705/artifacts/16813647389
   - Artifact includes motor, aluminium-cover and horn/phase-plug FCStd smoke documents and JSON reports. The top-level assembly FCStd/report was not produced because the run stopped before assembly save/reopen.

2. Commit `e231fdb0605a7a45f109a115e3cab27467d8d566` — added a collinear intermediate meridian vertex and changed the standalone horn smoke test to require distinct wall-top and land faces.
   - Run #573: https://github.com/incus-skills/open-baffle-lab/actions/runs/49407516784
   - Result: failed in the targeted horn smoke test. Pinned FreeCAD 1.1.3 still merged the two coplanar regions into one face of 209.104407 mm². The assembly smoke stage was skipped. This disproved the assumption that an intermediate collinear sketch vertex alone preserves the separate BRep faces.
   - Artifact #16815968070, `freecad-1.1.3-motor-validation`, 27,679 bytes, not expired: https://github.com/incus-skills/open-baffle-lab/actions/runs/49407516784/artifacts/16815968070

3. Commit `0a36f120ea4d8bb82071b7fe5c466c3ce9ed7e56` — set `PartDesign::Revolution.Refine = False` to preserve the meridian's circular boundary rather than allowing FreeCAD's default refinement to merge adjacent coplanar faces.
   - Run #574 was cancelled by the subsequent exact-head update while still in the pinned FreeCAD installation stage. No geometry test result is claimed for #574.

4. Commit `055c81a936c1b7e39eddbefeefeae344fe302fcf` — added an explicit runtime guard that fails clearly if the pinned Revolution feature lacks the documented `Refine` property.
   - Exact-head run #575: https://github.com/incus-skills/open-baffle-lab/actions/runs/49407932945
   - At the time of this trace, run #575 was pending/in progress in the Devuan Freia / FreeCAD 1.1.3 job, at the pinned FreeCAD installation stage. No pass/fail or artifact is yet claimed for this head.

## Exploded presentation and persistence boundary

The source already contains two named provisional exploded presentations and a reversible adapter:
- `capture_assembled_placements` persists each mapped object's canonical assembled placement.
- `apply_exploded_view` restores the canonical placement before applying a named presentation offset.
- `restore_assembled_placements` and `restore_document_presentation` restore the assembled state.
- The adapter changes document-object placements, not component geometry, and has no native Assembly workbench dependency.

The top-level smoke test checks object identity, unchanged shape volumes, complete-driver/detail-view switching, assembled restoration, saving the exploded FCStd, reopening it and restoring assembled placements, and saving/reopening the canonical assembly FCStd.

These checks are present in source but have not yet been reached by a passing exact-head run in this increment. Run #572 failed before the exploded-view stage; run #573 failed in the targeted horn stage and skipped the assembly test. Do not report exploded runtime or full-assembly save/reopen as passed until a successful exact-head run produces its report and FCStd artifacts.

## Motor evidence boundary retained

No motor geometry was edited. The current preliminary relationship remains:
`bore_ID = pole_piece_OD + 2 * radial_gap_clearance`.
Current preliminary values remain pole OD 13.3 mm, radial clearance 1.45 mm, bore ID 16.2 mm and front-plate depth 3.0 mm. The magnet, back plate and pole-piece lower axial termination remain unresolved. The #572 motor artifact reports bore ID 16.2 mm and radial clearance 1.45 mm and records motor smoke save/reopen as passed; it is not full magnetic-circuit or physical validation.

## Changes in this increment

- `components/front_case.py`: added the intermediate mouth-radius vertex to the meridian profile; disabled Revolution refinement to preserve the distinct annular face boundary; added a guard for the `Refine` property.
- `tests/headless_horn_phase_plug_smoke.py`: now checks for separate wall-top and 0.8 mm land annuli, rather than accepting the combined 1.6 mm annulus.
- No component builder was modified to accommodate exploded presentation.
- No assembled placement or presentation offset was changed.
- No provisional value was promoted to a measurement.
- No tests or assertions were weakened.

## Remaining uncertainties and limitations

- Exact-head run #575 has not completed; whether `Refine=False` preserves the required annular face split in FreeCAD 1.1.3 remains unverified.
- Full assembly smoke, exploded-view switching, exploded FCStd save/reopen/restore and canonical assembly save/reopen remain unverified on the current head.
- No local interactive FreeCAD/Neko observation was possible.
- The 1.0 mm horn projection versus the 49.5/38.5 mm axial drawing relationship remains an existing 0.9 mm conflict; not changed here.
- Rear motor/magnet/back-plate geometry, lower pole termination, physical fit, electrical continuity and acoustic validation remain unresolved.
- PR #64's complete diff has not been fully reviewed; this increment reviewed the relevant source, tests, CI workflow and presentation architecture only.

## Bounded next action

Poll exact-head run #575 and inspect its job result and artifact. If the horn-land smoke passes, verify that the top-level assembly stage reaches and passes exploded-view switching plus both FCStd save/reopen paths, then inspect the resulting JSON and documents. If it fails, use the exact pinned-runtime face diagnostics to correct the BRep topology or test contract without weakening assertions. Keep PR #64 draft and unmerged until the complete diff, exact-head CI, local interactive assembly and exploded presentation have all been reviewed.


## Follow-on: top-level assembly reaches terminal-reference report boundary

After the preceding trace checkpoint, run #575 was retried as attempt 2 against exact code head `055c81a936c1b7e39eddbefeefeae344fe302fcf`:
- Run #575 attempt 2: https://github.com/incus-skills/open-baffle-lab/actions/runs/49407932945
- Result: failed in the top-level assembly smoke test after all preceding component stages and the assembly's geometry/interface assertions completed. The failure was a `KeyError: 'terminal_rivet_head_diameter'` while assembling validation metrics.
- The artifact #16816634087 contains the three component smoke FCStd documents/reports; no top-level assembly FCStd/report was emitted because report capture failed before the exploded/persistence stages.
- The exact source review found that `terminal_pcb.build()` resolved and used `terminal_shoulder_length`, `terminal_tip_chamfer`, `terminal_rivet_head_diameter` and `terminal_rivet_head_height`, but omitted those values from the returned `references` mapping. The assembly test correctly expected these builder-resolved parameters to be available there; this was a builder-handle contract omission, not a geometry failure.

Commit `4a591f7c5b0c252b39d370cb0f97c5af0b93ff55` adds those four existing resolved values to the PCB builder's returned `references` mapping. It does not change any geometry, default parameter, evidence status, or placement. The existing assembly test then exercises the returned values and records the provisional rivet head dimensions and blade detail; no assertion was relaxed.

Exact-head run #577 was triggered for commit `4a591f7c5b0c252b39d370cb0f97c5af0b93ff55`:
- https://github.com/incus-skills/open-baffle-lab/actions/runs/49411938962
- At this trace update it is queued/in progress during the pinned FreeCAD installation stage; no result is claimed.

The top-level assembly test's subsequent exploded-view switching, restoration, exploded FCStd save/reopen and canonical assembly FCStd save/reopen remain unverified until #577 completes. PR #64 remains open, draft and unmerged. Local FreeCAD/Neko remains unavailable in this session; no local document inspection or modification is claimed.

## Bounded next action

Poll exact-head run #577. If the report stage passes, inspect the assembly smoke report and both FCStd artifacts to confirm exploded presentation and persistence checks actually ran and passed. If another failure occurs, diagnose the missing contract or actual geometry boundary from exact-head logs without weakening tests. Keep the PR draft and unmerged; full diff review and local interactive validation remain outstanding.
