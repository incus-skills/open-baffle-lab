# Parameterised phase-plug acoustic model — 2026-12-19

## Scope and design decision

The user confirmed that the immediate objective is a parameterised stock-FT17H reconstruction with explicit relationships, evidence provenance and replaceable implementations. The current horn remains the stock-driver reconstruction and retains the tractrix as its nearest current mathematical approximation to the undimensioned internal profile. The tractrix is provisional, not withdrawn and not promoted to measured manufacturer geometry.

The Earl Geddes constant-directivity waveguide concept is retained as an acoustic-design perturbation: it motivates examination of the throat-exit field, channel distribution and wavefront behaviour. It does not authorise replacing or extending the stock FT17H horn in this phase-plug work. A future stock-horn replacement or pure-waveguide conversion is a separate implementation/investigation.

## Evidence inputs retained

The current authoritative horn inputs remain in `components/front_case.py`:
- `horn_mouth_id = 40.0 mm`: preliminary / raster-derived from the innermost internal mouth boundary in `fostex_FT17H.png`; approximate, pending calibrated registration.
- `horn_throat_id = 16.9 mm`: preliminary / image-derived from the user-identified concentric throat boundary; approximate.
- The builder's existing tractrix relation and calculated throat-to-mouth depth remain active. They are not withdrawn because the actual internal profile has not been measured and tractrix is the nearest current approximation.

The user supplied a generic diaphragm example with 16 mm chord and 4 mm sagitta. The spherical-cap radius calculation is 10 mm. These two dimensions are **illustrative placeholders only**, not FT17H diaphragm measurements. The actual FT17H dome profile remains unresolved. The 16 mm / 4 mm values are parameterised separately from the horn and phase-plug values so they can be replaced without changing the horn evidence.

The current phase-plug 4.2 mm maximum radius remains a generic preliminary scaffold value. Its pointed 3 mm taper / 4 mm barrel is not acoustically validated and must not be described as a physically correct final plug.

## Implementation

Added pure-Python module:
`docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/acoustics/phase_plug_model.py`

The module deliberately runs without FreeCAD and defines:
- the current stock-tractrix profile as the default replaceable horn-profile interface;
- an injectable alternative horn-profile callable with the same (mouth radius, throat radius) -> axial depth contract;
- separate diaphragm spherical-cap inputs and derived radius/profile functions;
- throat and mouth areas, expansion ratio and tractrix throat-to-mouth depth;
- an axisymmetric throat clear-area estimate for a central plug envelope;
- an explicit evidence boundary stating that this axisymmetric area excludes radial-arm blockage and is not the true three-channel area.

The Geddes concept is stored as an investigative perturbation label, not a replacement horn profile. The model does not claim acoustic phase coherence, impedance matching, modal behaviour, directivity or performance. Geometric path lengths and cross-sectional areas are inputs/derived descriptors for later acoustic analysis, not proof of equal acoustic phase.

Added pure-Python tests in `tests/test_phase_plug_acoustic_model.py` for:
- retained tractrix depth and area relationships using the existing 40.0 / 16.9 mm provisional inputs;
- the generic spherical-cap example (16 mm chord, 4 mm sagitta, 10 mm sphere radius);
- distinction between ideal axisymmetric clearance and actual three radial passages;
- replaceable horn-profile interface;
- propagation of throat, diaphragm and plug parameter changes;
- rejection of incompatible throat and plug-envelope values.

## Architectural boundary and next work

This increment establishes the analytical interface and dependency relationships; it does not yet replace the FreeCAD bullet solid with a claimed acoustically correct profile. That would require an explicitly selected candidate profile/area law and acoustic objective, followed by analysis. The current CAD bullet remains a scaffold pending that next derivation.

The analytical model is now called by the front-acoustic-stack orchestrator and exposed in its returned assembly handle; it consumes the front-case-owned horn dimensions and phase-plug parameter overrides without duplicating the horn parameter definitions. The next bounded step is to define and compare candidate central-plug meridians and radial passage area distributions. Keep the support/ring topology and +Y / 12-o'clock angular datum unchanged unless analysis establishes a reason to alter them. Record geometric path lengths separately from frequency-dependent acoustic phase. Preserve the current tractrix as the stock horn default and allow a future measured or alternative profile to implement the same interface.

