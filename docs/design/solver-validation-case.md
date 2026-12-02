# Bounded open-baffle solver validation case

_Status: PS-1 characterised; OB-1 geometry/topology and BEM import/source-space gates passed; no OB-1 pressure solve yet, 2026-12-02_

## Question

Can the selected exterior-acoustic solver represent the radiation of a finite open-baffle source with correct front/rear phase, edge diffraction and complex pressure summation?

This is a solver-validation case, not a final loudspeaker design. It deliberately excludes crossover design, room response, baffle flexibility, slot loading and the complete three-way system. Passing this case would establish only the tested acoustic representation and parameter range.

## Why begin here

The current system baseline is a continuous baffle carrying the Alpha-15A, Beta-12LTA and FT17H. Attempting that complete model immediately would combine several unresolved questions: source data, geometry, two-sided diaphragm radiation, multi-driver phase references, mesh convergence and electrical/acoustic coupling.

A bounded sequence isolates those questions:

1. Validate the solver against a simple analytical radiator.
2. Validate its representation of a finite open-baffle dipole.
3. Only then introduce the Alpha-15A source surrogate and the full reference baffle.
4. Add other drivers and crossover behaviour after their acoustic and electrical interfaces are independently defensible.

The first analytical case should be a pulsating sphere with prescribed radial velocity, or another analytically tractable closed radiator. Compare complex pressure (magnitude and phase) at field points against its analytical outgoing-wave solution. Source inspection has now identified a direct velocity-input path in ElectroacouPy's lower-level BEM class. Its constructor accepts a velocity array for each radiating physical surface group, in addition to the mesh, frequency array and domain. The high-level workflow associates BEM surfaces with LEM driver/enclosure objects, but the lower-level class can be used for a controlled acoustic calibration without making the Alpha-15A LEM part of the test. This is a source-code finding, not yet an executed validation.

## Case PS-1 — pulsating-sphere analytical calibration

The first executable case is implemented in [validation/pulsating-sphere](../../validation/pulsating-sphere/README.md). It uses a closed sphere with prescribed uniform outward radial velocity, avoiding any dependency on the loudspeaker drivers or baffle geometry.

For sphere radius \(a\), outward radial velocity \(U\), observation radius \(r\), angular frequency \(\omega\), and \(k=\omega/c\), the reference pressure is

\[
p(r,\omega)=\frac{j\omega\rho U a^2}{r(1+jka)}\exp[-jk(r-a)].
\]

The convention is \(e^{+j\omega t}\) time dependence and \(e^{-jkr}\) outgoing waves, matching the sign convention used by the inspected ElectroacouPy BEM implementation. The implementation evaluates complex pressure, not SPL alone.

The initial runner generates a Gmsh MSH 2.2 sphere, assigns its surface to physical group 1, prescribes 1 m/s outward normal velocity, solves at 200, 400, 800 and 1200 Hz, and samples three orthogonal points at equal radius. It records the complex BEM and analytical pressures, relative complex error and spherical-symmetry spread.

The default radius is 50 mm, observation radius 150 mm, and target mesh size approximately one sixth of the radius. These are calibration parameters, not loudspeaker dimensions. The workflow currently treats successful execution and finite complex output as an execution gate only. No numerical acceptance threshold is pre-adopted. Mesh refinement and inspection of magnitude, phase and symmetry are required before this calibration can be accepted.

This closed-radiator case does not validate the open-baffle two-sided source convention, finite-edge diffraction or the complete loudspeaker model. Those remain separate questions.

### PS-1 observed mesh sensitivity

The four-resolution workflow series has now executed successfully. Geometry,
medium, prescribed velocity, frequencies, observation points and solver
tolerance were held fixed while the target mesh size changed:

| Target size | Triangles | Maximum complex error, 200–1200 Hz |
|---|---:|---:|
| 12.5 mm | 534 | 0.889–1.139% |
| 8.333 mm | 1,142 | 0.413–0.530% |
| 6.25 mm | 2,106 | 0.223–0.287% |
| 5 mm | 3,154 | 0.149–0.191% |

