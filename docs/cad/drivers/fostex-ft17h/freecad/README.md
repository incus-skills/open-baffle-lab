# FT17H FreeCAD construction

## Preserved workflow experiment

`build_ft17h_envelope.FCMacro` is the source for the initial macro-to-FreeCAD workflow experiment. The user proposed the revolved profile specifically to test macro generation through to a FreeCAD 3D representation. This experiment is not the adopted definitive modelling strategy for the stock FT17H.

The macro creates:

1. A spreadsheet containing drawing-stated dimensions and separate raster-derived placeholders.
2. A revolved external axial-envelope proxy.
3. Four Ø4.5 mm outer mounting holes on the Ø76 mm PCD.
4. A separate sketch containing three construction-only inner fixing-centre markers at 120° spacing.

The inner markers are not drilled holes. Their approximate radius is 7.1 mm, digitised from the drawing raster; no inner hole diameter or slot shape is inferred.

## Execution and observed validity

The user executed the macro in FreeCAD 1.1.3, generated and supplied an FCStd document, and reported the following console checks:

```text
EnvelopeRevolution exists: True valid: True null: False
OuterMountingHolePocket exists: True valid: True null: False
```

This confirms that both named objects existed and exposed non-null shapes reported valid by FreeCAD's `Shape.isValid()` check in the user's document.

This is a limited CAD-validity observation. It does not establish dimensional fidelity, correct through-cut/placement of every outer hole, correspondence of all silhouette stations, or physical reconstruction validity. The supplied FCStd is the generated document instance; the macro remains the construction source for this experiment.

The macro's revolved profile closes to the axis and fills unknown internal regions. It is useful for testing the external-envelope workflow, but it is not a faithful internal solid. Do not use its volume, mass, wall thickness, horn passage, acoustic response or manufacturing geometry as meaningful results.

The supplied FCStd establishes that a document was generated and saved for transfer. A separate close-and-reopen persistence check has not been recorded here. Do not infer that save/reopen validation has been completed.

## Parameter editing

The macro's parameter block is the current source of construction values. Edit the values near the top of the macro and rerun it to regenerate the document. The spreadsheet is an evidence/status ledger for the generated document; its cells are not yet expression-linked back to the sketch geometry. Do not edit the spreadsheet alone and expect the solid to update.

Drawing-stated parameters are grouped separately from raster-derived placeholders. The exact axial dimensions are preserved as inputs:

- 38.5 mm: flange rear face to rear-most face.
- 49.5 mm: raised horn-top reference plane to rear-most face.

The first raster-derived station set currently gives a 0.3 mm closure discrepancy. This is recorded in the spreadsheet and body metadata; it must be investigated against the source drawing rather than hidden by altering a drawing-stated dimension.

## Earlier component-oriented experiments

The constrained flange macro, phase-plug placeholder macro and front-case reference scaffold are retained as separate construction experiments. Their CAD and evidence limits remain in their respective records. The old standalone aluminium-cover trapezoid macro was removed after the user identified that its assumed profile did not resemble the part.

## Current component assembly

The current implementation is [`build_ft17h_component_assembly.FCMacro`](build_ft17h_component_assembly.FCMacro), documented in the [component assembly reconstruction record](../component-assembly-reconstruction.md).

The macro uses the two orthogonal technical-drawing views together and creates separate objects for:

- mounting flange — constrained Sketcher plan and PartDesign Pad;
- aluminium cover — annular PartDesign Revolution with a main external bevel and a separate upper bevel;
- horn-incorporating front case — external cylindrical reference surface;
- rear housing — external cylindrical and tapered reference surfaces;
- phase-plug bullet — separate Revolution placeholder;
- three phase-plug supports — separate grouped solids;
- phase-plug carrier — separate annular Pad;
- central three-feature pattern (~7.1 mm radius), driver-to-horn screw pattern (~24.7 mm radius) and raised horn-mouth rim — separate construction references.

The cover uses user-scaled Ø65 mm OD, Ø41.5 mm ID and 7.1 mm axial section height. The upper bevel height is 0.8 mm, as clarified by the user. Its 1.3 mm radial run and 1.3 mm top-land width remain raster-derived provisional values.

