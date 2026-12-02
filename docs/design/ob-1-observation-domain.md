# OB-1 observation domain and frequency-response definition

_Status: proposed calibration domain, 2026-12-02. Existing fixture observations and proposed calibration conditions are deliberately distinguished._

See [OB-1 calibration observables: pressure response and reflection symmetry](ob-1-calibration-observables.md) for the analytical basis and the distinction between geometry discrimination and symmetry monitoring.

## Existing implementation: one-frequency field diagnostic

The current implementation is in `validation/open-baffle-pressure-field/run.py`. It accepts one frequency per execution (default 200 Hz), one observation radius (default 1 m), and one solver tolerance. It does not implement a frequency sweep or a peak-frequency calculation.

| Parameter | Existing implementation | Status |
|---|---|---|
| Baffle reference | 508 × 965.2 mm; trial thickness 18 mm | Geometry fixture; thickness is not a construction decision |
| Diaphragm centre | (254, 254) mm in the baffle plane | Existing fixture; horizontally centred, vertically offset |
| Observation radius | 1 m | Existing field diagnostic |
| Front-side angles | 0°, 20°, 40°, 60°, 80° | Existing field diagnostic |
| Rear-side points | Mirrored through the plate thickness mid-plane | Existing field diagnostic |
| Plane | x-z plane, with y fixed at diaphragm-centre coordinate | Existing field diagnostic |
| Angular reference | From the outward normal of each side | Geometric interpretation of the mirrored construction |
| Frequency | One value, default 200 Hz | No sweep or frequency sampling grid exists |
| Source | Prescribed global +Z diaphragm velocity, 1 m/s | No electromechanical driver model |
| Medium | \(c=343\,\mathrm{m/s}\), \(\rho=1.22\,\mathrm{kg/m^3}\) | Existing fixture constants |

### Exact observation-point construction

Let the diaphragm centre in the baffle plane be \((x_c,y_c)=(0.254,0.254)\,\mathrm{m}\), the plate thickness be \(t=0.018\,\mathrm{m}\), the mid-plane be \(z_m=t/2\), the observation radius be \(r=1\,\mathrm{m}\), and the angle be \(\theta\).

The implementation constructs:

\[
\begin{aligned}
x(\theta)&=x_c+r\sin\theta,\\
y(\theta)&=y_c,\\
z_{\mathrm{front}}(\theta)&=z_m+r\cos\theta,\\
z_{\mathrm{rear}}(\theta)&=z_m-r\cos\theta.
\end{aligned}
\]

Thus the front and rear points have identical x and y coordinates and are exact reflections about the plate mid-plane. Each point is 1 m from the diaphragm centre. The front angle is measured from +Z; the mirrored rear angle is equivalently measured from the rear side's outward normal (−Z). The current JSON/CSV field name `angle_deg_from_positive_z` describes the generating angle and should not be interpreted as saying that the rear point lies in the +Z half-space.

The five samples form a sparse angular diagnostic in one plane. They are not an angularly converged polar response or a full spherical observation domain.

## Proposed calibration observation domain

The following values are candidates for the first frequency-domain calibration. They are not yet validated as sufficient for every later geometry class.

| Parameter | Proposed value | Status / qualification |
|---|---|---|
| Radius | 1 m from diaphragm centre | Retain the existing field-diagnostic distance |
| Front angles | 0°, 20°, 40°, 60°, 80° | Retain the existing x-z plane samples |
| Rear angles | Exact mirrored counterparts | Retain for symmetry/integrity monitoring and two-sided field preservation |
| Plane | x-z plane through diaphragm centre | Initial observation arc only |
| Frequency band | 50–500 Hz | Candidate band; covers the simple width/height characteristic scales but is not a universal calibration band |
| Initial frequency grid | Logarithmic, 1/12-octave spacing or finer | Candidate sampling; locally refine around any response feature used as a derived readout |
| Source | 1 m/s prescribed global +Z velocity | Hold fixed for the geometry comparison |
| Medium | \(c=343\,\mathrm{m/s}\), \(\rho=1.22\,\mathrm{kg/m^3}\) | Hold fixed for the comparison |

At 1/12-octave spacing, 50–500 Hz gives approximately 41 samples including the endpoints. The grid is a starting representation, not proof that narrow features or local maxima are resolved. If a peak statistic is to be reported, refine the frequency grid around the candidate maximum and test its stability against that refinement.

The simple scales \(c/(2W)\approx338\,\mathrm{Hz}\) for the 508 mm width and \(c/(2H)\approx178\,\mathrm{Hz}\) for the 965.2 mm height help explain the candidate band. They do not predict a unique dipole peak or define a physical transition frequency.

## Quantities retained over this domain

1. **Primary discriminator:** complex front-side pressure \(P_{\mathrm{front}}(f,\theta)\), retaining real and imaginary parts (or equivalent magnitude and phase) at every frequency and angle.
2. **Derived readout:** on-axis magnitude \(|P_{\mathrm{front}}(f,0)|\).
3. **Derived spatial readout:** angular pressure pattern at selected frequencies, selected after inspecting the response (for example, a low-frequency point, a feature frequency if one exists, and a higher-frequency point within the band).
4. **Integrity monitor:** mirrored antisymmetry residual, scaled by the global maximum reference front pressure rather than local pressure at each point.
5. **Conditional derived readout:** \(f_{\mathrm{peak}}\), only if an interior, resolved and numerically reproducible local maximum exists under a recorded selection rule.

The front/rear ratio is not a primary discriminator within the reflection-symmetric free-field envelope. The full rear pressure remains part of the retained output.

## Candidate geometry probe

Issue [#29](https://github.com/incus-skills/open-baffle-lab/issues/29) tracks a candidate 10% reduction in baffle height, from 965.2 mm to 868.68 mm. The proposed comparison keeps width, diaphragm centre (254, 254 mm), piston area, trial thickness, prescribed velocity, medium and observation coordinates fixed.

This is a single-parameter investigative probe, not a selected design or a claim that a peak frequency must shift by 10%. The expected effect must be measured from the complex pressure field. The reference and perturbed geometries each require their own mesh-resolution and solver-tolerance assessment before a numerical-discrimination claim can be made.

## Calibration envelope and exclusions

This proposed domain is for the current idealised flat rectangular baffle and flush area-equivalent piston in free field. It does not automatically cover:
- floor or room reflections;
- slot, cavity, U-frame or H-frame loading;
- split or independently mounted baffles;
- asymmetric geometry or source placement;
- a different driver surface, surround, cone rim, gap or leakage model;
- driver electromechanics, crossover or multi-way integration.

Expanding the envelope may require a different observation domain and additional quantities. Such expansion should preserve this calibration record rather than silently replacing its scope.

## Current status and next work

- The existing one-frequency diagnostic's geometry, point construction, angle convention, source and medium have been inspected in code.
- The existing diagnostic has no frequency sweep, frequency grid, peak detector or frequency-domain QoI calculation.
- The proposed observation domain and grid have not yet been executed.
- Issue [#29](https://github.com/incus-skills/open-baffle-lab/issues/29) tracks frequency-sweep implementation, the candidate height perturbation, and separate numerical-variation assessment for both geometries.

No numerical acceptance threshold or geometry selection is established here.