The maximum complex error decreases at every tested frequency and every
refinement step. The observed interval-wise error-scaling exponents are
approximately 1.82–2.13, consistent with a roughly second-order trend over
these meshes. This is an empirical description of this sequence, not proof
that an asymptotic regime has been reached.

At the finest mesh, the BEM magnitude remains slightly below the analytical
magnitude (approximately 0.13–0.19%); phase disagreement is small. The
relative pressure spread among the three orthogonal field points is
approximately 0.0003–0.0018%. These observations support rotational
consistency and a small, steadily reducing discretization error for this
closed-sphere case.

PS-1 is therefore sufficiently characterised to proceed to the next bounded
solver question, OB-1, without treating the sphere result as universal solver
acceptance. Preserve the residual magnitude bias and the tested frequency,
geometry, mesh and solver range as limitations. OB-1 must independently test
the two-sided diaphragm convention, finite baffle boundary and edge radiation;
PS-1 does not validate those capabilities.

## Case OB-1 — finite rectangular open-baffle dipole

### Geometry projection

Use the published Martin J. King geometry as a reproducible reference projection, not as an adopted construction design:

- rectangular baffle: 20 in wide × 38 in high;
- Alpha-15A reference centre: 10 in above the bottom edge and on the baffle centreline;
- no midrange or tweeter in this case.