The current integrated macro has since advanced the front case and rear housing to hollow shell geometry with a parameterised 1.0 mm wall placeholder, and includes the initial motor-front/rear-envelope representation and terminal-board breakout. These are visible model placeholders, not measured wall or motor dimensions. The Ø41.5 mm flange aperture remains a provisional mating-interface assumption derived from the cover ID, not a separate drawing callout.

## Current validation status

The modular top-level macro `build_ft17h_driver_assembly.FCMacro` has now been executed successfully in the user's local FreeCAD GUI; the user reports that the composed assembly is visible in the Part Design workbench. The local FreeCAD version, recompute messages, component-by-component visual inspection, repeat-run behaviour, local save/reopen and exploded-view presentation have not yet been reported. Do not infer these from headless CI.

The pinned Devuan Freia / FreeCAD 1.1.3 headless workflow has separately passed the motor/voice-coil interface tests, motor geometry smoke test, top-level assembly smoke test and save/reopen validation on the recorded CI revisions. Always verify the exact head SHA and latest run before treating CI as evidence for a later source revision. Geometry validity, interface construction checks, interactive execution, drawing correspondence and physical conformance remain separate claims.

See the [2026-12-13 local assembly execution and clean-session handoff](../../investigations/fostex-ft17h-reconstruction/continuation/2026-12-13-local-assembly-execution-and-clean-handoff.md) and the [2026-12-11 component-assembly continuation trace](../../investigations/fostex-ft17h-reconstruction/continuation/2026-12-11-component-assembly-reconstruction.md).


## Modular assembly and exploded-view work in progress

The current integrated macro is being retained as the reference implementation while component construction is separated into independently owned builders. The initial architecture and extraction map are recorded in:

- [Assembly architecture and non-destructive update contract](assembly/README.md)
- [Component extraction inventory](assembly/component-inventory.md)
- [Pure-Python FT17H package](python/ft17h/)
- [2026-12-11 modular assembly and exploded-view continuation](../../investigations/fostex-ft17h-reconstruction/continuation/2026-12-11-modular-assembly-and-exploded-view.md)

The initial package defines stable component identities, named mechanical/acoustic interfaces, translation helpers and a presentation-only exploded-view data model. The extracted FreeCAD builders are `python/ft17h/components/mounting_flange.py`, `python/ft17h/components/aluminium_cover.py`, `python/ft17h/components/phase_plug.py` and `python/ft17h/components/rear_housing.py` and `python/ft17h/components/front_case.py`, with standalone entry points `build_ft17h_mounting_flange_component.FCMacro`, `build_ft17h_aluminium_cover_component.FCMacro`, `build_ft17h_phase_plug_component.FCMacro` and `build_ft17h_rear_housing_component.FCMacro` and `build_ft17h_front_case_component.FCMacro`. The flange builder preserves the integrated macro's flange revolution and bevel-side Hole feature history; it does not substitute the older plan-only flange Pad experiment. The aluminium-cover builder retains the integrated annular revolution and main external bevel/top-land profile; the flange transition bevel remains part of the flange. The phase-plug builder retains the bullet, three-support compound and carrier as distinct outputs and leaves physical placements to the assembly orchestrator. The rear-housing builder preserves the integrated hollow cylinder/taper shell and inner cut in component-local coordinates. The front-case builder preserves the hollow front shell and separate tractrix horn passage, including the terminal cutout and meridian checks, with independent local-coordinate outputs. Its returned reference placements derive from the flange/rear/overall-depth datums rather than being hard-coded into component geometry. Native Assembly workbench adapters are not yet implemented.

Two provisional exploded presentations are implemented: a complete-driver view and a motor/phase-plug detail view. The detail view distinguishes the dome, cardboard carrier surround, voice-coil former and motor front plate in that horn-facing-to-motor-facing order. The phase-plug bullet, supports and its own carrier remain separate horn-facing components. Their offsets are presentation-only; do not treat them as physical dimensions or modify canonical assembled component placements. See the [assembly architecture](assembly/README.md) and the [2026-12-14 ordered-stack and CI-efficiency continuation](../../investigations/fostex-ft17h-reconstruction/continuation/2026-12-14-ordered-exploded-stack-and-ci-efficiency.md).