## Validation status

The new tests are source files only at this point. No local FreeCAD GUI or acoustic simulation has been run. Exact-head CI must be checked after the commits complete; a passing pure-Python test does not validate the FreeCAD BRep or acoustic performance.


## 2026-12-19 — Diaphragm example image incorporated as qualitative profile reference

The user confirmed that `25.4mm_tweeter_diaphragm_example.jpg` is useful for describing the dome profile, particularly the skirt-to-crown transition, cap depth relative to chord and three-dimensional curvature made legible by the embossed pattern. It is not an FT17H diaphragm and its illustrative 16 mm chord / 4 mm sagitta are not transferred to FT17H dimensions.

Updated `ft17h.components.voice_coil`:
- Added explicit `dome_profile_model = spherical_cap` model-choice parameter.
- Kept the existing FT17H reconstruction seeds independently: 10.0 mm skirt radius (20.0 mm chord), 4.5 mm cap sagitta and 9.5 mm inner shell radius. All remain provisional placeholders; actual FT17H meridian and shell thickness are unresolved.
- Factored the spherical-cap relation into `spherical_cap_radius(skirt_radius, sagitta)` and added `dome_profile_summary()` so the inputs and derived 13.3611 mm sphere radius are inspectable and testable.
- Added returned profile metadata and explicit CAD evidence/model-boundary text. Only spherical-cap geometry is implemented; a measured/fitted curve is a future alternative, not claimed as present.

Updated `build_ft17h_voice_coil_component.FCMacro` and `build_ft17h_driver_assembly.FCMacro` to report dome model, chord, sagitta and derived sphere radius. The top-level macro also prints the example-image boundary so its 16/4 values cannot be mistaken for FT17H parameters. Documentation updated in the FreeCAD README and phase-plug placeholder model record.

Added pure-Python tests for the current dome profile calculation and positive geometry guard. No FreeCAD GUI execution, BRep smoke run, or acoustic simulation has been performed for these edits yet.


## 2026-12-19 — General editable diaphragm meridian

The bounded follow-up was to allow a non-spherical, editable dome meridian without changing the stock horn, phase-plug geometry, stack topology or current default dome BRep.

### Source changes

- `ft17h.components.voice_coil` now supports `dome_profile_model` values `spherical_cap` (default) and `meridian_spline`.
- Added `dome_meridian_stations`, an editable normalized `(radius_fraction, depth_fraction)` table. The table begins at skirt (1,0), ends at apex (0,1), and is validated for bounds and strictly monotonic progression.
- The default normalized station table is calculated from the existing provisional 10.0 mm skirt radius / 4.5 mm cap height. It is a representation of that construction seed, not a separate measurement or image trace. The generic example image remains qualitative only.
- The station-defined path interpolates the outer and inner meridians as B-splines and revolves the closed XZ section about the driver axis. The inner curve uses the same normalized depth profile scaled to the independently parameterised 9.5 mm inner skirt radius. This is explicitly **not** a constant-thickness normal offset; actual shell thickness distribution remains unresolved.
- The existing spherical-cap implementation remains the default and is retained as a separate branch. No default dimensions, horn profile, phase-plug dimensions, support orientation, motor screw registration or assembly placements were changed.
- The standalone voice-coil macro and top-level assembly macro now report selected meridian type, station count, spherical-cap radius when applicable, and the inner-profile relationship.
- Updated the FreeCAD README and phase-plug placeholder model note to document both profile choices and the evidence boundary.

### Tests and operational reference

Added pure-Python coverage for station-defined meridian resolution, endpoint and monotonic constraints, inner/outer profile relationships, and preservation of the spherical-cap default. Added `headless_voice_coil_meridian_smoke.py` and a dedicated FreeCAD CI step to build the optional spline profile, require one valid positive-volume solid, save/reopen the FCStd, and compare persisted volume. Execution is pending exact-head CI.

