# 2026-12-15 — Exploded presentation exact-head validation and report serialization repair

## Working position

This increment establishes the existing exploded-view implementation and validates its complete runtime path on the current PR #64 source head. It does not change component construction geometry, component parameters, canonical assembled placements, or presentation offsets.

Repository: `incus-skills/open-baffle-lab`  
Branch: `investigation/ft17h-modular-assembly`  
PR: [#64](https://github.com/incus-skills/open-baffle-lab/pull/64)

## Ingress and source inspection

Re-read at the live branch head:

- `AGENTS.md`
- `skills/agent-handoff-continuation/SKILL.md`
- `PROJECT-STATE.md`
- `PROGRESS.md`
- `2026-12-13-local-assembly-execution-and-clean-handoff.md`
- Continuation index
- `docs/cad/drivers/fostex-ft17h/freecad/assembly/README.md`
- `docs/cad/drivers/fostex-ft17h/freecad/assembly/component-inventory.md`
- `python/ft17h/assembly/driver.py`
- `python/ft17h/exploded_views.py`
- Exploded-view macros, restoration macro, pure-Python architecture tests and headless assembly smoke test.

The installed Skillselion skill `skill:github/awesome-copilot#freecad-scripts` was loaded. Its `SKILL.md`, `references/scripting-fundamentals.md`, `references/gui-and-interface.md` and `references/parametric-objects.md` were read. These support the use of document-object placements, persistent placement properties and document save/reopen operations; repository sources and the pinned runtime remain authoritative.

The component inventory confirms separate builder ownership for flange, aluminium cover, front case/horn, rear housing, phase plug, motor, carrier surround, voice coil, terminal PCB and fastener references. No component was redrawn or replaced.

## Exploded implementation found

The feature was already implemented, not merely specified:

- `python/ft17h/exploded_views.py` defines populated provisional `complete_driver` and `motor_phase_plug_detail` presentations.
- The module captures canonical placements in persistent `FT17H_AssembledPlacement` properties, restores those placements before switching views, applies presentation-only translations, and can restore an exploded FCStd after reopening.
- `assembly/driver.py` exposes a stable-ID-to-existing-builder-object presentation map. The map creates no geometry and does not transfer component ownership to the assembly layer.
- `build_ft17h_exploded_driver_assembly.FCMacro`, `build_ft17h_motor_phase_plug_detail.FCMacro` and `restore_ft17h_driver_assembly_presentation.FCMacro` are the interactive entry points.
- No native Assembly workbench dependency is introduced.

The complete-driver view moves existing component objects for display. The detail view retains the required horn-facing-to-motor-facing order: dome, cardboard carrier surround, former, motor front plate. The phase-plug assembly remains a distinct horn-facing component. The winding-clearance envelope follows the former and is not treated as an additional physical part.

All offsets remain illustrative presentation translations, not physical extraction distances, clearances or dimensional evidence.

## Test and failure diagnosis

### Initial exact-head failure

Run [#49538263684](https://github.com/incus-skills/open-baffle-lab/actions/runs/49538263684) ran on source head `3a5e0d3d5712b2acce7ac84f449e02054eeef2e4` and failed while constructing the final JSON report. The report attempted to read three metric names that were not present in the captured `validation_metrics` dictionary.

The job log and source sequence establish that the assembly smoke had already completed:

- complete-driver presentation application and expected translation checks;
- document object-name inventory invariance;
- BRep volume invariance;
- motor/phase-plug detail switching and stack identity/order checks;
- switch back to complete-driver presentation;
- exploded FCStd save;
- restoration of canonical assembled placements;
- assembled FCStd save/reopen and persisted object inspection;
- exploded FCStd reopen and restoration of assembled placements.

The exception occurred at the subsequent report-writing stage. It was a report serialization/test-contract defect, not an exploded-placement or BRep failure.

### Narrow correction

Commit `e3af1e81e94a7f2888d7f7866ffd3ec28f9ff7d7` adds the three expected drawing-implied axial metrics to the already captured plain-data report dictionary:

- `horn_to_rear_case_drawing_implied_mouth_z_mm`
- `drawing_implied_horn_protrusion_from_cover_mm`
- `user_confirmed_vs_drawing_implied_protrusion_conflict_mm`

They reuse the existing calculations. No geometry, component builder, placement, exploded offset or test assertion was changed or weakened.

## Exact-head validation

Run [#49584369400](https://github.com/incus-skills/open-baffle-lab/actions/runs/49584369400) completed successfully on exact head `e3af1e81e94a7f2888d7f7866ffd3ec28f9ff7d7`.

Environment: Devuan Freia, FreeCAD `1.1.3+dfsg-3`.

All workflow steps passed, including pure-Python tests, motor geometry, aluminium-cover smoke, horn/unified phase-plug smoke, top-level assembly smoke, report-only cover interface diagnostic and artifact upload.

Artifact: [#16901692639](https://github.com/incus-skills/open-baffle-lab/actions/runs/49584369400/artifacts/16901692639)

The downloaded artifact was inspected. It contains the assembled and exploded FCStd files and `driver-assembly-validation-report.json`. The report records:

- 26 direct assembly members;
- 26 persisted assembly members and 26 persisted objects;
- 23 solid-bearing objects;
- 19 objects moved in the complete-driver presentation;
- successful motor/phase-plug detail view switching;
- successful assembled placement restoration and exploded save/reopen restoration;
- successful canonical assembled save/reopen;
- `validation: passed` and `save_reopen: passed`.

The aluminium-cover report records one valid solid, 0.5 mm wall parameter and successful save/reopen. The 0.5 mm value remains a provisional construction parameter, not a physical measurement.

These are headless CI results. They establish the reversible placement adapter and persistence path in the pinned runtime; they do not establish visual usefulness, physical disassembly paths, physical fit, collision conformance or manufacturing suitability.

## Drawing datum evidence retained

The assembly report preserves the conditional interpretation of the 49.5 mm drawing dimension:

- If it references the horn-mouth datum, the drawing-implied mouth coordinate is Z = -8.0 mm and the implied projection from the cover reference is approximately 0.1 mm.
- This differs by approximately 0.9 mm from the user-confirmed 1.0 mm horn projection.
- If the 49.5 mm dimension references the aluminium-cover surface instead, the existing model's cover-reference-to-rear-case distance is approximately 49.4 mm, a 0.1 mm difference.

The calibrated raster record identifies two central profile edges separated vertically by approximately 0.803 mm and radially by approximately 1.53 mm. The dimension extension aligns with the upper profile edge, but the component identity of that edge is not explicitly labelled. This supports a provisional endpoint mapping; it does not yet justify changing the horn placement or promoting the raster estimate to a drawing-defined dimension. Preserve the user-confirmed 1.0 mm projection and the unresolved endpoint identity separately.

## Live GitHub state

Rechecked after the validation correction:

- PR #64 remains open and draft.
- Head branch: `investigation/ft17h-modular-assembly`.
- Exact head: `e3af1e81e94a7f2888d7f7866ffd3ec28f9ff7d7`.
- Base branch: `investigation/ft17h-front-case-profile-scaffold`.
- Base SHA: `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`.
- PR #62 targets `main` at base SHA `6a78f5720005bcf02210b891b5c81f4d1772b49d`; its head is exactly the PR #64 base SHA.
- GitHub comparison of PR #64 base to head reports 735 commits ahead, 0 behind, and the base SHA as merge base.
- PR #64 reports 102 changed files, 13,071 additions and 4 deletions.

The base relationship is linear and stacked on PR #62. The complete 102-file stacked diff has not yet received its final integration review. No merge or retargeting was performed.

## Interactive tooling boundary

No Neko MCP or FreeCAD RPC tool is exposed in the current connected tool set. No claim is made that the user's local document was inspected, that either exploded macro was run in the user's GUI, or that local visual presentation was accepted. The earlier user-reported assembled model remains separate evidence; local exploded-view visual inspection is outstanding.

## Remaining uncertainties

- Visual spacing, occlusion, framing and usefulness of both exploded presentations in the user's local GUI remain unobserved.
- The 49.5 mm dimension endpoint still needs explicit component-surface correspondence; do not move the horn or change cover/horn geometry merely to force the two conditional interpretations to agree.
- Magnet/back-plate/pole-piece lower termination, physical fastener details, terminal metal gauge/joints and other inventory-listed unresolved features remain unresolved.
- Full PR integration review remains outstanding; PR #64 must remain draft/unmerged until all merge conditions are satisfied.

## Bounded next action

Register the two calibrated lateral profile contours against the actual cover and horn meridian BReps in a common radial/axial coordinate system. Identify which contour belongs to the cover and which to the horn before changing any construction source or axial placement. In parallel, the user can visually exercise the two existing exploded-view macros and restoration macro in the local FreeCAD GUI; no local result is assumed here.


---

## Follow-on: authoritative two-bevel section used for meridian diagnostic

### Stale diagnostic identified

The prior `cover_horn_meridian_boundary_minimum` report reconstructed a simplified one-bevel cover profile directly from dimensions. That profile no longer represented the promoted production builder's two-bevel, mitered cap. Its reported 1.3373 mm minimum was therefore not a valid measurement of the current production cover boundary.

The smoke test now obtains `section_profile` from the aluminium-cover builder handle and applies the cover body's assembly Z placement once. No component builder, section parameter, BRep, assembly placement or acceptance assertion changed.

Correction commit: `fa524d496bc06f1744b119a91a1323941ad1f974`.

### Exact-head validation

Run [#49585768959](https://github.com/incus-skills/open-baffle-lab/actions/runs/49585768959) passed on exact head `fa524d496bc06f1744b119a91a1323941ad1f974`, under Devuan Freia / FreeCAD `1.1.3+dfsg-3`.

Artifact [#16901359128](https://github.com/incus-skills/open-baffle-lab/actions/runs/49585768959/artifacts/16901359128) was downloaded and inspected. It records:

- ten cover meridian vertices from the builder's actual section profile;
- 2-D meridian minimum distance: 0.5077651123118974 mm;
- independent 3-D production-cover/horn-passage BRep minimum distance: 0.5077651123118953 mm;
- production cover and independently constructed full-cap candidate coincide (zero minimum distance; common volume 1976.180977551377 mm³);
- production cover remains one valid solid;
- exploded-view validation remains passed: 26 assembly members, 26 persisted members, 23 solid-bearing objects, 19 moved objects, detail-view switch passed and exploded save/reopen restoration passed.

The two-dimensional and three-dimensional distances now agree to numerical precision. The former 1.3373 mm result is withdrawn. The 0.507765 mm value is a geometric boundary separation, not a physical-fit acceptance or a confirmed mating clearance. The drawing must identify the intended mating surfaces before it is interpreted as a functional gap.

## Follow-on: lateral-drawing endpoint registration

The source image `fostex_FT17H.png` was inspected directly at 1385 × 626 pixels. The previously recorded independent calibrations remain:

- vertical: 6.2266 px/mm;
- horizontal/radial: 5.8786 px/mm, with approximately ±1.3% scale uncertainty.

Additional registration observations:

- The upper central horizontal profile line spans approximately 248 px, or 42.19 mm at the horizontal calibration. This is close to the horn-mouth outside diameter of 41.6 mm (40.0 mm bore plus 0.8 mm radial land on each side).
- The lower inner annular line spans approximately 8 px radially, or 1.36 mm, close to the cover builder's 1.3 mm provisional top-land width.
- The 49.5 mm dimension extension is aligned with the upper central line, not the lower annular line.
- The upper line's radial extent and the separate lower annular land therefore support a provisional mapping in which the upper line is the horn-mouth land and the lower line is the cover's inner land. This is stronger geometric correspondence than the alternative cover-surface endpoint mapping, but the drawing does not label the two lines by component.

Under that mapping, the labelled 49.5 mm dimension references the horn mouth. The drawing-implied mouth coordinate remains Z = -8.0 mm, while the current assembled mouth is Z = -8.9 mm. The model's mouth-to-rear-case distance is 50.4 mm, leaving the 0.9 mm conflict with the drawing. The corresponding drawing-implied projection from the cover reference is 0.1 mm, versus the user-confirmed 1.0 mm projection.

The alternative interpretation (49.5 mm to the cover surface) would make the model's 49.4 mm cover-to-rear-case distance agree within 0.1 mm, but it does not fit the upper line's approximately 41.6 mm diameter correspondence as well. This remains an image-derived interpretation, not a new drawing-defined fact.

No geometry or parameter has been changed. Preserve the user-confirmed 1.0 mm projection and drawing-defined 49.5 mm dimension as separate constraints until the user decides which is to govern. Do not silently move the horn mouth or change the rear-case datum.

## Current live state and next action

The branch head at this record update is `fa524d496bc06f1744b119a91a1323941ad1f974`. PR #64 remains open and draft, stacked on PR #62. Run #49585768959 is green on this source head.

No Neko MCP or FreeCAD RPC connection is available in this session. The user's local GUI has not been inspected; visual spacing, occlusion and framing remain unverified.

**The next action requires one genuine operator decision:** should the drawing's 49.5 mm horn-mouth-to-rear-case dimension govern (implying approximately 0.1 mm projection), or should the user-confirmed 1.0 mm horn projection govern with the 0.9 mm drawing discrepancy retained? Until that choice is made, no axial geometry change is justified. Afterward, run both existing exploded-view macros and the restoration macro in the local FreeCAD GUI when available, and record those observations separately from headless CI.
