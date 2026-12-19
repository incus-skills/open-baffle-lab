# Driver model architecture and phase-plug passage area — 2026-12-19

## Scope

This increment records the session's documentation-first direction for the FT17H project and makes a bounded analytical addition to the phase-plug model. It does not undertake a wholesale CAD architecture rewrite.

The project objectives are now explicitly distinguished:

1. Reconstruct the stock FT17H and describe relationships among diaphragm, voice coil, motor, phase plug, horn and mechanical interfaces.
2. Investigate traceable adaptations to the stock horn/phase plug without changing the identity of the stock reference.
3. Reuse validated modelling relationships in a future compression-driver tweeter intended for coaxial integration with the Eminence Beta-12LTA. This future driver is a separate design projection, not an FT17H dimensional derivative.

## Current phase-plug adaptation boundary

The user's clarification is that the current adaptation is the existing single-piece central phase plug. Only its bullet profile is under correction because the earlier drawn profile diverged from the stock appearance. The bullet, three radial supports and annular carrier remain one physically connected phase-plug assembly. The registered +Y / 12-o'clock support phase remains authoritative. The wider cylindrical portion must continue through the support engagement region; it must not taper down to the support plane.

The patent WO2003084288A1's annular multi-slot arrangement is an alternative architecture for a separate future investigation. It is not part of this current adaptation.

The current FreeCAD builder remains unchanged in this increment: its pointed straight taper plus full-radius cylindrical barrel is retained as an editable provisional profile. Numeric stations are not measurements. No new stock meridian has been asserted because the available image proportions do not establish a calibrated axial profile. A later profile change should be based on explicit photographic registration or physical measurement and preserve the support/carrier interfaces.

## Documentation changes

Added `DRIVER-MODEL-ARCHITECTURE.md`, which records:
- geometry and physical/acoustic behaviour as coupled model descriptions;
- modelling domains from construction through electromagnetic/mechanical behaviour, acoustic propagation, system integration and validation;
- parameter ownership, dependencies, provenance and uncertainty;
- separation of stock reference, FT17H adaptations and future driver design;
- the patent as an alternative architecture, not the current plug;
- a repeatable workflow for future component adaptations;
- validation boundaries between CAD, mechanical fit, analytical prediction and physical measurement.

Linked the architecture from the FT17H modelling strategy and driver record. Extended the phase-plug component note to record the single-piece adaptation boundary and the new analytical descriptor.

## Analytical phase-plug model update

Updated `freecad/python/ft17h/acoustics/phase_plug_model.py` with:

- `annular_passage_area(outer_radius, inner_radius)`: ideal annular clear area at one axial station;
- `annular_passage_area_profile(stations)`: evaluates area over ordered, matched stations of the form `(axial_position, horn_inner_radius, phase_plug_outer_radius)`.

The caller must provide horn and plug radii in a shared axial coordinate system. The function does not infer their relative axial registration. It is an axisymmetric geometric descriptor only: it excludes radial-arm blockage, non-axisymmetric flow, boundary-layer effects and frequency-dependent acoustic impedance/phase. It is not the actual area of the three passages around the radial supports and does not establish acoustic performance.

Added pure-Python tests for area calculation, station ordering, positive clearance and area variation with the supplied radii.

## Operational reference

Loaded the repository-mandated Skillselion skill `skill:github/awesome-copilot#freecad-scripts` and consulted:
- `references/geometry-and-shapes.md`;
- `references/parametric-objects.md`.

The geometry reference supports the existing Part/Sketcher/curve and topology context; the parametric reference reinforces keeping the builder's parameter definitions authoritative. No FreeCAD API or BRep geometry was changed in this increment, so no new runtime-specific operation was introduced.

## Validation and execution status

- Source edits and pure-Python regression tests are committed.
- Tests have **not** been executed in this session.
- Exact-head GitHub Actions status has not yet been checked after the final documentation commit.
- No FreeCAD GUI, local FreeCAD runtime, Neko MCP, BRep recompute, save/reopen, acoustic simulation or physical measurement is claimed.
- The current bullet BRep is unchanged. The area functions are analytical geometry descriptors, not acoustic validation.

## Exact repository state

- Repository: `incus-skills/open-baffle-lab`
- Branch: `investigation/ft17h-modular-assembly`
- Latest commit at record creation: to be resolved from the live branch head after this file is committed.
- PR: #64, open and draft; no merge or rebase performed.

