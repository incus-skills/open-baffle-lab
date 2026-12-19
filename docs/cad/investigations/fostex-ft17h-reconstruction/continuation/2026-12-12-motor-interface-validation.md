# 2026-12-12 — Motor through-bore and voice-coil interface validation

## Working position

- Repository: `incus-skills/open-baffle-lab`
- PR: [#64 — Establish modular FT17H assembly and exploded-view architecture](https://github.com/incus-skills/open-baffle-lab/pull/64)
- Working branch: `investigation/ft17h-modular-assembly`
- Initial motor/fit validation head: `d41551616735ac8239c56bb08c3a6fe6524b12c6`
- Latest through-bore probe validation head: `c28319f806a264b558fabd5aa00c709c70415f7c`
- PR base: `investigation/ft17h-front-case-profile-scaffold`
- Base SHA: `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`
- Branch comparison at this check: 294 commits ahead of the PR base, 0 behind.
- PR #64 remains open and draft.

PR #64 is intentionally stacked on PR #62. PR #62 remains open/draft, with `investigation/ft17h-front-case-profile-scaffold` targeting `main`. At this check the base branch had diverged from current `main` (95 ahead, 1 behind). Do not merge PR #64 independently of reviewing/integrating its base relationship. No merge or rebase was performed.

## Source and policy inspection

Re-read the repository ingress policy, clean-session handoff and current PR description. Inspected the motor, carrier-surround, voice-coil, motor/voice-coil assembly, front-acoustic-stack and fit-contract modules, the headless test, the relevant pure-Python tests and the pinned CI workflow.

Loaded the Skillselion `freecad-scripts` skill for FreeCAD Python API guidance. Its general BRep/recompute/save/reopen guidance was used as operation reference; repository builders and evidence records remained authoritative.

No local FreeCAD executable or Neko/FreeCAD MCP connection was available. A local Git clone attempt failed because this environment could not resolve github.com. Repository inspection and commits were therefore performed through GitHub. No interactive FreeCAD viewport inspection is claimed.

## Corrections made

1. **Closed-document wrapper use in the headless test.** The earlier smoke test closed its source document and then dereferenced its deleted Python wrappers while creating the JSON report. It now captures and checks the reopened document's shapes and critical interface metrics. It also checks the single-solid through-bore, pole-piece non-intersection and axial datum after reopening.
   - `5406dbb076fa5eb600b839fc8702b56c8258383d` — persistence/report correction.
2. **CI must prove that the report exists.** Added pure-Python motor/voice-coil and architecture tests, and made the workflow require a non-empty, parseable JSON report with successful validation and save/reopen fields. This prevents FreeCAD's macro runner from hiding a Python exception behind a successful process exit.
   - `e1e29bdb2331b8585df5e96d1bb237a8a4a311a4` — test step and report gate.
3. **Python package-name collision.** `ft17h/interfaces.py` shadowed the sibling `ft17h/interfaces/` directory, preventing imports of `ft17h.interfaces.voice_coil_gap`. Moved the interface catalogue into `interfaces/__init__.py` and removed the colliding module, preserving `from ft17h.interfaces import INTERFACES`.
   - `8133d226ab7ca8438cc7626099f4424befe9734b` — create package initializer.
   - `be222c09b3986d99abdd8813c16fe507d17ad93e` — remove shadowing module.
4. **Axial end is derived, not independently authoritative.** Removed the stale `gap_axial_end=3.5 mm` default. The resolved gap end now derives from `front_plate_depth`; a conflicting independent override is rejected. A resolved motor parameter mapping may be passed back through the resolver only when its supplied end equals the authoritative front-plate depth.
   - `88309f152fc020dcac3d483cd2041ee0cb5a430d` — derived axial datum.
   - `0cc0c7f8689ae4144dd4013daa80f8fd2d442f1c` — regression test for independent override rejection.
   - `feac560401c872ffe3c4d7530861783f0111e50b` — architecture test uses the resolved bore diameter rather than a nonexistent raw default.
   - `bcece095fffd9579a1cda1ff51ab5dba81aa047d` — include architecture regression in CI.
   - `7698b586506492056fc5c824dde1eb2438fb95cd` — allow equal resolved axial datum to flow into the carrier-surround resolver.
5. **Final test-harness cleanup.** Removed a final `doc.recompute()` after the source document had already been closed. This removed a post-report exception and allowed the macro to terminate cleanly.
   - `d41551616735ac8239c56bb08c3a6fe6524b12c6`.

No motor dimensions or component shapes were changed in this validation increment. The motor builder remains the geometry owner; the carrier-surround builder consumes its shared recess and relief parameters; assembly code remains responsible for placement and interface composition.

## Validation result

**Validation status:** passed.

The latest PR-triggered workflow passed on the validated head:

- Run: [49026273091](https://github.com/incus-skills/open-baffle-lab/actions/runs/49026273091)
- Job: `150799406492`
- Environment: pinned Devuan Freia image `sha256:a791e5afea5a3c33e0d2905790fc555b8d64e6d5a1bcac5bb0dfaa932cc71ba1`
- FreeCAD package: `1.1.3+dfsg-3`
- Runtime: FreeCAD 1.1.3 revision 20260725; Python 3.14.10; OCCT 7.9.2+dfsg-5
- Pure-Python tests: **16 passed**
- Headless FreeCAD test: **PASS**
- Workflow conclusion: **success**
- Artifact: [16639037724](https://github.com/incus-skills/open-baffle-lab/actions/runs/49026273091/artifacts/16639037724)

The downloaded artifact was inspected. It contains `motor-validation-report.json`, `FT17H_motor_surround_smoke.FCStd` and the OpenCASCADE library record. The FCStd archive contains BRep shape entries and the expected identities for the front plate, annular land, pole piece, gap void, outer-gap boundary, C/D tangent datums, central registration markers and carrier surround.

### Observed geometry and interface metrics

| Check | Result |
|---|---:|
| Front-plate valid solid count | 1 |
| Front-plate volume | 6961.125293861 mm³ |
| Pole-piece valid solid count | 1 |
| Pole-piece axial bounds | -1.0 to 3.0 mm |
| Front-plate inner-face datum | 3.0 mm |
| Pole-piece top datum | 3.0 mm |
| Pole-piece/front-plate common volume | 0.0 mm³ |
| Reopened pole-piece/front-plate common volume | 0.0 mm³ |
| Pole OD | 13.3 mm |
| Authoritative radial clearance | 1.45 mm |
| Derived through-bore ID | 16.2 mm |
| Carrier-surround valid solid count | 1 |
| Carrier-surround volume | 59.6902604182 mm³ |
| Analytic carrier-surround volume | 59.6902604182 mm³ |
| Carrier-surround/front-plate common volume at shared recess datum | 0.0 mm³ |
| Motor/surround C/D angle parity | true |
| Motor/surround C/D tangent-datum parity | true |
| Save/reopen persistence | passed |

The bore relationship is `13.3 + 2 × 1.45 = 16.2 mm`. The C/D tangent references lie on A's 8.1 mm outer circumference:
- C: (1.54555286255, -7.95118018593) mm
- D: (-1.54555286255, 7.95118018593) mm

The C/D datum compound intentionally contains two vertices and zero solids. The three central registration features remain separate reference solids with unresolved physical function.

Earlier runs exposed two defects that are now corrected: the false-green run `49023850085` logged a deleted-object exception and produced no JSON report; run `49025543288` correctly failed test collection on the package collision. Run `49026057458` passed the geometry/report checks but revealed one remaining post-close cleanup exception. The latest run `49026273091` passed without that exception and produced the inspected report and FCStd.

## Evidence boundary and remaining uncertainties

The validation establishes FreeCAD execution, valid constructed shapes, the tested Boolean/topological invariants, shared motor/surround C/D references, the stated interface arithmetic and save/reopen persistence. It does not establish physical conformance, manufacturing tolerances, measured dimensions, a complete motor magnetic circuit, acoustic performance or complete-driver assembly validity.

The following remain preliminary construction values, not physical measurements:
- Pole-piece OD 13.3 mm.
- Radial clearance 1.45 mm and derived bore ID 16.2 mm.
- Front-plate depth 3.0 mm.
- Pole-piece lower station -1.0 mm.
- B recess depth 1.0 mm.
- C/D relief depth 0.5 mm, width 1.0 mm and semicircle radius 0.5 mm.
- Carrier-surround thickness 0.8 mm.

The current C/D angle placeholders are 281° and 101°. Numerically they are 180° apart, even though the parameter provenance correctly says they are independent, unregistered placeholders and does not assert a physical diametric relationship. The present geometry therefore happens to be diametrically arranged by its placeholder values; this is not evidence of the physical arrangement. Do not silently promote it to an observed relationship or alter it without better registration/evidence.

The pole-piece lower axial termination and attachment remain unresolved. Magnet, back plate and their joining method remain unmodelled. The cardboard carrier-surround's physical material and final profile remain provisional. Terminal PCB pads/contacts/lead routing and fastener solids/host holes remain outstanding. The voice-coil former/winding fit contract passed its pure-Python tests, but this smoke run did not build and validate the complete dome/former/winding geometry in FreeCAD.

## One bounded next action

Resolve the C/D angular placeholder pair against a common-centre front-view registration (or retain the current pair explicitly as a temporary symmetric scaffold if registration is not yet defensible). Do not change the motor or carrier-surround geometry until that evidence boundary is settled. Afterward, extend the headless paired test to construct the actual voice-coil former, dome and winding envelope alongside the motor and validate their saved/reopened shapes against the same resolved gap parameters.


## Follow-up — explicit through-bore face-opening probe

The smoke test now checks the centreline at two interior axial stations, near the front plate's two axial faces, and confirms that both points are outside front-plate material. The same probes are repeated against the reopened FCStd shape. This supplements the single-solid assertion: a single solid alone would not prove that a bore is open through both faces.

- Source commit: `c28319f806a264b558fabd5aa00c709c70415f7c` — explicit through-bore face-opening assertions and JSON result.
- PR workflow: [run 49026791617](https://github.com/incus-skills/open-baffle-lab/actions/runs/49026791617), job 150801096944 — success.
- Pure-Python suite: 16 passed.
- FreeCAD headless test: `FT17H headless motor + carrier-surround smoke test: PASS`.
- Artifact: [16639102023](https://github.com/incus-skills/open-baffle-lab/actions/runs/49026791617/artifacts/16639102023).

The latest report explicitly records `through_bore_open_at_both_axial_faces: true`, one front-plate solid, zero pole/front common volume before and after reopen, bore ID 16.2 mm from 13.3 mm pole OD plus twice the 1.45 mm radial clearance, pole-piece top Z=3.0 mm at the front-plate inner-face datum, one carrier-surround solid, analytic/BRep volume agreement, zero carrier-surround/front-plate common volume at the shared recess datum, and save/reopen success. The FCStd contains eight BRep entries and all expected motor/surround object identities.

The latest validated source head is therefore `c28319f806a264b558fabd5aa00c709c70415f7c`. All dimensional values remain preliminary construction inputs or calculated relationships; the additional probe establishes topology only, not physical conformance.


## Follow-up — preferred FreeCAD operation skill and front-view evidence pointer

The repository now explicitly directs agents to retrieve the community-authored `freecad-scripts` skill through Skillselion MCP before FreeCAD Python/API work, rather than relying primarily on general training-corpus recollection. The canonical ID is `skill:github/awesome-copilot#freecad-scripts`; see [Preferred FreeCAD scripting skill](../../../FREECAD-SKILL-REFERENCE.md). This session loaded the skill through Skillselion MCP to verify the identity and current catalog content. No bundled topic reference was needed because this increment changed repository instructions/documentation, not FreeCAD code.

The user has identified the front-view registration evidence for the next C/D angular investigation: `Library → fostex_FT17H → fostex_ft17h-bare-drive-without-phase-plug.jpg`. This image remains in the user's Library and is not copied into Git. Use it for topology/feature correspondence and front-view registration; do not infer millimetre dimensions from raster proportions without a defensible scale/registration.

The next bounded action remains registration of C/D against a common centre using this identified image, with the motor and surround geometry held unchanged until the angular evidence is evaluated.


## C/D front-view registration — 2026-12-12

Retrieved and inspected the user-identified Library image `fostex_ft17h-bare-drive-without-phase-plug.jpg` at its native 444 × 439 px resolution. The two lower semicircular features adjacent to the terminal carrier are candidate C/D landmarks. A manual centre-relative pick gives image-local rays of approximately 246.7° and 309.5° from the estimated centre of A, with several-pixel point-selection uncertainty. The centre of the central concentric features appears offset from the outer motor-plate centre, consistent with unresolved perspective/parallax or centre-pick error.

These are not CAD angles: image-right/image-up has not been registered to the motor builder's local XY frame, and the exact tangent-point boundary is not established. The existing 281°/101° values therefore remain unchanged construction placeholders. No FreeCAD source or geometry was changed and no CI run was triggered. The detailed manual picks, calculation convention, uncertainty and required evidence to promote the angles are recorded in [the C/D angular evidence registration](2026-12-12-cd-angular-evidence-registration.md).

Resume by confirming C/D feature identity and establishing an image-to-component orientation datum (preferably with a second view or physical inspection) before changing either angular parameter.
