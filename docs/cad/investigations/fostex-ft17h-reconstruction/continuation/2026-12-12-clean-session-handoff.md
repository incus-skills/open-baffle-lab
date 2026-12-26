# FT17H clean-session handoff — 2026-12-12

## Purpose

Resume PR #64 in a clean agent/session without repeating the reconstruction, overwriting component macros, or treating unverified source edits as validated FreeCAD geometry.

**Repository:** https://github.com/incus-skills/open-baffle-lab  
**Working branch:** `investigation/ft17h-modular-assembly`  
**Pull request:** https://github.com/incus-skills/open-baffle-lab/pull/64  
**PR base:** `investigation/ft17h-front-case-profile-scaffold`  
**Head observed when this handoff was written:** `3d8338aaae448d9544dcb09669f863182bbc5e85`  
**Status observed:** PR open, not merged. Re-check branch/head/status before doing anything; do not assume this SHA is still current.

## First actions — mandatory ingress

1. Read `AGENTS.md` and this skill: `skills/agent-handoff-continuation/SKILL.md`.
2. Read `PROJECT-STATE.md`, latest `PROGRESS.md`, PR #64 metadata and diff, and the FT17H continuation index.
3. Read the latest detailed trace: `docs/cad/investigations/fostex-ft17h-reconstruction/continuation/2026-12-12-headless-freecad-ci-baseline.md`.
4. Inspect the actual current branch tree and commit history. Verify every referenced file exists; do not infer paths from this prompt.
5. Check GitHub Actions for the current PR head. Distinguish completed passing runs from pending, failed, cancelled, stale-head or unrelated runs. Download/inspect the report and FCStd artifact where available.
6. Use the local FreeCAD/FreeCAD-scripts skill tree through Skillselion MCP for operation/API guidance. The current primary project CI target is Devuan Freia `freecad=1.1.3+dfsg-3`; do not silently substitute another FreeCAD version.
7. If a local FreeCAD instance is not connected, state that clearly. Do not claim interactive inspection or Neko MCP validation.

## User's modelling intent and non-negotiable constraints

The repository component macros/builders are the authoritative construction sources. A generated FCStd is a build/validation artefact, not the source of truth. The old saved document containing only flange + bevel is not an inventory of the subsequent component work.

The work is a parameterised reconstruction. Some values are preliminary placeholders deliberately enabling construction and revision. Preserve their evidence status, units, provenance, assumptions and dependencies. An image supplies topology and feature correspondence, not reliable millimetre dimensions or an axial section. Do not turn image proportions into false dimensional certainty.

The FT17H is the high-frequency driver in the initial three-driver loudspeaker projection:
- Eminence Alpha-15A bass;
- Eminence Beta-12LTA midrange;
- Fostex FT17H tweeter.

Do not assume FT17H's internal structure is a universal driver schema. The multi-driver configuration architecture remains an investigation; inspect available Alpha/Beta native CAD assets before generalising the FT17H workflow.

Existing FT17H components were previously constructed and must be preserved/extracted, not redrawn repeatedly: mounting flange with bevel, aluminium cover, phase plug (approximation), motor/pole piece with registration relief, outer case with provisional wall thickness, carrier-surround interface, and terminal carrier PCB plate. The genuinely outstanding/partial items include detailed dome/voice-coil former and winding, terminal electrical details/leads, screw solids and coordinated host holes/counterbores, magnet/back plate, and complete magnetic motor geometry. The terminal carrier plate is paired with the case slot; the voice-coil former is paired with the motor magnetic gap. Keep these paired dependencies explicit.

Avoid the previous failure mode of repeatedly reconstructing only the flange/bevel. Never replace a component macro with a partial redraw or overwrite an earlier working version without inspecting history, preserving the source, and recording why.

## Current motor interpretation — latest agreed boundary

The pole piece is a separate CAD component for parameter, geometry and interface ownership, but is physically integral to the magnetic motor assembly and is not modelled as an independently replaceable service part.