The integrated macro remains unchanged during this first architecture increment. FreeCAD 1.1.3 execution and repeat-run testing of the first builder, native exploded-view API inspection, further component-builder extraction and regression comparison remain pending. A recursive source-tree audit found no separate motor/pole-piece construction macro in this branch; the integrated macro contains only the simpler initial motor envelope. Do not build the definitive motor component from that envelope until the more-developed motor/pole-piece source is located or committed.


## Diaphragm dome profile reference and parameter boundary

The reference image `25.4mm_tweeter_diaphragm_example.jpg` is retained as a **qualitative geometric reference**, not an FT17H dimensional source. Its embossed surface makes the dome's transition from skirt into crown, depth relative to its base chord, and three-dimensional curvature easier to interpret. The accompanying 16 mm chord and 4 mm sagitta describe that generic example only; they are not copied into the FT17H model.

The FT17H voice-coil/dome builder keeps its existing reconstruction envelope independently parameterised:
- `dome_outer_radius = 10.0 mm` (20.0 mm skirt chord): provisional reconstruction placeholder.
- `dome_inner_radius = 9.5 mm`: provisional shell-construction placeholder, not a measured diaphragm thickness.
- `dome_cap_height = 4.5 mm`: provisional reconstruction placeholder.
- `dome_profile_model = spherical_cap`: explicit initial mathematical model choice, not a claim that the physical diaphragm is spherical.

The spherical-cap relation is:
`R = (a² + h²) / (2h)`, where `a` is skirt radius and `h` is cap sagitta. For the current FT17H construction seed (a=10.0 mm, h=4.5 mm), the derived outer sphere radius is 13.3611 mm. This is a calculation from provisional inputs, not a physical measurement.

The builder and both voice-coil/top-level assembly macros report the selected model and its chord, sagitta and derived sphere radius. The profile remains a replaceable modelling choice; a future measured meridian or a better fitted curve can replace the spherical-cap implementation without treating the example image as FT17H evidence. The actual FT17H dome meridian, skirt boundary and shell thickness remain unresolved. The embossed pattern is not modelled as part of the underlying meridian.

### Editable diaphragm meridian implementations

The voice-coil/dome component now supports two selectable meridian implementations through its component-owned parameters:

- `dome_profile_model = spherical_cap` (default): preserves the existing analytical spherical-cap shell construction and the current provisional FT17H envelope.
- `dome_profile_model = meridian_spline`: constructs the dome from an editable table of normalized `(radius_fraction, depth_fraction)` stations, interpolated as a B-spline meridian and revolved around the driver axis.

For the station-defined option, stations run from skirt `(1, 0)` to apex `(0, 1)`; radius fractions must decrease strictly and depth fractions increase strictly within [0, 1]. The default station table is a normalized seed calculated from the existing provisional 10.0 mm / 4.5 mm spherical-cap envelope. It is not a new measured or image-traced FT17H profile. Edit `dome_meridian_stations` to investigate another meridian while retaining the independently editable skirt radius and cap height.

The inner meridian currently uses the same normalized depth curve, radially scaled to `dome_inner_radius`. This preserves the existing inner/outer skirt relationship but is **not** a constant-thickness normal offset. The shell thickness distribution therefore remains an unresolved construction approximation; no material gauge or diaphragm manufacturing process is inferred.

The generic `25.4mm_tweeter_diaphragm_example.jpg` remains qualitative guidance for interpreting skirt-to-crown curvature and cap depth. Its illustrative 16 mm chord / 4 mm sagitta are not imported into either FT17H profile implementation. The spherical-cap remains the default until FT17H-specific measurements or a documented design decision justify selecting another profile. Both macros report the selected profile, station count and inner-profile relationship.

## Terminal PCB component and paired interface

