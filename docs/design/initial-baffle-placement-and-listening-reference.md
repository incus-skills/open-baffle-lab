# Initial baffle placement and listening reference

## Status and purpose

This record captures the initial physical placement and observation assumptions for the three-driver open-baffle investigation. It is a provisional reference for subsequent geometry and free-field modelling, not a finished baffle specification or a set of validated acoustic optima.

Distinguish:
- **Reference choices:** coordinates or reference relationships adopted to make an initial model possible.
- **Placement objectives:** effects the investigation intends to explore.
- **Provisional material information:** anticipated stock, not a mandatory design envelope.
- **Unresolved variables:** values intentionally left open for later investigation.

No finished baffle dimensions, driver coordinates beyond the stated reference relationship, crossover, or construction decision are established here.

## Initial driver placement

The initial physical arrangement remains one continuous baffle carrying the Alpha-15A, Beta-12LTA and FT17H.

| Driver | Initial reference or objective | Current status |
|---|---|---|
| Eminence Beta-12LTA | Physical driver centre at nominal seated ear height | Initial vertical placement reference |
| Eminence Alpha-15A | Position to be investigated for useful floor interaction / floor-bounce behaviour | Placement objective; coordinate unresolved |
| Fostex FT17H | Position to be considered in relation to the Beta-12LTA and their integration | Unresolved; no position selected |

The Beta-12LTA centre is the initial geometric reference for the nominal listening axis. Its physical centre is a convenient placement datum; it is not assumed to coincide exactly with its frequency-dependent acoustic centre.

The Alpha-15A is not assigned a height by this record. Floor interaction depends on source and listener geometry, frequency, phase and radiation characteristics; proximity to the floor is not assumed to be uniformly beneficial.

The FT17H is not automatically assigned above the Beta-12LTA. Its relative position remains open for investigation, including vertical separation, radiation characteristics and acoustic integration through their eventual shared operating region.

Horizontal asymmetry, mirrored left/right arrangements and identical left/right arrangements remain comparison variables. No stereo layout is selected.

## Listener reference

The current intended listening context is a 6-foot-tall listener in a Stressless Large recliner, at mid-recline. The following values are estimates supplied for the initial model:

| Parameter | Initial value | Qualification |
|---|---:|---|
| Listener height | 6 ft (approximately 183 cm) | Supplied estimate |
| Recliner | Stressless, Large | Supplied context |
| Seat height | approximately 430 mm | Approximate |
| Seated ear height above seat | approximately 610–660 mm upright | Anthropometric estimate |
| Mid-recline torso angle | approximately 15–20° | Estimate |
| Estimated ear height above floor | 960–1,070 mm | Approximate interval |
| Nominal ear height above floor | 1,020 mm | Working reference |

The nominal 1,020 mm ear height defines the initial listening reference point and the Beta-12LTA physical-centre height. The 960–1,070 mm interval is retained as an initial vertical observation interval, not a guaranteed physiological range or an acceptance tolerance. Actual seated geometry may be checked later.

## Listener distance and free-field observation geometry

Listener distance is an explicit model parameter from the outset, even though no numerical value has yet been selected.

- Record a nominal listener distance measured from a declared baffle reference plane to the nominal listening position.
- Choose a provisional value later that represents a plausible intended listening position and is useful for free-field observation; do not describe it as universally or intrinsically ideal.
- Retain distance as an observation-geometry variable, not a baffle dimension or a driver-placement constraint.
- Evaluate the combined complex field at finite observation positions so that source-to-observer distances, relative arrival times, spherical spreading and angular response can be represented where the model supports them.
- Treat toe-in / loudspeaker orientation as a separate variable from listener distance.
- Include horizontal and vertical off-axis observations around the nominal listening axis as useful; their sampling domain remains to be specified.

The initial free-field model excludes room reflections. Listener distance still matters to finite-distance coherent summation of spatially separated drivers; it is not merely a toe-in parameter. Later room modelling can retain the loudspeaker and listener geometry while adding room boundaries, reflections, absorption and room-relative placement.

## Geometry reference convention

For a future parameterised layout, represent each driver centre relative to a declared baffle coordinate system, for example:

- (x): horizontal coordinate across the baffle;
- (y): vertical coordinate above the floor;
- (z): depth relative to the baffle reference plane.

The Beta-12LTA nominal vertical reference is therefore (y_{\mathrm{Beta}} = 1{,}020\;\mathrm{mm}) in this convention. This is a reference relationship, not a complete coordinate assignment. The Alpha-15A and FT17H coordinates remain variables.

