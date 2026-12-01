# Baffle geometry as an acoustic design variable

## Origin and status

The project treats baffle geometry as part of the acoustic system, not merely a driver mounting panel. The inherited working note proposes using baffle width, outline, folds and driver placement to influence dipole radiation and crossover integration.

This document is an investigation record, not an accepted geometry specification. The simplified claims in the earlier note should not be used directly to select a crossover order or baffle dimensions.

## Physical starting point

An open-baffle driver radiates toward both sides. At low frequencies, the front and rear contributions can partially cancel because they travel around the baffle and arrive with frequency- and direction-dependent phase differences. The resulting response depends on more than a single width: outline, driver position, observation angle, finite baffle dimensions, folds or cavities, nearby boundaries and the radiator's own directivity all matter.

A characteristic frequency such as

\[
f_c \sim \frac{c}{2W}
\]

can be a useful scale estimate when (W) is a relevant effective path dimension and the geometry/definition is stated. It is not, by itself, a universal sharp cutoff, a complete transfer function, or proof of a fixed peak and null at specified multiples of that frequency.

The phrase “dipole roll-off” also needs a defined reference region and geometry. The asymptotic low-frequency behaviour of a finite dipole and the detailed transition region should not be conflated.

## Claims to investigate

The inherited note makes the following proposals or claims:

1. An 18-inch baffle implies a characteristic frequency near 375 Hz using (c/(2W)).
2. The Alpha-15A may be crossed to the Beta-12LTA around 200 Hz with the baffle contributing part of the low-pass behaviour.
3. A tapered baffle may give each driver a different effective baffle width.
4. Asymmetric driver placement may spread or alter response features.
5. Folded, stepped, U-frame or H-frame arrangements may alter effective path length and low-frequency behaviour.
6. The Beta-12LTA's cone directivity may contribute useful high-frequency attenuation near its transition to the FT17H.
7. Baffle edge diffraction and driver directivity may affect the upper-band integration.

Each item needs geometry-specific analysis. In particular, a baffle does not provide a simple independent filter that can automatically be added to an electrical filter slope.

## Crossover implications

The acoustic output of a driver is a complex, frequency- and angle-dependent quantity. A useful system analysis must combine the driver's electrical response, electro-mechanical behaviour, baffle radiation, crossover network and relative phase/time alignment.

Do not infer that a 6 dB/octave acoustic contribution automatically permits reducing an electrical crossover by one order. Establish the actual complex acoustic transfer functions for the drivers in their intended geometry, then evaluate their sum over frequency and angle.

Likewise, a baffle feature cannot be assumed to “do phase work” in a way that guarantees cleaner time alignment. Phase must be evaluated from the resulting transfer functions.

## Candidate variables

- Baffle width and height.
- Outline: rectangular, tapered, curved or asymmetric.
- Driver coordinates and offsets from edges.
- Driver orientation and spacing.
- Flat baffle versus U-frame, H-frame, folded or stepped forms.
- Baffle thickness, edge treatment and structural compliance.
- Front/rear clearance and room/floor proximity.

Change one variable at a time for initial comparisons, then examine interactions where they are likely to matter.

## Evaluation quantities

At minimum, compare:

- On-axis complex pressure and magnitude.
- Front and rear radiation.
- Horizontal and vertical polar response.
- Frequency and angular location of cancellation features.
- Phase and group delay where relevant.
- Driver excursion and electrical loading when coupled to the acoustic design.
- Sensitivity to geometry and measurement/model assumptions.

## Open questions

- Is the intended system one continuous baffle or multiple physically separate baffles?
- What are the initial candidate dimensions and driver coordinates?
- Which geometry is the relevant (W) for each proposed characteristic-frequency estimate?
- Which modelling method can represent the actual two-sided radiators, finite baffle thickness and edge diffraction?
- What measurement setup will be used to validate the model?

## Related work

See the repository issue tracker for the baffle geometry and dipole-response investigation. Historical notes and source references should be migrated with their provenance before being treated as project evidence.