## Next bounded action

Run the exact-head Debian Testing / FreeCAD 1.1.3+dfsg-3 CI for the new pure-Python tests and inspect the complete run result. If the tests pass, use a registered phase-plug image or physical observation to define the next bullet meridian candidate. Do not alter the current single-piece topology, support datum, carrier interface or horn profile during that profile-only step. Then validate the resulting BRep separately from the analytical passage-area descriptor.

## Resume instructions

Re-check the live branch head, PR #64, workflow runs and current source before continuing. Read this trace, the driver model architecture, the phase-plug component note, the phase-plug builder and tests. Continue to distinguish source observations, provisional geometry, calculated passage descriptors, CAD validity and acoustic performance.

## Follow-up inspection and exact-head CI

Re-inspected the Library image `fostex_ft17h-phase-plug.jpg`. It supports the observed central bullet, three radial arms and annular carrier topology, but is an axial/top-down perspective view and does not establish the bullet's axial meridian. This reinforces the decision not to invent a new nose curve from image proportions.

Exact-head run [#50547078552](https://github.com/incus-skills/open-baffle-lab/actions/runs/50547078552) on source head `7a031862a053e54d9277679bbaf65d6f9229921f` completed with failure. The full pure-Python pytest step passed, including the new annular passage-area tests. The next step, the pre-existing station-defined diaphragm meridian BRep smoke, failed; the motor, cover, horn/phase-plug and top-level assembly smoke steps were skipped. This failure is not evidence of a phase-plug BRep failure, because that smoke did not execute. The failure is in the existing diaphragm-meridian path and requires its own correction/revalidation. The new area-model tests therefore pass, while phase-plug BRep validation remains unexecuted in this run.

The branch head subsequently advanced with documentation-only commits; re-check the live head and PR before further work.

## 2026-12-19 — Bullet meridian evidence reassessment

The current bullet meridian is explicitly rejected as a defensible stock reconstruction. The builder's straight line from an artificial pointed apex to a full-radius barrel is a construction scaffold only. Earlier provenance that associated its shape with `fostex_ft17h_angled-left_1.png` is withdrawn: inspection shows that file is an existing CAD view, not independent physical evidence of the stock meridian.

The available physical photographs show the central raised bullet and its three-support / annular-carrier topology, but do not provide a calibrated axial side profile. The ldsound.ru photographs of the diaphragm dome and carrier/former do not resolve the phase-plug bullet meridian. No alternative rounded, spherical, conical or spline profile is justified by these sources.

Updated the phase-plug component builder's documentation and parameter provenance to classify the current bullet profile and its dimensions as `unresolved_scaffold` / `scaffold_only`. The existing BRep construction is intentionally retained only as a buildable placeholder; no new curve or numeric stock dimensions were introduced. The support engagement barrel, three radial supports, annular carrier, unified output and +Y support datum are unchanged.

This is an evidence/provenance correction, not a geometric redesign. The next geometric update is blocked on a genuine side/profile image with scale and orientation, defensible multi-view registration, or physical measurement. The current profile must not be used as the stock baseline for acoustic conclusions.

## 2026-12-19 — Installed photograph identified as bullet silhouette evidence

The user identified Library image `fostex_ft17h-ldsound.ru-9_002.jpg`. Inspection confirms that it shows the central phase-plug tip within the dark horn interior, with a high-contrast visible bullet silhouette, and all four flange mounting holes. This is a materially better source for the visible bullet outline than the earlier isolated axial photograph.

The four flange holes provide four registration landmarks on the flange plane. They can support flange-plane rectification and view-orientation estimation. They do not automatically calibrate the recessed bullet: the bullet, horn rim and flange are at different depths, so parallax and perspective remain. Treat the visible contour as direct image evidence and any recovered axial meridian as a separate image-derived geometric inference with uncertainty.

Updated the phase-plug builder module description and bullet parameter provenance to cite this image as a candidate silhouette source while retaining the current CAD meridian as scaffold-only. No replacement profile or dimensions were introduced in this documentation/provenance update.

Next operation: mark the four hole centres, outer flange boundary, bullet tip and both visible bullet silhouette boundaries; rectify the flange plane and document the residual; then use the camera/view geometry and depth information to assess what part of the bullet meridian can actually be recovered. The existing pointed CAD taper must not be retained as a stock assumption merely because it is buildable.