The modular implementation includes `python/ft17h/components/terminal_pcb.py` and `python/ft17h/assembly/front_case_terminal.py`, with standalone entry point `build_ft17h_front_case_terminal_interface.FCMacro`. The case owns the unchanged user-confirmed 29.6 × 5.3 mm opening and 22.0 mm rear-datum centreline. The PCB face is oriented parallel to the motor-front XY plane (normal +Z) and its centre is aligned with the case opening centre. Its X width is 29.2 mm (opening width less a preliminary 0.2 mm per-edge allowance), its Y depth is an 8.0 mm by-eye provisional construction seed, and its Z thickness is a 1.0 mm provisional placeholder. The former 29.2 × 4.9 × 1.0 mm standing-plate construction is superseded.

See [component inventory](assembly/component-inventory.md) and [terminal PCB continuation record](../investigations/fostex-ft17h-reconstruction/continuation/2026-12-13-terminal-pcb-plane-and-opening-centre.md). The photograph `fostex_ft17h-bare-drive-with-phase-plug.jpg` establishes board topology/orientation and qualitative proportions, not calibrated dimensions. Terminals, pads, solder joints, lead routing and final physical seating remain unresolved.


## Hidden motor-fixing reference component

The modular package now includes `python/ft17h/components/fasteners.py` and `build_fasteners.FCMacro`. This is intentionally a reference-only component: it creates three datum vertices from the motor builder's fixing-pattern parameters and does not create screw solids, bores, counterbores, threads or seats. The fixing-pattern radius and phase remain preliminary image-registration values. Fastener identity and the host-side joint geometry remain unresolved; the repository's fastener-interface policy governs their later reconstruction. See the [2026-12-12 hidden fastener reference continuation](../investigations/fostex-ft17h-reconstruction/continuation/2026-12-12-hidden-fastener-reference-component.md).


## Image-space fixing-pattern registration

The evidence package now includes `python/ft17h/evidence/pattern_registration.py`. It fits unordered centre-relative 2D point patterns using rotation and uniform image-space scale, enumerating possible correspondences without allowing reflection. The result is a topology/correspondence aid only: input coordinates must be manually annotated and centred independently, and the returned scale is not a physical millimetre calibration.

The first manual comparison of the bare-drive motor-front screw heads with the exposed front-case apertures is recorded in the [hidden-fastener continuation trace](../../investigations/fostex-ft17h-reconstruction/continuation/2026-12-12-hidden-fastener-reference-component.md). The larger aperture set is the better of the two tested visual candidates, but its normalized RMS fit residual is approximately 0.108 of pattern RMS radius and the angular gaps differ. This is insufficient to confirm a one-to-one joint. No component dimensions, motor pattern parameters, holes or fastener geometry have been changed. Refine the image annotations or obtain a known-orientation/physical view before promoting the relationship.


## Motor-front A–D topology and shared voice-coil fit

The motor builder represents A as a distinct annular magnetic-gap clearance cut from the front plate, bounded by the current preliminary pole-piece OD and outer-gap ID. The voice-coil builder receives those motor-owned radial and axial values from the front acoustic stack and evaluates former/winding clearances against them. The current construction seeds yield 0.2 mm radial clearance on each side; these are not measured or manufacturing tolerances.

B is the concentric carrier locating relief (user provisional depth 1.0 mm). C and D are two separate wire-relief cuts from B's floor (user provisional additional depth 0.5 mm each). Their width, radial extension and independent angular positions remain construction placeholders. The previous three-slot/120-degree pattern is superseded. The cardboard carrier-surround builder consumes the same C/D pattern parameters as the motor builder. Do not assume the cardboard surround and dome/voice-coil carrier are the same physical part until evidence confirms that relationship.

The front acoustic stack now composes the voice-coil builder with the motor and passes the motor-owned A-gap parameters through the assembly context. FreeCAD 1.1.3 execution and geometry validation remain outstanding.


## C/D semicircular relief definition

C and D are outward-facing semicircular wire-relief features, not rectangular slots. Each is oriented by the ray from the centre of magnetic gap A through the semicircle's farthest radial tangent point. That point is projected onto A's outer circumference as an explicit reference coordinate. The present angular values remain independent construction placeholders; no diametric relationship is assumed. The semicircle radius is 0.5 mm, derived from the 1.0 mm placeholder width, and is not a physical measurement. The motor plate and cardboard carrier-surround builders use the same semicircular profile and angular parameters. FreeCAD 1.1.3 execution and Boolean/shape validation remain outstanding.
