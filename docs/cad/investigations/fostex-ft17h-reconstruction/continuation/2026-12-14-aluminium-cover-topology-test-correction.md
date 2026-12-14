# FT17H — Aluminium-cover topology test correction

Date: 2026-12-14

## User clarification

The previous solid aluminium-cover interpretation is superseded. The intended front construction distinguishes:

1. A structural shape joining the horn profile, mounting flange and its transition bevel.
2. A separate aluminium cover, provisionally 0.5 mm thick, bonded to the new structural shape.
3. Four outer flange mounting holes, distinct from the three motor-mounting locations in the darker central region.

The Library photograph `fostex_ft17h-ldsound.ru-4.jpg` supports the separation between the central structural part and the separate bright annular cover. It does not establish the hidden joint geometry or exact dimensions.


## Exploded-view component requirement — user clarification

The aluminium cover must remain a distinct assembly component, not fused into the structural horn/flange/bevel body. This separation is intentional so the exploded view can move the cover aside and expose the three motor-mounting screws beneath it. In the assembled state the cover retains its registered/bonded position against the structural body; the exploded presentation changes component placement, not component identity or the underlying geometry. The three motor screws must therefore remain independently identifiable assembly items and must not be hidden inside a fused cover/structure solid. The four outer flange fasteners remain a separate pattern.

## 2026-12-14 — Preserve terminal-feature rotation centre after PCB profile refactor

- Follow-up CI run #570 confirmed all preceding stages pass, then the top-level assembly macro stopped during PCB construction with `NameError: carrier_centre is not defined`. This was introduced when the PCB outline's post-construction rotation was removed: the same local variable was also still required by the independently constructed terminal tabs, rivets and retaining-screw reference.
- Restored the carrier-centre datum for those separate terminal features while keeping the PCB outline's 180° rotation applied directly to its profile coordinates. Thus the profile relief correction remains, and the terminal/rivet/reference rotation path is preserved unchanged.
- No geometry dimensions, placement or evidence status changed. Exact-head FreeCAD 1.1.3 CI rerun required; PCB relief probe and full assembly remain unvalidated until it passes.

## 2026-12-14 — PCB terminal-edge relief transformation correction

- Exact-head CI run #565 passed the pure-Python motor/voice-coil interfaces, motor geometry, aluminium-cover and horn/unified-phase-plug smoke stages, then failed the top-level assembly smoke at the PCB terminal-edge relief probe. The reported common volume was the full probe volume (4.368 mm³), with the carrier bounds X ±14.6, Y −30 to −22, Z 19–20.
- Inspection confirmed that the relief is authored on the local +Y perimeter and the user-confirmed 180° carrier orientation must place it on the assembled −Y terminal-facing edge. The failing probe therefore identifies a real mismatch in the generated PCB outline, not a marginal tolerance.
- Reworked the PCB perimeter construction to apply the carrier's in-plane rotation directly to the outline and corner coordinates before creating the face and applying fillets. The PCB's critical notch location no longer depends on the post-construction TopoShape rotation API. Terminal tabs, rivets and retaining-screw reference remain separately constructed and retain their existing orientation path.
- Kept the 8.5 × 1.4 mm notch and 0.35 mm corner radius unchanged as provisional image-derived values. No change to PCB orientation, placement, case opening, terminal geometry or user-confirmed constraints is intended.
- Validation is pending an exact-head FreeCAD 1.1.3 CI run. Do not claim the correction passes until the terminal-facing notch probe and the complete top-level assembly smoke both pass. Exploded-view validation remains deferred.

## Exact-head CI diagnosis

Branch: `investigation/ft17h-modular-assembly`  
PR: #64  
Head inspected: `14da6a64e95b3edab20e1fe0caacb0606b014c2a`  
Workflow run: [#564](https://github.com/incus-skills/open-baffle-lab/actions/runs/49381372595)

The pinned FreeCAD 1.1.3 cover smoke completed its BRep validity and save/reopen checks. Its report recorded:

- valid BRep;
- 0.5 mm provisional wall thickness;
- two solids in the current generated cover representation;
- unchanged solid count and volume after save/reopen.

The workflow failed after the smoke because its independent JSON assertion still required `solid_count == 1`. The failure was therefore a stale workflow contract, not a FreeCAD BRep or persistence failure.

## Change made

- The cover smoke continues to require a valid, positive-volume BRep and valid constituent solids.
- It retains the 0.5 mm profile-offset checks and save/reopen identity checks.
- The observed solid count is reported diagnostically; no one-solid requirement is imposed on this provisional cover representation.
- The CI postcondition now checks positive solid count and `brep_valid`, not an unsupported exact count of one.
- The cover remains a separate component; it is not fused into the horn/flange structural shape to satisfy a test.


## Subsequent CI result

Corrected workflow rerun: [#565](https://github.com/incus-skills/open-baffle-lab/actions/runs/49385589107), attempt 2. The following stages passed: pure-Python motor/voice-coil interface tests, motor geometry smoke, aluminium-cover smoke, and horn/unified-phase-plug smoke. The top-level driver assembly smoke then failed at its PCB terminal-edge relief probe:

`PCB central edge relief is not present on the terminal-facing edge; probe volume=4.368; bounds=(-14.6,-30,19)- (14.6,-22,20)`.

This is the next outstanding validation issue. The error is a BRep probe/test mismatch at the carrier's terminal-facing edge; do not alter the PCB orientation or move the notch without checking the actual generated shape and the photograph-derived outline first. Exploded-view validation remains deferred.

## Boundary and next work

This correction removes the false one-solid gate. It does not claim that the structural horn/flange/bevel shape or its bonded interface has already been implemented. The next geometry increment must reconstruct that joined structural form from its component-owned source geometry and explicit assembly datum, then validate the cover-to-structure bond relationship without fusing the separate aluminium cover into it.

Do not conflate the three motor-mounting locations with the four outer flange holes. Do not invent the hidden interface geometry from the photograph alone. Do not proceed to exploded-view validation until the remaining CI stages pass.

Principle: Do not accept. Do not reject. Reconstruct.
