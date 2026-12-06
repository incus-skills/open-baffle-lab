# Baffle geometry as an acoustic design variable

## Origin and status

The project treats baffle geometry as part of the acoustic system, not merely a driver mounting panel. The inherited working note proposes using baffle width, outline, folds and driver placement to influence dipole radiation and crossover integration.

This document is an investigation record, not an accepted geometry specification. The simplified claims in the earlier note should not be used directly to select a crossover order or baffle dimensions.

## Initial modelling arrangement

The first complete-system model will place the Alpha-15A, Beta-12LTA and FT17H on **one continuous baffle**. This is the reference arrangement for the initial model; it does not imply that dimensions, outline or driver positions have been selected.

The first bass comparison will retain that common baffle arrangement and compare:
1. a flat open-baffle Alpha-15A mounting; and
2. a slot-loaded Alpha-15A variant, once the slot/cavity surfaces and openings are explicitly defined.

Separate baffles and an Alpha-15A H-frame are deferred alternative implementations. They should remain separate comparison branches and should not be allowed to change the definition of the initial continuous-baffle reference.

The slot-loaded variant is not yet a fully specified SLOB, ripole, U-frame or other topology. Historical notes use these terms for different arrangements and make quantitative claims that require source checking and geometry-specific validation. The intended topology must be drawn and dimensioned before its model can be interpreted.

## Physical starting point

An open-baffle driver radiates toward both sides. At low frequencies, the front and rear contributions can partially cancel because they travel around the baffle and arrive with frequency- and direction-dependent phase differences. The resulting response depends on more than a single width: outline, driver position, observation angle, finite baffle dimensions, folds or cavities, nearby boundaries and the radiator's own directivity all matter.

A characteristic frequency such as

\[
f_c \sim \frac{c}{2W}
\]

can be a useful scale estimate when W is a relevant effective path dimension and the geometry/definition is stated. It is not, by itself, a universal sharp cutoff, a complete transfer function, or proof of a fixed peak and null at specified multiples of that frequency.

The phrase “dipole roll-off” also needs a defined reference region and geometry. The asymptotic low-frequency behaviour of a finite dipole and the detailed transition region should not be conflated.

## Claims to investigate

The inherited note makes the following proposals or claims:

1. An 18-inch baffle implies a characteristic frequency near 375 Hz using c/(2W).
2. The Alpha-15A may be crossed to the Beta-12LTA around 200 Hz with the baffle contributing part of the low-pass behaviour.
3. A tapered baffle may give each driver a different effective baffle width.
4. Asymmetric driver placement may spread or alter response features.
5. Folded, stepped, U-frame or H-frame geometries may alter effective path length and low-frequency behaviour.
6. The Beta-12LTA's cone directivity may contribute useful high-frequency attenuation near its transition to the FT17H.
7. Baffle edge diffraction and driver directivity may affect the upper-band integration.

Each item needs geometry-specific analysis. In particular, a baffle does not provide a simple independent filter that can automatically be added to an electrical filter slope.

## Crossover implications

The acoustic output of a driver is a complex, frequency- and angle-dependent quantity. A useful system analysis must combine the driver's electrical response, electro-mechanical behaviour, baffle radiation, crossover network and relative phase/time alignment.

Do not infer that a 6 dB/octave acoustic contribution automatically permits reducing an electrical crossover by one order. Establish the actual complex acoustic transfer functions for the drivers in their intended geometry, then evaluate their sum over frequency and angle.

Likewise, a baffle feature cannot be assumed to “do phase work” in a way that guarantees cleaner time alignment. Phase must be evaluated from the resulting transfer functions.

The current initial placement and observation references are recorded separately in [initial baffle placement and listening reference](initial-baffle-placement-and-listening-reference.md). In particular, the nominal Beta-12LTA ear-height reference, Alpha-15A floor-interaction objective, unresolved FT17H position and nominal stock information should not be mistaken for selected baffle dimensions or a completed layout.

## Intended surface versus physical realisation

The geometry description should distinguish the intended mounting surface from the way it is manufactured.

A useful parameterisation defines a target surface/profile in the baffle coordinate system, then locates each driver's mounting reference on that surface. The flat continuous-baffle reference is the planar, zero-curvature case: the mounting references share one plane and their nominal surface orientations are parallel.

A curved target is described by changing the profile/surface parameters. Driver mounting positions sample the target surface; nominal local panel orientations may be derived from its tangent or normal. The driver acoustic/radiation axis remains independently adjustable rather than being forced to follow the panel normal.

The same target may be realised by a continuously curved single baffle or approximated by multiple planar panels. For the latter, panel positions and orientations approximate the target surface at chosen segments or driver locations. These realisations are not acoustically interchangeable by definition: panel edges, seams, gaps, finite thickness, front/rear geometry, supports and mutual interactions remain properties of the realised construction.

No particular curve family is prescribed. A radius, spline, control points or sampled profile may be appropriate depending on the geometry being investigated. Nor is curvature necessarily restricted to one axis; horizontal and vertical profile changes can be kept separate where useful.

This separation permits comparisons to ask two different questions:
- What changes when the intended surface itself changes from flat to curved?
- What changes when a given target surface is realised continuously or as a faceted set of panels?

The initial flat continuous baffle remains the reference. Curvature, segmentation and construction method are open perturbations, not adopted design decisions.

## Candidate variables

- Baffle width and height.
- Outline: rectangular, tapered, curved or asymmetric.
- Driver coordinates and offsets from edges.
- Driver orientation and spacing.
- Flat baffle versus a clearly defined slot-loaded bass geometry.
- Baffle thickness, edge treatment and structural compliance.
- Front/rear clearance and room/floor proximity.
- For slot loading: slot location, width, length, depth, cross-section, termination/opening geometry and driver-to-slot relationship.

Change one variable at a time for initial comparisons, then examine interactions where they are likely to matter.

## Evaluation quantities

At minimum, compare:

- On-axis complex pressure and magnitude.
- Front and rear radiation.
- Horizontal and vertical polar response.
- Frequency and angular location of cancellation features.
- Phase and group delay where relevant.
- Driver excursion and electrical loading when coupled to the acoustic design.
- Slot/cavity resonances, air velocity and compression where applicable.
- Sensitivity to geometry and measurement/model assumptions.

## Open questions

- What initial baffle width, height, outline and thickness should be tested?
- What are the driver coordinates and orientations on the continuous baffle?
- Which geometry is the relevant W for each proposed characteristic-frequency estimate?
- What exact slot-loading topology is intended for the comparison, and what are its surfaces, openings and dimensions?
- Which modelling method can represent the actual two-sided radiators, finite baffle thickness, edge diffraction and slot/cavity behaviour?
- What measurement setup will be used to validate the model?

## Related work

See [issue #1](https://github.com/incus-skills/open-baffle-lab/issues/1) for the baffle geometry and dipole-response investigation, and [the initial model baseline](initial-model-baseline.md) for the first comparison structure.