Keep three geometries distinguishable:
1. **Loudspeaker geometry:** baffle, driver positions and orientations.
2. **Observation geometry:** listener distance, ear height, observation angle and orientation.
3. **Environmental geometry:** floor and, in later work, room boundaries and acoustic properties.

This separation permits observation position or environment to change without silently changing the loudspeaker reference geometry.

## Intended surface and geometry parameterisation

The layout should describe the **intended baffle surface** independently of the construction used to realise it. This allows a flat reference, a curved target and different physical approximations of that target to share one spatial parameterisation.

For an initial parameterised representation:

- Define a baffle reference coordinate system and a target surface/profile in it.
- Define each driver's mounting reference location on that surface. The driver's centre position is obtained from the surface at its declared in-plane coordinates, with any explicit stand-off or recess retained separately.
- Derive a nominal local surface orientation from the surface tangent/normal at that location, while retaining driver-axis orientation as a separately adjustable quantity. A driver need not necessarily point along the local surface normal.
- Keep the surface description independent of its physical realisation.

The **flat reference case** is the zero-curvature/single-plane case: all mounting reference locations lie on the same plane and the nominal local surface orientations are parallel. This is the starting geometry, not a permanent constraint.

A **curved target case** changes the surface/profile parameters. Driver mounting locations then sample that target surface and their nominal local orientations can follow its local tangent/normal. The target may subsequently be realised as either:

1. a continuously curved single baffle; or
2. a set of separate, individually planar panels whose positions and orientations approximate the target surface.

These are different physical realisations of a related intended geometry. Their seams, gaps, finite edges, panel thicknesses, supports and front/rear interactions remain distinct physical/acoustic features and must not be assumed equivalent merely because the mounting reference points approximate the same curve.

The initial representation should allow curvature in the relevant profile direction without presuming that the final design is a circular arc. A radius, spline/control points, sampled profile or another suitable description may be selected when a concrete geometry comparison requires it. Horizontal and vertical curvature can remain separate degrees of freedom if later observations justify them.

Surface-following orientation is a useful default relationship, not a locked rule. Driver-axis orientation, local panel orientation and target-surface orientation should remain distinguishable so that directivity and integration can be investigated without changing the intended surface itself.

No curved profile, radius, panel count, panel angle or construction method is selected by this parameterisation. The flat continuous baffle remains the initial reference; curved and faceted forms are geometry perturbations to compare against it.

## Provisional baffle material and stock information

The currently anticipated initial baffle stock is:

| Property | Nominal information |
|---|---:|
| Material | Hardwood plywood |
| Length | 2,440 mm |
| Width | 1,220 mm |
| Thickness | 18 mm |

These are nominal stock figures, not hard constraints or accepted finished-baffle dimensions. They do not require the finished baffle to fit within one sheet, prohibit joints or additional material, or establish that 18 mm is the final baffle thickness. Actual material construction and properties have not been characterised.

Retain thickness as a provisional geometry/material parameter because it can affect finite-edge geometry, mounting, structural behaviour and the front-to-rear path. Do not treat the nominal 18 mm as a fixed model input until the material and construction are confirmed for the relevant projection.

## Variables and open questions

- Numerical nominal listener distance and the baffle plane/reference from which it is measured.
- Actual seated ear height and listening posture.
- Alpha-15A vertical and horizontal position and the resulting floor interaction.
- FT17H position relative to the Beta-12LTA.
- Horizontal driver offsets and whether left/right layouts should be identical or mirrored.
- Driver orientations and toe-in.
- Finished baffle width, height, outline, thickness and edge treatment.
- Actual plywood construction and whether the anticipated stock is used.
- Observation angles and the spatial extent over which free-field integration is to be compared.
- Later room geometry and loudspeaker/listener positions relative to boundaries.

## Interpretation boundary

These initial references make a spatial investigation possible; they do not predict stereo imaging or establish acoustic quality. The current three-driver exploratory sweep did not use these positions and did not calculate baffle transfer or coherent three-driver acoustic summation. The existing OB-1 validation fixture is a separate idealised single-piston case, not this three-driver layout.

Before interpreting placement comparisons as design evidence, the modelling method must represent the relevant finite baffle, two-sided radiation, edge diffraction, driver directivity and phase-coherent multi-source field with suitable validation. Physical measurements will eventually provide a further correspondence check.

## Related records

- [Baffle geometry as an acoustic design variable](baffle-geometry.md)
- [Three-way open-baffle system](three-way-open-baffle.md)
- [Measurement and characterisation methodology](measurement-and-characterisation-methodology.md)
- [Three-driver exploratory sweep](../../validation/three-driver-exploratory/README.md)
