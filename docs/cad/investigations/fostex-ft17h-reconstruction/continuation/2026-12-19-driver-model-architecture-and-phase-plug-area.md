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