The published paper documents these dimensions and position for a different two-way system. It does not establish the final three-way layout or the baffle thickness required here. See [King, Designing a Passive Two Way Open Baffle Speaker System, Part 1](https://www.quarter-wave.com/OBs/OB_Design_Part_1.pdf).

Other geometry ideas remain separate candidate projections: an approximately 18 in width, a tapered or wider-bottom outline, asymmetric Alpha-15A placement, and a folded or stepped lower section. A related three-way layout hypothesis places the Alpha-15A near the floor, the Beta-12LTA higher, and the FT17H close to the Beta. None of these alternatives is selected or tested by OB-1. The 20 × 38 in reference is chosen here for reproducibility and solver validation, not to supersede those projections or settle the final continuous-versus-separate-baffle question.
As a simple fit comparison, an 18 in (457.2 mm) width with the same 385 mm nominal driver outside diameter leaves about 36 mm of basket clearance on each side if the Alpha is centred, compared with 61.5 mm on the 20 in reference. This is a geometric constraint to carry into any 18 in projection, not evidence for or against its acoustic performance.

For the initial acoustic source, use a flat circular diaphragm surrogate with area \(S_d = 856\,\mathrm{cm}^2\), equivalent to a diameter of approximately 330 mm. This is an area-equivalent piston approximation, not a claim that the actual cone is flat or has that exact radiating contour. The repository's [Alpha-15A parameter note](../eminence_alpha-15a_TS.md) records the source and measurement context for the area value; confirm the actual driver revision and source provenance before treating it as a measured property of the user's units.

A dimensional sanity check is possible before CAD: the reference baffle is 508 × 965.2 mm, with the driver centre at (254, 254) mm if the published horizontal-centre position is used. The repository driver note lists 385 mm overall diameter and 352 mm cut-out. On those nominal dimensions, the basket has about 61.5 mm clearance to the left, right and bottom edges, while the cut-out leaves about 78 mm of baffle land at those edges. These are geometric estimates, not a mounting/interference verification; confirm the actual driver's frame, mounting holes and sample dimensions before treating them as physical fit evidence.

The baffle must be represented as a finite-thickness rigid body if the chosen BEM formulation requires a closed exterior boundary. Thickness remains a model parameter, not a design decision. Do not invent a material or construction thickness: use a clearly labelled trial value only if needed to test the mesh/API, and retain it as a sensitivity variable. The model should make the front face, rear face, perimeter edges and diaphragm surfaces separately identifiable.

### Geometry fixture implementation

The first OB-1 geometry/API fixture is implemented in `validation/open-baffle-geometry/`. It uses the 20 × 38 in reference plate, the 856 cm² area-equivalent circular piston, and a trial 18 mm plate thickness. The thickness is exposed as a parameter and is not a construction selection. Gmsh exports MSH 2.2 with separate physical groups for front/rear stationary baffle faces, front/rear diaphragm faces and the outer perimeter.

Inspection of the first generated mesh showed that the cylindrical aperture-wall closure was not an appropriate exposed boundary for the idealised flush-piston case: it is an internal piston/baffle interface, not a surface exposed to the exterior acoustic domain. The revised fixture therefore omits that wall from the exported physical surface mesh and welds coincident nodes along the diaphragm/baffle seams. The resulting acoustic boundary consists of the continuous front and rear baffle planes (each split into stationary and driven groups) plus the outer perimeter. No surround, cone rim, clearance gap or leakage path is represented; those remain separate physical-model questions.

The script now audits edge incidence and orientation across the complete exported surface mesh before checking triangle winding against one global +Z diaphragm-motion vector. The intended projections are positive on the front diaphragm and negative on the rear. A passing geometry audit establishes a closed, consistently oriented surface mesh and the intended source-group orientation for this idealised fixture. It still does not establish BEM boundary-condition correctness or acoustic validity. This stage deliberately stops before a BEM solve.

### Source boundary condition

The physical boundary condition for this isolated acoustic case is a prescribed harmonic diaphragm velocity, with a stated reference amplitude (for example, 1 m/s) and retained complex phase. This describes the validation target, not an assertion that ElectroacouPy's high-level API exposes a direct setter. If the high-level workflow requires LEM-derived velocity, use a clearly identified synthetic source or a documented measured-acceleration input path; keep that source-generation step separately inspectable.

The physical diaphragm motion is the same displacement on its front and rear faces. Because the outward surface normals point in opposite directions, the corresponding normal-velocity signs must be consistent with that geometry. The inspected mesh loader also imposes a concrete format requirement: ElectroacouPy accepts Gmsh MSH v2 ASCII or MED input, and checks that an `.msh` file is version 2. Generate the validation mesh as MSH 2.2 and preserve its physical surface groups. This is an implementation constraint, not a physical-design constraint.

The inspected implementation calculates a direction correction for each triangle by projecting the supplied global direction vector onto that triangle's mesh normal. If the front and rear diaphragm groups have oppositely oriented normals, supplying the same global displacement direction for both groups should produce opposite normal-velocity signs. This is the intended representation to test. Without direction vectors, the implementation applies the same normal coefficient to both groups, which would not represent one diaphragm moving in a single global direction. Verify actual mesh normals and numerical phase before accepting the result.

A direct BEM setup can express the controlled source as follows; `front_group` and `rear_group` are Gmsh physical surface-group identifiers and the mesh must contain the corresponding oriented surfaces:

```python
import numpy as np
from electroacPy.acousticSim.bem import bem

frequency = np.geomspace(20.0, 1000.0, 81)
velocity = np.ones(frequency.shape, dtype=complex)
study = bem(
    mesh_path,
    [front_group, rear_group],
    [velocity.copy(), velocity.copy()],
    frequency,
    domain="exterior",
    direction=[[0, 0, 1], [0, 0, 1]],
)
study.solve()
pressure = study.getMicPressure(microphone_positions)
```

This snippet records the inspected constructor contract; it has not yet been executed. Do not yet use the Alpha-15A T/S model to derive voltage-to-velocity response. That is a later coupling question and requires source data for the actual drivers or an explicitly selected manufacturer-data projection.

### ElectroAcouPy import and source-space construction audit

The next bounded stage is implemented in [validation/open-baffle-bem-import](../../validation/open-baffle-bem-import/README.md). It imports the generated MSH 2.2 fixture through Bempp and instantiates the pinned ElectroAcouPy lower-level `bem` wrapper with only physical groups 3 and 4 as radiating elements. Both receive the same global +Z direction and a prescribed 1 m/s complex velocity at one diagnostic frequency.

The audit checks that all five physical groups and their triangle counts survive import, the imported front/rear normals retain opposite projections, each source space contains only its intended diaphragm group, and the wrapper's direction-correction arrays match the imported triangle-normal projections. The full mesh remains the pressure-boundary grid; the stationary baffle and perimeter groups are not selected as radiating sources and receive no non-zero prescribed source velocity in this setup.

ElectroAcouPy applies an additional leading minus sign when constructing its internal Bempp velocity GridFunction. The audit records those algebraic coefficients separately from the direction-correction projections; it does not infer physical phase from that implementation detail alone.

The workflow deliberately stops after construction and inspection. It does not call `solve()` or `getMicPressure()`. A passing import/source-space audit would establish package/API compatibility and the source-space mapping for this fixture, not a dipole pressure field, phase coherence, edge diffraction or acoustic validity. The subsequent pressure solve remains a separate gate.

#### Observed BEM import/source-space result

The hosted OB-1 workflow passed on the current PR head in [run #20](https://github.com/incus-skills/open-baffle-lab/actions/runs/46814389450). The retained artifact records `electroacPy==2025.7.1` and `bempp-cl==0.4.2`.

Bempp and ElectroAcouPy both imported the 4,368-triangle MSH 2.2 boundary with all five physical groups and their expected counts intact: 1,596 front-baffle, 1,596 rear-baffle, 348 front-diaphragm, 348 rear-diaphragm and 480 perimeter triangles. Imported front/rear diaphragm normal projections against global +Z remained exactly +1 and −1.

The ElectroAcouPy wrapper constructed two source spaces of 348 elements each, exclusively from physical groups 3 and 4. With the same global +Z direction supplied to both, its direction-correction coefficients were +1 on the front and −1 on the rear. The complete 4,368-element mesh remained the pressure-boundary grid (2,186 P1 pressure-space degrees of freedom); stationary groups 1, 2 and 5 were not selected as radiating source spaces.

The wrapper's internal velocity GridFunction coefficients were −1 on the front and +1 on the rear because the implementation applies an additional leading minus sign to the direction-corrected input. This is recorded as a package-internal algebraic convention, not interpreted in isolation as a measured or solved acoustic phase relationship.

This run passed import and source-space construction only. Neither `solve()` nor `getMicPressure()` was called. No pressure field, front/rear acoustic phase, dipole polar, edge diffraction, mesh convergence or OB-1 acoustic validation is established. The next pressure solve remains a separate gate.

### Boundary and environment conditions

- Free field; no floor, wall or room boundary in this case.
- Rigid, stationary baffle.
- No slot, cavity, H-frame or other loading structure.
- One radiating diaphragm only.
- No electrical crossover or amplifier model.
- No assumption of a flexible or acoustically transparent baffle.

These exclusions define the question being tested; they are not claims that the excluded effects are unimportant.

### Frequency and observation domain

Use an initial diagnostic sweep of 20 Hz–1 kHz. With a nominal sound speed of 343 m/s, the simple scale estimate c/(2W) for W = 20 in is approximately 338 Hz. This is only a dimensional reference for choosing a sweep that spans the low-frequency dipole region and the width-related transition; it is not a sharp cutoff or a prediction of the actual finite-baffle response. The sweep is a solver-validation range, not a proposed woofer passband or crossover frequency.

Retain complex pressure at field points and horizontal/vertical polar evaluations. Inspect front and rear radiation separately, including the null and phase relationship. Compare mesh refinements at identical field points and frequencies. A mesh rule such as six elements per wavelength is only an initial sizing heuristic; it is not convergence evidence.

## Validation gates

The case is not passed merely because the software produces a plot.

1. **Analytical radiator:** complex pressure agrees with the selected analytical reference within a declared numerical tolerance over the tested range.
2. **Two-sided source:** front/rear normal velocity signs and phase produce the intended dipole source, with no accidental monopole-like addition or cancellation caused by a sign error.
3. **Finite edges:** the geometry includes the required baffle faces and perimeter surfaces; edge diffraction changes plausibly with geometry and mesh refinement.
4. **Complex field:** pressure magnitude and phase are retained. SPL-only comparison is insufficient.
5. **Convergence:** refine the mesh and solver tolerances; report changes in complex pressure and polar response at fixed sample locations.
6. **Reconstruction:** retain geometry, source boundary condition, coordinate convention, mesh, solver/package version, solver settings, field points and exported complex results.

If the selected solver cannot satisfy a gate, record which capability is missing and whether a different formulation, a reduced model or another tool is needed. Do not compensate for an unvalidated solver limitation by tuning the loudspeaker design.

## What this case can establish

If the analytical and finite-dipole gates pass, the result supports use of the tested solver setup for the tested finite-baffle acoustic-radiation problem and frequency range. It does not validate:

- the Alpha-15A electromechanical model or voltage sensitivity;
- the actual cone's non-piston behaviour;
- the eventual three-way driver coordinates;
- the Beta-12LTA or FT17H radiation models;
- crossover alignment or passive component values;
- floor/room interaction;
- slot, U-frame or H-frame loading;
- baffle vibration or structural-acoustic coupling.

These are subsequent questions, not omissions to be silently filled by assumptions.

## Next projection after validation

Replace the generic source with an Alpha-15A model, keeping its acoustic source definition separable from the baffle geometry. First compare prescribed-velocity radiation against the driver-coupled LEM output. Only then introduce a complete three-way projection and investigate the driver interfaces.

The 20 × 38 in geometry remains a reference branch. A different width, height, thickness, outline or driver position can be introduced as a perturbation without rewriting this validation case as though it had been the final design.

## Tool references

- [ElectroacouPy BEM documentation](https://electroacpy.readthedocs.io/en/latest/ad-bem/): exterior radiation, radiating elements, direction controls and field/polar evaluation.
- [ElectroacouPy geometry and meshing documentation](https://electroacpy.readthedocs.io/en/latest/ab-system-and-mesh/): simplified radiating surfaces, mesh import and surface grouping.
- [ElectroacouPy BEM implementation](https://github.com/TomMunoz3772/electroacPy/blob/92086c1937805126f9da33514a8e0da28f56ce1f/electroacPy/acousticSim/bem.py): direct velocity-array input and triangle-normal direction projection.
- [ElectroacouPy mesh validation](https://github.com/TomMunoz3772/electroacPy/blob/3af5c0228eecd9d0954089f00e6bc2b572f28d36/electroacPy/general/geometry.py): MSH v2 ASCII / MED input requirement.
- [ElectroacouPy system wrapper](https://github.com/TomMunoz3772/electroacPy/blob/10b2a46cd7c7880194c902f244a2132d15b104f2/electroacPy/loudspeakerSystem.py): high-level LEM-to-BEM workflow and `lem_velocity` helper.
- [ElectroacouPy source repository](https://github.com/TomMunoz3772/electroacPy).
- [Initial continuous-baffle model baseline](initial-model-baseline.md).
- [ElectroacouPy BEM suitability assessment](../research/modelling/electroacoupy-bem-assessment.md).


### OB-1 pressure-field symmetry diagnostic

The next stage is implemented in [validation/open-baffle-pressure-field](../../validation/open-baffle-pressure-field/README.md). It performs one prescribed-velocity exterior BEM solve at 200 Hz using the same global +Z piston motion on diaphragm groups 3 and 4. The observation points are mirrored about the plate thickness mid-plane, at a common 1 m radius and five angles in the x-z plane.

The runner retains complex pressure from each face separately and their sum. It checks finite values and verifies that the total field equals the sum of the individual source contributions. It then reports the front/rear pressure relationship for each mirrored pair: normalised antisymmetry residual, magnitude ratio and phase residual from 180 degrees.

For an exactly reflection-symmetric geometry and source, the expected relationship is (p(x,y,z_{mid}+d)=-p(x,y,z_{mid}-d)). This provides a dipole-sign sanity diagnostic without requiring an analytical finite-rectangular-baffle solution. The residual is reported, not judged against a predetermined threshold. Discretisation symmetry, solver behaviour and complex values must be inspected before deciding what mismatch is meaningful.

This is one frequency, one mesh and five angular samples. It is not a frequency response, converged polar, mesh-refinement study, finite-edge validation or Alpha-15A model. A successful run establishes execution and finite complex field evaluation for this fixture only; it does not by itself validate the acoustic model.

#### First hosted pressure-field result

The first OB-1 pressure-field workflow [run #24](https://github.com/incus-skills/open-baffle-lab/actions/runs/46815474418) completed successfully. The 200 Hz exterior solve ran on the 4,368-triangle MSH 2.2 fixture using `electroacPy==2025.7.1`, `bempp-cl==0.4.2`, 1 m/s prescribed global +Z motion and GMRES tolerance `1e-5`. The geometry and import/source-space steps passed before the pressure solve.

The retained result has zero reported discrepancy between the total pressure and the sum of the two individual face contributions. For the five mirrored pairs, the maximum normalised antisymmetry residual was approximately 2.14e-7; front/rear magnitude ratios were within approximately 1.5e-7 of unity, and the maximum phase residual from 180 degrees was approximately 8.9e-6 degrees. Front-side pressure magnitude decreased from approximately 21.286 Pa on-axis to 3.641 Pa at 80 degrees at the 1 m observation radius.

This is positive evidence that the tested global-motion source convention and pinned solver path produce the expected reflection-antisymmetric complex field for this symmetric idealised geometry. It does not establish absolute pressure accuracy, a physically accurate finite-edge response or a validated dipole polar. The angular samples are one frequency and one mesh; no analytic finite-baffle reference, mesh refinement, tolerance study or physical measurement is available. The symmetry residual remains an observed diagnostic, not a predeclared acceptance criterion.


### GMRES convergence and tolerance sensitivity

The first pressure-field run retained finite complex pressure and excellent front/rear reflection symmetry, but it did not capture the GMRES `info` return value. The inspected ElectroAcouPy wrapper discards that value after calling Bempp's GMRES function. Thus the requested tolerance in that first run was not independent evidence that both source solves converged.

The follow-on runner temporarily wraps the installed module's GMRES reference to retain the returned `info`, iteration count and final callback residual for each source solve, then restores the original reference. It requires `info == 0` for both sources. A second solve tightens the requested tolerance from `1e-5` to `1e-6`, with the same mesh, geometry, frequency, source, medium and observation points. The comparison reports complex field and per-face contribution differences without a preselected acceptance threshold.

This isolates requested solver-tolerance sensitivity on one mesh. It does not establish mesh convergence, absolute acoustic accuracy or a validated finite-baffle polar. Bempp's final callback residual is retained as emitted by its iteration counter and is not independently normalised by this runner.


#### First hosted GMRES tolerance result

The GMRES convergence/tolerance workflow passed in [run #33](https://github.com/incus-skills/open-baffle-lab/actions/runs/46816600967). Both source solves returned `info == 0` at both requested tolerances. At `1e-5`, each source took 23 iterations with final Bempp callback residuals approximately 7.60e-6 and 7.65e-6. At `1e-6`, each took 28 iterations with final callback residuals approximately 9.44e-7 and 9.46e-7. These callback values are reported as supplied by Bempp's iteration counter and are not independently normalised.

With all other conditions held fixed, tightening the requested tolerance changed the sampled complex field by at most approximately 3.12e-5 relative (0.00312%) and 6.27e-4 Pa absolute across the total field and individual face contributions. The maximum antisymmetry residual changed from approximately 2.14e-7 to 1.49e-7; both runs reported zero source-summation discrepancy.

This is evidence that both source solves reported convergence and that the sampled field is weakly sensitive to this requested tolerance change on the current mesh. It does not establish that the mesh discretisation error is comparably small, and it is not a mesh-convergence or absolute-accuracy result.


### OB-1 second mesh-resolution comparison

The next OB-1 perturbation generates a second mesh from the same geometry fixture at a 20 mm target size, compared with the existing 25 mm target mesh. Both target sizes are numerical test parameters; neither is a design or convergence selection.

The comparison holds the geometry, 18 mm trial thickness, area-equivalent piston, prescribed global +Z velocity, 200 Hz frequency, medium, GMRES method and `10^{-5}` tolerance, and mirrored observation points fixed. Both meshes must pass the closed-surface/orientation audit, preserve the same five physical groups, and import through the pinned BEM source-space path. Both pressure solves must report GMRES `info == 0` for both source faces.

The retained comparison reports complex differences for the total field and each face contribution, plus changes in reflection-antisymmetry residual. It adopts no numerical threshold. With only two resolutions, the result is mesh-sensitivity evidence, not an asymptotic convergence study, an error bound or absolute acoustic validation.


### Observed OB-1 mesh-resolution result

The 25 mm baseline and 20 mm comparison completed in [hosted workflow #39](https://github.com/incus-skills/open-baffle-lab/actions/runs/46829797546). Both meshes passed the closed two-manifold and consistent-orientation audits, and both BEM runs reported info == 0 for both source solves at 1e-5 requested tolerance.

- Baseline: 4,368 triangles / 6,552 unique edges; no open, non-manifold or inconsistently oriented edges.
- Finer fixture: 6,586 triangles / 9,879 unique edges; no open, non-manifold or inconsistently oriented edges. This is approximately 50.8% more triangles.
- Finer-mesh physical-group counts: 2,472 / 2,472 / 520 / 522 / 600 for front baffle, rear baffle, front diaphragm, rear diaphragm and perimeter. The diaphragm source meshes are not exactly count-matched (520 versus 522), although their computed areas agree to reported precision and their imported normal projections remain +1 / −1.
- Each source solve took 23 GMRES iterations on both meshes. The finer-mesh callback residuals were approximately 6.62e-6 and 6.67e-6; these are Bempp IterationCounter values and are not independently normalised.
- Maximum relative complex-field difference across total pressure and individual face contributions: approximately 0.001623 (0.1623%). Maximum absolute difference: approximately 0.03414 Pa.
- Across 0–80°, total front-side pressure magnitude increased approximately 0.158–0.162%, with phase changes approximately −0.0063° to −0.0162°.
- Maximum mirrored antisymmetry residual decreased from approximately 2.14e-7 to 8.15e-8. Source-summation discrepancy was zero in both runs.

The sampled field is therefore weakly sensitive to this one mesh-resolution change under the stated conditions. This does not establish asymptotic convergence, discretisation-error bounds, absolute acoustic accuracy, finite-edge model validity or physical Alpha-15A behaviour. No numerical pass threshold has been adopted. The unequal fine-mesh diaphragm triangle counts are retained as a discretisation caveat; they should not be hidden by the small antisymmetry residual.


### OB-1 calibration observables and proposed observation domain

The first pressure-field run exposed an important distinction for subsequent geometry comparisons. For the current reflection-symmetric finite plate, prescribed translating piston and mirrored free-field observation points, front/rear pressure is expected to be antisymmetric. The front/rear ratio is therefore an integrity diagnostic, not a useful discriminator for in-plane baffle changes that preserve this symmetry. The primary geometry discriminator is the absolute complex front-side pressure over a declared frequency/observation domain. The antisymmetry residual remains a separate integrity monitor.

The analytical reasoning and working QoI roles are recorded in [OB-1 calibration observables](ob-1-calibration-observables.md). The existing 200 Hz runner has been inspected: it samples 1 m from the diaphragm centre at 0°, 20°, 40°, 60° and 80° in the x-z plane, with rear points reflected through the 18 mm fixture's thickness mid-plane. It does not perform a frequency sweep or calculate a peak frequency. A proposed 50–500 Hz, logarithmic 1/12-octave observation grid is recorded separately in [OB-1 observation domain](ob-1-observation-domain.md); it remains a proposal pending execution.

A characteristic scale such as c/(2D) is not treated as a guaranteed pressure maximum. The derived on-axis f_peak readout is conditional on a resolved, interior and numerically reproducible local maximum being present. The candidate 10% baffle-height perturbation and the frequency-domain implementation are tracked in [issue #29](https://github.com/incus-skills/open-baffle-lab/issues/29). No geometry, solver, mesh, acceptance threshold or construction decision is made by these documents.