The annular magnetic cavity is the boundary:
- Front plate has a true through-bore. Its bore wall is the outer wall of the annular gap.
- Pole-piece OD is the inner wall of the gap.
- Radial clearance is a single parameter; bore ID derives from pole OD plus twice that clearance.
- Pole-piece top terminates at the front plate inner-face plane (currently local `Z = front_plate_depth`, provisional 3.0 mm).
- No front-plate/pole-piece volumetric overlap is intended.
- The central concentric land must remain annular so it does not cap the through-bore.
- The pole-piece lower axial termination and its back-plate attachment remain unresolved pending evidence. Magnet and back plate are not yet built.

Current provisional seed: pole OD 13.3 mm, radial clearance 1.45 mm, resulting bore ID 16.2 mm, front plate depth 3.0 mm. These are image-derived/derived preliminary construction values, not physical measurements or accepted tolerances.

Motor front topology from `fostex_ft17h-bare-drive-without-phase-plug.jpg`:
- A: central voice-coil magnetic gap.
- B: next concentric feature; dome/voice-coil carrier locating recess, provisional depth 1.0 mm.
- C and D: two distinct outward-facing semicircular wire-relief features at B's floor, provisional additional depth 0.5 mm. Their farthest tangent defines the angular direction on A's circumference. Current angular values are placeholders, not image-registered.
- C/D and carrier-surround builder must consume shared motor-owned angular/profile/datum definitions. Do not recreate them independently.

The voice-coil former and winding envelope must be checked against the same resolved motor gap parameters. A stationary gap clearance and moving coil are distinct geometry; they are not the same object. Existing preliminary former ID/OD 13.7/14.1 mm and winding OD 15.8 mm are placeholders.

## Recent source changes reported on this branch — verify, do not assume

At the observed head `3d8338aaae448d9544dcb09669f863182bbc5e85`, recent commits reportedly:
- changed front-plate annular-only subtraction to a true through-bore;
- derived bore ID from `pole_piece_od + 2 * magnetic_gap_radial_clearance`;
- terminated pole-piece top at front plate inner-face datum;
- made central land annular;
- changed motor-to-voice-coil composition to consume resolved motor parameters;
- aligned standalone fit contract axial end to 3.0 mm seed;
- added headless assertions for one front-plate solid, zero front-plate/pole intersection, pole top datum and derived bore relationship;
- added pure-Python motor/voice-coil parameter propagation tests;
- appended the motor boundary correction and regression coverage to the continuation trace.

These are recorded source edits, not a declaration of validated geometry. The previous session could not confirm a successful CI run for the latest edits. Verify the current PR head and workflow run first. If a test fails, inspect the exact failure and correct the underlying source/test mismatch; do not weaken or delete assertions merely to obtain green CI.

## Immediate bounded work

1. Establish exact current head, diff, status, and all relevant workflow runs.
2. Run/inspect the FreeCAD 1.1.3 headless motor + carrier-surround test and pure-Python motor/voice-coil tests.
3. Inspect JSON report and saved FCStd. Confirm plate single-solid through-bore, zero material intersection, pole top datum, radial derivation, C/D geometry, carrier-surround seating and save/reopen persistence.
4. Review any regression in the front-case/central land, recess B and C/D reliefs. Ensure the annular gap reference is a clearance volume and not fused to either material component.
5. Correct the implementation if necessary, then update this trace with actual commit SHA, run IDs, job conclusions, artifact IDs and measured report values.
6. Do not add magnet/back plate geometry until the evidence and component boundary are established. Do not invent the pole-piece lower station or joining method.
7. Keep the detailed PR work in its investigation artefacts. Respect repository policy for shared `PROGRESS.md` and `PROJECT-STATE.md`; do not write a shared chronological progress entry for unintegrated branch work unless repository policy/maintainer direction authorises it.
8. Update PR #64 description and continuation index when the source/test increment is complete. Do not merge PR #64 without review of the complete diff, CI and its base-branch relationship.

## Handoff completion condition

A clean handoff is complete when the next agent can state: current branch/head; exact source files changed; tests actually run and their results; generated artefacts inspected; remaining unresolved engineering questions; and one bounded next action. No unsupported claim of FreeCAD validation is permitted.
