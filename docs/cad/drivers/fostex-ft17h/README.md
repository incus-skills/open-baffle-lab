# Fostex FT17H CAD driver record

_Status: component-oriented FreeCAD assembly macro authored; execution and drawing-overlay validation pending._

## Purpose

This record collects geometric inputs and CAD artefacts for a provisional FT17H reconstruction. It remains distinct from the published acoustic/electrical chart records under `docs/measurements/published-driver-charts/fostex-ft17h/`.

## Model boundary

Keep three linked concerns distinct:

1. **As-manufactured reconstruction** — original horn/flange, external housing, fasteners, retaining parts and interfaces.
2. **Electroacoustic mechanism characterisation** — reusable driver mechanism representation, separate from external housing and original horn wherever interfaces permit.
3. **Alternative acoustic integration** — candidate use of the mechanism with a custom horn or open-baffle design.

The case incorporates the horn and is distinct from the driver assembly. A brushed-aluminium cover ring is adhesively attached over three screws; those screws secure the driver assembly to the horn. Model the cover, three-screw joint, horn-incorporating case and driver assembly as separate entities. The driver internals include a magnet/motor, aluminium dome diaphragm and bullet-shaped aluminium phase plug. Do not treat the cover as the fastening mechanism.

## Current component assembly

The new [component assembly reconstruction](component-assembly-reconstruction.md) and [FreeCAD macro](freecad/build_ft17h_component_assembly.FCMacro) are the current implementation path. The macro uses the two orthogonal technical-drawing views together and creates:

- a separate mounting-flange PartDesign body with the drawing-defined outer mounting pattern;
- a separate revolved aluminium cover with the main external bevel and upper bevel;
- external reference surfaces for the horn-incorporating front case and rear housing;
- separate phase-plug bullet, support and carrier objects;
- separate construction references for the three driver-to-horn screw positions and raised horn-mouth rim;
- an evidence spreadsheet and CAD validity checks.

The 0.8 mm cover value is the user-confirmed axial height of the upper bevel. The 1.3 mm upper-bevel radial run and top-land width are raster-derived provisional values. The cover OD/ID and 7.1 mm axial section height are user-scaled measurements.

The front-case and rear-housing objects are external surfaces, not closed solids. The supplied drawing does not establish their internal walls or the acoustic passage. Dome and motor internals remain unmodelled pending sufficient geometry.

## Evidence and uncertainty

Preserve distinctions between drawing-stated dimensions, derived values, raster-derived stations, photo-observed topology, image-registration results, generic placeholders and unknowns. A successful FreeCAD shape check does not establish physical conformance.

The three driver-to-horn screw positions are separate from the four Ø4.5 flange mounting holes. The approximately 24.7 mm screw-pattern radius is image-registration provisional. The raised horn-mouth rim remains separate from the aluminium cover.

## Existing records

- [Component assembly reconstruction](component-assembly-reconstruction.md)
- [Aluminium cover section](aluminium-cover-section.md)
- [Axial profile and mounting-pattern specification](axial-profile-and-mounting-pattern.md)
- [Mounting flange reconstruction](mounting-flange-reconstruction.md)
- [Phase-plug placeholder model](phase-plug-placeholder-model.md)
- [Drive-unit registration](drive-unit-registration.md)
- [Front-case profile scaffold](front-case-profile-scaffold.md)
- [FreeCAD construction experiment](freecad/README.md)
- [Modelling strategy](../../investigations/fostex-ft17h-reconstruction/MODELLING-STRATEGY.md)
- Measurement and access plan: ../../investigations/fostex-ft17h-reconstruction/measurement-plan.md

## Validation status

The assembly macro was syntax-checked outside FreeCAD. The current execution environment does not contain the FreeCAD Python module, so FreeCAD recompute, shape-validity, save/reopen and drawing-overlay results remain pending. Run the macro in FreeCAD 1.1.3 and record these outcomes separately.

## Geometry and acoustic model direction

The FT17H is the stock reference for three related but distinct objectives: reconstruct the stock unit and its component relationships; investigate bounded horn/phase-plug adaptations; and develop reusable modelling knowledge for a future compression-driver tweeter intended for coaxial integration with the Beta-12LTA. The future driver is a separate design projection, not a dimensional derivative of the FT17H.

The model must describe acoustic relationships as well as dimensions. See the [driver model architecture](../../investigations/fostex-ft17h-reconstruction/DRIVER-MODEL-ARCHITECTURE.md) and [parameterised phase-plug acoustic model](freecad/python/ft17h/acoustics/phase_plug_model.py).