Before the FreeCAD source edit, loaded the repository-mandated Skillselion skill `skill:github/awesome-copilot#freecad-scripts` and consulted its `references/geometry-and-shapes.md`, `references/parametric-objects.md`, and `references/scripting-fundamentals.md`. The geometry reference supports B-spline interpolation, planar wires/faces and revolution; compatibility remains subject to the pinned FreeCAD 1.1.3 runtime. No FeaturePython proxy or GUI-specific property editor was introduced; the component builder's parameter dictionary remains the source of editable values.

### Validation boundary and next action

No local FreeCAD GUI or local macro run, acoustic simulation or physical measurement is claimed. The dedicated headless BRep smoke is now part of exact-head Debian Testing / FreeCAD 1.1.3+dfsg-3 CI and will validate the new B-spline face/revolution and save/reopen path. If the spline section fails to create one valid solid, inspect the exact failure and correct the geometry rather than weakening the postcondition.

The next action is to run and inspect exact-head CI. Only after the BRep is validated should any visual refinement or alternative profile study proceed. The profile station table is a geometric representation facility, not an acoustic optimization or a claim that the generic diaphragm example is a suitable FT17H profile.


### Exact-head CI follow-up

- Initial executable head `179d1d893e267a6d83cd1997f3f1587a395940da0` run [#50499105873](https://github.com/incus-skills/open-baffle-lab/actions/runs/50499105873) reached the pure-Python suite: 89 passed, 1 failed. The failure was in the earlier front-stack acoustic-model integration, which attempted to read `case_handle["parameters"]`; the front-case builder does not return that key. This was not a dome-meridian assertion failure.
- Corrected the handoff to pass `front_case_parameters or {}`, the same caller-owned parameter input consumed by the front-case builder, preserving builder defaults when omitted. No test was weakened.
- Exact executable head `70dd2f0df81ab416a91d2925601f7e4bc2a8d573` is under Debian Testing / FreeCAD 1.1.3+dfsg-3 run [#50499267539](https://github.com/incus-skills/open-baffle-lab/actions/runs/50499267539). At the latest check, the job was still initializing its container; the pure-Python suite and dedicated BRep/save-reopen smoke had not yet executed. Do not claim a pass until this exact-head run completes.
- Subsequent commits `3b13ff1` and `39e6fa2` reconcile the README and phase-plug model note with the newly available spline option. They are documentation-only and do not change executable source or tests.


- Follow-up run [#50499267539](https://github.com/incus-skills/open-baffle-lab/actions/runs/50499267539) exposed a second fixture path: some front-stack tests supply neither a resolved `parameters` record in the fake handle nor explicit front-case inputs. The analytical handoff now falls back in order to the builder handle's resolved parameters, explicit front-case input, then `front_case_builder.DEFAULT_PARAMETERS`. This reuses the component's authoritative defaults rather than duplicating horn values. The two failing tests exercised those two different fixture shapes; no test assertions were weakened.
- Exact executable head `97e09b43a40f340f44726cb8482b0cd7ab7a7c25` is under run [#50499419952](https://github.com/incus-skills/open-baffle-lab/actions/runs/50499419952). At this note's update, Debian container initialization is in progress; pure-Python tests and the new spline BRep/save-reopen smoke remain unexecuted.


### Spline BRep failure and corrective iteration

- Run [#50499419952](https://github.com/incus-skills/open-baffle-lab/actions/runs/50499419952) completed the pure-Python suite successfully (**90 passed, 6 subtests passed**) but failed the new FreeCAD smoke before solid creation: `Dome meridian section did not form a valid face`. This confirms the parameter resolver/tests alone were insufficient to establish the CAD-kernel geometry.
- Updated the spline section construction to sort the independently interpolated outer/inner meridian edges with `Part.sortEdges`, require exactly one connected chain, explicitly require a closed wire, and reject a null or invalid face before revolution. This makes the connectivity/closure preconditions observable rather than allowing a later opaque BRep failure.
- Exact-head run [#50517613769](https://github.com/incus-skills/open-baffle-lab/actions/runs/50517613769), commit `94845001509281108d6468e53d0d3fd59b185566`, is currently in progress. At the latest check it was still initializing its Debian/FreeCAD container; no result is claimed yet.
