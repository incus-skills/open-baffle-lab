# OB-1 two-sided pressure-field symmetry diagnostic

## Question

When the idealised flush piston is prescribed to translate in one global direction, does the pinned ElectroAcouPy exterior BEM path produce a finite complex pressure field whose front/rear relationship is consistent with the reflection symmetry of the geometry and source?

This is the first actual OB-1 pressure solve. It is deliberately one-frequency and uses the existing area-equivalent piston/finite-plate fixture. It does not attempt to predict the Alpha-15A response or establish a full dipole polar.

## Run

Run after the geometry and BEM import stages, inside the repository's pinned acoustic image:

```bash
python validation/open-baffle-pressure-field/run.py \
  --mesh artifacts/open-baffle-geometry/ob-1-reference-fixture.msh \
  --geometry-audit artifacts/open-baffle-geometry/normal-audit.json \
  --output-dir artifacts/open-baffle-pressure-field
```

Defaults are 200 Hz, 1 m/s prescribed global +Z diaphragm velocity, 1 m observation radius and GMRES tolerance (10^{-5}). The plate thickness and diaphragm centre are read from the geometry audit rather than duplicated as hidden constants.

## Source convention

The same global +Z velocity vector is applied to the front and rear diaphragm source groups. Their imported normals project as +1 and −1 respectively. ElectroAcouPy applies a leading minus sign when constructing its internal Bempp velocity GridFunction, giving internal coefficients −1 on the front and +1 on the rear. The preceding pulsating-sphere calibration used the same wrapper sign convention for a positive outward radial velocity and matched its analytical complex pressure to the reported refinement accuracy.

The pressure solve retains the contribution from each radiating face as well as their sum. It checks that the reported total equals the sum of the individual source contributions.

## Reflection-symmetry diagnostic

The finite plate is symmetric about its thickness mid-plane. The two diaphragm faces are prescribed as one translating piston, so the source configuration is invariant under reflection in the plate plane apart from the sign of the normal component. In a symmetric free field, the total pressure should therefore be antisymmetric for mirrored observation points:

`p(x,y,z_{mid}+d) = -p(x,y,z_{mid}-d)`.

The runner samples five directions in the x-z plane (0°, 20°, 40°, 60° and 80° from +Z), at a common radius of 1 m. It records complex pressure on both sides, the separate face contributions, magnitude ratio, phase residual from 180° and a normalised antisymmetry residual.

The residual is reported as an observation, not judged against a preselected threshold. Mesh correspondence, finite discretisation, solver behaviour and the actual complex field must be inspected before deciding what level of mismatch is meaningful. This is not an analytic pressure reference for a finite rectangular baffle.

## Boundary

- One frequency only; no frequency sweep.
- One mesh only; no mesh or solver-tolerance convergence claim.
- Idealised area-equivalent flush piston; no cone, surround, rim, clearance or leakage.
- Rigid finite rectangular baffle; no floor, room, slot or cavity.
- Prescribed velocity; no driver electromechanics, amplifier or crossover.
- Five angular samples are not a converged polar response.

A successful execution establishes that this specific pressure solve completed and returned finite complex samples with internally consistent source summation. It does not by itself validate the acoustic model or design.

## First hosted result

The first hosted run completed successfully in [workflow run #24](https://github.com/incus-skills/open-baffle-lab/actions/runs/46815474418). The BEM solve took approximately 100 seconds after the geometry and source-space gates. It used the pinned `electroacPy==2025.7.1` / `bempp-cl==0.4.2` environment, the 4,368-triangle MSH 2.2 fixture, 200 Hz, 1 m/s global +Z velocity and GMRES tolerance `1e-5`.

The total pressure exactly equalled the sum of the two individual face contributions in the retained output (maximum reported relative summation error 0). Across the five mirrored pairs, the maximum normalised antisymmetry residual was approximately 2.14e-7. The front/rear magnitude ratio ranged from 0.99999985 to 1.00000001, and the largest phase residual from 180 degrees was approximately 8.9e-6 degrees.

The measured complex pressure magnitudes at the front-side observation points were approximately 21.286, 19.965, 16.200, 10.518 and 3.641 Pa at 0°, 20°, 40°, 60° and 80° respectively. These are outputs of this one model execution, not validated response targets or a converged polar.

The small symmetry residual is strong evidence that the tested mesh/source sign mapping and solver path preserve the expected reflection antisymmetry for this idealised fixture. It is not evidence of absolute acoustic accuracy: no analytical finite-baffle reference, mesh refinement, solver-tolerance study or physical measurement was performed. No numerical acceptance threshold has been adopted.


## GMRES convergence and tolerance sensitivity

The first hosted pressure-field run recorded finite complex pressure but did not retain the GMRES `info` return value: ElectroAcouPy's wrapper discards it internally. Therefore the requested tolerance in that run is not, by itself, evidence that both source solves converged.

The follow-on runner temporarily wraps the installed module's GMRES reference so it can retain, for each of the two source solves, the returned `info`, iteration count and final Bempp callback residual. It restores the original function immediately after `study.solve()`. The run requires `info == 0` for both sources and writes the diagnostics into `pressure-field-results.json`.

CI repeats the same mesh, geometry, frequency, velocity, medium and observation points at a tighter requested tolerance of `1e-6`, compared with the baseline `1e-5`. `compare_tolerances.py` checks those controlled conditions and both GMRES convergence statuses, then reports the maximum absolute and relative complex-field differences, source-contribution differences and changes in antisymmetry diagnostics. It does not impose a numerical field-difference threshold.

This is solver-tolerance sensitivity on one mesh, not mesh convergence or absolute acoustic validation. The final callback residual is reported as supplied by Bempp's iteration counter; it is not independently normalised by this runner.


## First GMRES sensitivity result

The first hosted tolerance comparison passed in [workflow run #33](https://github.com/incus-skills/open-baffle-lab/actions/runs/46816600967).

Both diaphragm source solves reported `info == 0` at both requested tolerances:

| Requested tolerance | Front source | Rear source |
|---|---:|---:|
| `1e-5` | 23 iterations; callback residual 7.60e-6 | 23 iterations; callback residual 7.65e-6 |
| `1e-6` | 28 iterations; callback residual 9.44e-7 | 28 iterations; callback residual 9.46e-7 |

The callback residuals are the values emitted by Bempp's iteration counter and are not independently normalised by this runner.

Tightening the requested tolerance from `1e-5` to `1e-6` changed the sampled complex field by at most approximately 3.12e-5 relative (0.00312%) and 6.27e-4 Pa absolute across total and individual face contributions. The maximum antisymmetry residual changed from approximately 2.14e-7 to 1.49e-7. Both runs reported zero source-summation discrepancy.

This indicates low sensitivity of the sampled complex field to this tolerance change on the current mesh and case. It is not mesh convergence, absolute acoustic validation or evidence that the discretisation error is similarly small.


## OB-1 mesh-resolution sensitivity

The follow-on mesh comparison keeps the baseline case at a 25 mm target size and generates a second fixture at a 20 mm target size. The finer target is an investigative resolution, not a construction, design or convergence selection.

The workflow independently audits the finer mesh for closed two-manifold topology and consistent orientation, imports it through the pinned ElectroAcouPy/Bempp source-space path, and runs the same 200 Hz prescribed-velocity pressure case at the baseline GMRES tolerance (`1e-5`). Geometry, plate thickness, piston area/centre, source convention, medium, frequency, solver method/tolerance and mirrored observation points are held fixed. Only the mesh target/resolution changes.

`compare_meshes.py` checks the two geometry audits, physical groups, source-space convention, solver convergence status (`info == 0` for both source solves in each run), and equality of the controlled conditions. It reports absolute and relative complex-field differences for total pressure and each face contribution, along with changes in the antisymmetry residual. It does not impose a numerical difference threshold.

A two-resolution comparison is sensitivity evidence only. It does not establish an asymptotic convergence rate, bound discretisation error, validate the finite-baffle model against an analytical or measured reference, or establish absolute acoustic accuracy. A further mesh resolution and an appropriate reference would be needed for stronger claims.


### Observed two-resolution result — workflow #39

The hosted mesh-sensitivity run completed successfully in [workflow #39](https://github.com/incus-skills/open-baffle-lab/actions/runs/46829797546). Both meshes passed the closed two-manifold and consistent-orientation audits. Both imported through ElectroAcouPy 2025.7.1 / Bempp-cl 0.4.2 with the same five physical groups and front/rear source-normal convention. Both source solves at the requested GMRES tolerance of 1e-5 returned info == 0.

| Fixture target | Triangles | Unique edges | Open / non-manifold / inconsistently oriented edges |
|---|---:|---:|---:|
| 25 mm baseline | 4,368 | 6,552 | 0 / 0 / 0 |
| 20 mm comparison | 6,586 | 9,879 | 0 / 0 / 0 |

The finer mesh increased the triangle count by approximately 50.8%. Its imported physical-group counts were 2,472 front-baffle, 2,472 rear-baffle, 520 front-diaphragm, 522 rear-diaphragm and 600 perimeter triangles. The baseline counts were 1,596, 1,596, 348, 348 and 480 respectively. The two finer diaphragm faces therefore have slightly different triangulation counts (520 versus 522), although their computed mesh areas agree to the reported precision and the normal audit retains exact opposite global-Z orientation. This is retained as a discretisation detail, not silently treated as a perfectly paired face mesh.

Both meshes required 23 GMRES iterations for each source solve. The baseline final callback residuals were approximately 7.60e-6 and 7.65e-6; the finer-mesh values were approximately 6.62e-6 and 6.67e-6. These are Bempp IterationCounter callback values, not independently normalised residuals. All four solves reported info == 0.

Across the five mirrored observation pairs, the maximum relative complex-field difference across total pressure and individual face contributions was approximately 1.623e-3 (0.1623%), and the maximum absolute complex-field difference was approximately 0.03414 Pa. For total front-side pressure, the finer mesh produced magnitude increases of approximately 0.158–0.162% and phase changes of approximately −0.0063° to −0.0162° across 0–80°. The maximum reflection-antisymmetry residual decreased from approximately 2.14e-7 to 8.15e-8; source-summation discrepancy was zero in both runs.

This is a small observed change for this specific two-resolution, one-frequency, prescribed-velocity case. It is not a pass against a numerical threshold, proof of convergence, an error bound or absolute acoustic validation. The finer mesh's front/rear diaphragm triangle-count mismatch also means the two source surfaces are not identically triangulated. A third resolution and/or a deliberately paired front/rear surface mesh would provide additional evidence, but neither is assumed to be required or sufficient in advance.


## OB-1 third mesh-resolution observation

A third fixture at a 16 mm target size is added as a further sensitivity observation after the 25 mm and 20 mm cases. The 16 mm value is a test resolution only. Geometry, prescribed velocity, medium, frequency, solver method/tolerance and observation coordinates remain unchanged.

The workflow audits and imports the third mesh, executes the same pressure solve, and compares it independently with both the 25 mm baseline and the adjacent 20 mm mesh. The adjacent comparison makes the change over the 25-to-20 mm interval distinguishable from the 20-to-16 mm interval; the baseline comparison retains a common reference across the sequence.

The purpose is to observe whether the sampled complex-field changes reduce, remain similar or increase over a third discretisation. No expected convergence rate or pass threshold is prescribed. Three meshes may support a more informative empirical trend, but do not by themselves prove an asymptotic regime, bound discretisation error, validate the finite-edge formulation or establish absolute acoustic accuracy. Preserve the front/rear diaphragm triangulation-count differences as a discretisation caveat.


## Three-resolution mesh-sensitivity result — workflow #43

The third-resolution run completed in [workflow #43](https://github.com/incus-skills/open-baffle-lab/actions/runs/46848945622), with all geometry, import, pressure, GMRES and comparison stages successful. The archived comparison utility was independently rerun against the retained artifacts and reproduced all three comparison summaries exactly.

| Fixture target | Triangles | Diaphragm front / rear triangles | Maximum relative complex-field difference to adjacent coarser mesh |
|---|---:|---:|---:|
| 25 mm | 4,368 | 348 / 348 | — |
| 20 mm | 6,586 | 520 / 522 | 0.162278% |
| 16 mm | 9,972 | 801 / 801 | 0.139239% |

The 25→16 mm baseline comparison gives a maximum relative complex-field difference of 0.299438% and maximum absolute difference of 0.063862 Pa. The adjacent 20→16 mm comparison gives 0.139239% and 0.029726 Pa. The adjacent relative difference is approximately 14.2% lower than the 25→20 mm interval. All six source solves across the three mesh runs reported GMRES `info == 0`; the 16 mm run required 22 iterations per source, with Bempp callback residuals approximately 9.668e-6 and 9.667e-6. The callback residuals are not independently normalised. Source-summation discrepancy was zero in all runs.

All three exported meshes were closed two-manifolds with consistent shared-edge orientation. Their diaphragm normals retained the expected +1 / −1 global-motion projections. The 16 mm face groups have equal triangle counts, but an independent coordinate-based correspondence audit found that only 1 of 801 front triangles matches a rear triangle under the reflected planar-coordinate comparison. Its front/rear vertex sets also differ substantially. The 25 mm faces likewise have 348 triangles each but only 1 matching triangle; the 20 mm faces have 520 / 522 triangles and no matching triangles. Equal counts are therefore not evidence of paired triangulation.

These observations support a modest reduction in the sampled complex-field change across the adjacent refinement intervals. They do not establish an asymptotic convergence rate, discretisation-error bound, absolute acoustic accuracy or finite-edge model validity. The three meshes use independently generated, non-corresponding front/rear triangulations; that is a remaining discretisation variable rather than a controlled paired-mesh comparison. No numerical acceptance threshold is adopted.


## Paired front/rear diaphragm triangulation observation

PR #24's copied-surface fixture passed the strict coordinate correspondence
audit at the 25 mm target size. Front and rear each contain 348 triangles,
196 unique vertices and 543 unique edges; all three coordinate sets match
exactly under the 1e-9 m XY-coordinate quantisation audit. The paired
exterior mesh has 4,368 triangles and 6,552 unique edges, with zero open,
non-manifold or inconsistently oriented shared edges. BEM import retained the
five physical groups, 348-element source spaces on each diaphragm face and
the expected +1 / -1 normal projections.

The paired and independent-face fixtures were compared at the same nominal
geometry, 25 mm target size, 200 Hz, 1 m observation radius, prescribed global
+Z velocity of 1 m/s, medium, solver method/tolerance and observation points.
Both meshes contain 4,368 triangles and have the same reported group counts.
Both source solves in each run returned GMRES `info == 0` in 23 iterations.
Bempp callback residuals were approximately 7.60e-6 / 7.65e-6 for the
independent-face fixture and 7.6113e-6 / 7.6112e-6 for the paired fixture;
these are IterationCounter values, not independently normalised residuals.

The maximum sampled complex-field difference was 0.005621 Pa and the maximum
relative complex-field difference was 0.00028464 (about 0.0285%). Source
summation discrepancy was zero in both runs. The maximum mirrored
front/rear antisymmetry residual was 2.14e-7 for the independent-face mesh and
1.56e-8 for the paired mesh.

This is a controlled comparison of the sampled field for one 200 Hz,
prescribed-velocity fixture. The observed difference is small in this sample,
but no numerical threshold was defined and neither mesh is an absolute
reference. The comparison does not establish which triangulation is more
accurate, an error bound, asymptotic convergence, or a general benefit from
pairing. The result establishes that the copied-surface construction is
feasible and that this sampled field is weakly sensitive to this particular
triangulation change under the stated conditions. The 18 mm plate thickness
and 25 mm target size remain fixture parameters, not design choices.


## Frequency-resolved pressure output

The existing single-frequency invocation remains available through `--frequency` (default 200 Hz). The runner also accepts an explicit, comma-separated, strictly increasing list using `--frequencies`, for example:

```bash
python validation/open-baffle-pressure-field/run.py \
  --mesh artifacts/open-baffle-geometry/ob-1-reference-fixture.msh \
  --geometry-audit artifacts/open-baffle-geometry/normal-audit.json \
  --frequencies 200,250,315,400 \
  --output-dir artifacts/open-baffle-pressure-field-sweep
```

The pinned BEM interface receives the frequency array and returns complex pressure for each frequency and observation point. The CSV and JSON retain one row/record per frequency and angle; GMRES diagnostics are retained for each source solve and all solves must report `info == 0`. A single-frequency run retains the existing `frequency_hz` metadata for compatibility and additionally records `frequencies_hz`.

The original local-normalised antisymmetry residual is retained for continuity. A second residual uses the maximum front-side pressure across the complete run as its global scale, avoiding local division by pressure near a null. Neither residual is a geometry-discrimination quantity.

`compare_geometries.py` compares two runs with matched frequency and observation grids, source, medium, mesh target size and solver method. It reports the complex front-side pressure difference using the global maximum reference front pressure as its normaliser, plus per-frequency and per-angle summaries. It does not estimate numerical uncertainty or apply the proposed 3:1 criterion.

The multi-frequency and geometry-comparison path is first smoke-tested at 200 and 250 Hz for the reference fixture and the candidate reduced-height fixture in [issue #29](https://github.com/incus-skills/open-baffle-lab/issues/29). This smoke test is not the proposed full 50–500 Hz calibration sweep.


## Frequency-domain solver-tolerance sensitivity

The earlier `compare_tolerances.py` is retained for the original one-frequency observation. For the multi-frequency case, `compare_frequency_tolerances.py` compares the complete complex field at each matched frequency and angle.

The hosted workflow `.github/workflows/ob1-frequency-domain-probe.yml` generates each geometry once, then runs the 41-frequency 50–500 Hz sweep at requested GMRES tolerances `1e-5` and `1e-6` against that exact same mesh. It repeats this independently for the reference-height and reduced-height fixtures. The mesh SHA-256, triangle count, physical groups, geometry, source, medium, frequency list and observation coordinates are checked before comparison. All source solves in both runs must report GMRES `info == 0`.

The primary tolerance-sensitivity quantity is the absolute complex difference in total front-side pressure, normalised by the baseline run's global maximum front pressure across all frequencies and angles. This matches the normalisation used by `compare_geometries.py`, so numerical variation and geometry variation can be compared on the same scale. Per-frequency and per-angle maxima are retained, as are every frequency/angle complex difference and supporting differences for rear pressure and the individual face contributions. The global maximum does not replace inspection of those structured fields.

This is requested-solver-tolerance sensitivity on each fixed mesh. It does not estimate mesh discretisation error, establish an error bound, validate absolute pressure accuracy or set an acceptance threshold. The same exercise must be interpreted separately for each geometry; it does not justify transferring one geometry's numerical variation envelope to the other.


The normalisation denominator is the global maximum front pressure of the reference-height geometry over the complete sampled frequency/angle domain. The reference-geometry tolerance comparison uses its own 1e-5 baseline for this denominator; the reduced-height tolerance comparison explicitly receives the same reference-height baseline sweep through `--normalization-reference-dir`. This keeps both numerical-variation comparisons on the same scale as the geometry comparison. The comparator verifies that this common reference has the same frequency grid, observation coordinates and angles, medium, source direction and velocity.



## Full-frequency mesh-resolution sensitivity

Issue [#34](https://github.com/incus-skills/open-baffle-lab/issues/34) tracks the frequency-dependent mesh-resolution study that follows the solver-tolerance comparison. The workflow `.github/workflows/ob1-frequency-mesh-resolution.yml` runs six independent sweeps: reference and reduced-height geometries, each at 25 mm, 20 mm and 16 mm target mesh sizes. The 25/20/16 mm values are numerical test resolutions, not design or convergence selections.

Each sweep independently generates and audits its geometry mesh, imports the five physical groups and diaphragm source spaces into the pinned BEM environment, and runs the same 41-frequency 50–500 Hz grid at five mirrored observation angles. It retains the mesh SHA-256, actual triangle and physical-group counts, geometry/topology and normal audits, full complex field and all GMRES source-solve diagnostics. All 82 source solves in each sweep must report `info == 0`.

The comparison utility `compare_frequency_mesh_resolutions.py` compares 25→20 mm, 20→16 mm and 25→16 mm within each geometry. All six comparisons use one common normalisation denominator: the global maximum front pressure from the reference-height 25 mm sweep. Every frequency/angle complex difference is retained with per-frequency and per-angle summaries. Geometry is held fixed within each resolution sequence; the reference and reduced-height sequences are not treated as one geometry.

This stage measures sensitivity to the three generated mesh resolutions. It does not by itself establish an asymptotic convergence regime, bound discretisation error, validate the finite-edge formulation or establish absolute acoustic accuracy. Actual mesh hashes, element counts and physical-group counts are reported; matching target sizes do not imply matching triangulations, and front/rear diaphragm pairing is not assumed. No numerical acceptance threshold or 3:1 decision is applied by the workflow.


### First full-frequency mesh-resolution observations

The six sweeps completed with all 492 GMRES source solves reporting `info == 0` (82 per mesh). Every mesh passed the closed two-manifold and consistent-orientation audits. All six BEM import audits retained physical groups 1–5 and the expected radiating groups 3/4, with velocity-space DOFs matching diaphragm triangle counts and internal source coefficients −1 (front) / +1 (rear). SHA-256 values in the pressure records were independently checked against the retained MSH files.

| Geometry | Target | Triangles | GMRES iterations | Maximum callback residual |
|---|---:|---:|---:|---:|
| Reference, 965.2 mm high | 25 mm | 4,368 | 21–33 | 9.9481e-6 |
| Reference, 965.2 mm high | 20 mm | 6,586 | 20–33 | 9.9036e-6 |
| Reference, 965.2 mm high | 16 mm | 9,972 | 20–32 | 9.9821e-6 |
| Reduced, 868.68 mm high | 25 mm | 3,980 | 20–31 | 9.9049e-6 |
| Reduced, 868.68 mm high | 20 mm | 5,944 | 20–30 | 9.8225e-6 |
| Reduced, 868.68 mm high | 16 mm | 9,064 | 19–29 | 9.9476e-6 |

The callback values are Bempp IterationCounter values, not independently normalised residuals. The reference 20 mm mesh has 520/522 diaphragm triangles on front/rear; equal target sizes do not imply paired triangulations.

All six comparisons use the common reference scale of 85.5416698 Pa (global maximum front pressure from the reference-height 25 mm sweep). The maximum absolute complex-field differences were:

| Geometry | Comparison | Maximum normalised difference | Maximum absolute difference | Location |
|---|---|---:|---:|---|
| Reference | 25→20 mm | 0.12069% | 0.10324 Pa | 475.683 Hz, 0° |
| Reference | 20→16 mm | 0.10099% | 0.08639 Pa | 475.683 Hz, 0° |
| Reference | 25→16 mm | 0.22004% | 0.18822 Pa | 475.683 Hz, 0° |
| Reduced | 25→20 mm | 0.11425% | 0.09773 Pa | 500 Hz, 0° |
| Reduced | 20→16 mm | 0.08865% | 0.07583 Pa | 500 Hz, 0° |
| Reduced | 25→16 mm | 0.20236% | 0.17310 Pa | 500 Hz, 0° |

The maximum mesh-resolution difference decreases from the 25→20 comparison to the 20→16 comparison in both geometries. This is a limited observation over these three generated meshes, not an asymptotic convergence demonstration, fitted convergence order or error bound. The complete complex difference at each of the 205 frequency/angle samples is retained in the comparison artifact, together with per-frequency and per-angle summaries.

### Preliminary comparison with the geometry perturbation

The earlier 25 mm geometry comparison reported a maximum complex front-pressure difference of 7.19478% on the same 85.5416698 Pa global reference scale, at 500 Hz on-axis. As a pointwise diagnostic, dividing that geometry-difference magnitude by the largest of the three observed resolution-pair differences at the corresponding sample gives:

- Reference geometry's own resolution variation: ratio range 3.372–40.383; median 6.937.
- Reduced-height geometry's own resolution variation: ratio range 3.361–47.484; median 6.884.
- All 205 frequency/angle samples in each comparison have a ratio above 3.

This is an observed margin relative to the *measured three-resolution spread*, not a declaration that the proposed 3:1 discrimination criterion has passed. The denominator is not a complete numerical-uncertainty estimate: same-target alternative triangulations have not been compared over the full band, and other modelling/discretisation effects remain outside this envelope. The 7.19478% geometry comparison also compares independently generated meshes with different element counts and triangulations (4,368 versus 3,980 triangles). The mesh-resolution study narrows the interpretation but does not remove that confound.

The solver-tolerance sensitivity observed earlier (0.0160750% reference; 0.0157561% reduced, on the same common scale) is substantially smaller than the mesh-resolution spread. This is evidence that solver tolerance is not the dominant one of these two measured numerical variations in this fixture. It does not make mesh-resolution spread a total uncertainty bound.

The first hosted comparator attempt was blocked by an undeclared NumPy dependency in its lightweight comparison job; all six solver sweeps themselves succeeded. The comparator was changed to use only the Python standard library and to validate the actual result/import-audit schema. The corrected hosted comparison passed in both [push run #47026707919](https://github.com/incus-skills/open-baffle-lab/actions/runs/47026707919) and [pull-request run #47026713128](https://github.com/incus-skills/open-baffle-lab/actions/runs/47026713128). The retained comparison artifact is 15684935280.



## Full-frequency mesh-construction sensitivity

Issue [#36](https://github.com/incus-skills/open-baffle-lab/issues/36) tracks a same-geometry mesh-construction comparison following the resolution study. The workflow `.github/workflows/ob1-frequency-mesh-construction.yml` generates four runs: independent and paired diaphragm triangulations for each of the reference and reduced-height fixtures. All use the same 25 mm target mesh size, trial thickness, source, medium, 41-frequency 50–500 Hz grid, five mirrored observation angles and requested GMRES tolerance 1e-5.

The paired construction copies the front diaphragm CAD surface to the rear plane and reverses rear triangle winding. Each mesh receives the geometry/topology and normal audit, BEM import/source-space audit and front/rear correspondence audit. Paired mode must have identical front/rear triangle, vertex and edge coordinate sets; the independent mesh is measured but is not required to be paired. All 82 source solves per run must report `info == 0`.

`compare_frequency_mesh_construction.py` compares independent versus paired construction within each fixed geometry. It checks the same physical geometry, source, medium, solver and observation coordinates, verifies distinct mesh hashes and the exact paired correspondence, and retains per-frequency/angle complex differences for total front/rear pressure and all four individual face contributions. All comparisons use the common 85.5416698 Pa scale from the reference-height independent 25 mm sweep. It does not apply a numerical threshold or determine which construction is more accurate.

This comparison measures sensitivity to the tested construction choice. It is not an absolute reference, error bound or complete numerical-uncertainty estimate. A paired mesh is an experimental alternative, not a preferred or mandatory construction. The height perturbation remains an investigative probe, and neither geometry nor mesh construction is selected by this test.


### Full-frequency mesh-construction observations

The four-sweep construction comparison completed successfully in both the [push workflow #47027238800](https://github.com/incus-skills/open-baffle-lab/actions/runs/47027238800) and [pull-request workflow #47027262341](https://github.com/incus-skills/open-baffle-lab/actions/runs/47027262341). Each workflow ran independent and paired diaphragm meshes for both geometry fixtures, followed by the comparison job. The retained comparison artifact is 15682807445.

All four meshes passed the closed two-manifold and consistent-orientation audits. All four BEM imports retained the expected physical groups and source-space convention. Every one of the 328 source solves returned GMRES info == 0 (82 per run). The iteration ranges were 21–33 for the two reference-height runs and 20–31 for the two reduced-height runs.

| Geometry | Construction | Total triangles | Front/rear diaphragm correspondence |
|---|---|---:|---|
| Reference, 965.2 mm | Independent | 4,368 | Measured; not paired |
| Reference, 965.2 mm | Paired | 4,368 | Exact: 348 triangles, 196 vertices, 543 edges per face |
| Reduced, 868.68 mm | Independent | 3,980 | Measured; not paired |
| Reduced, 868.68 mm | Paired | 3,980 | Exact: 348 triangles, 196 vertices, 543 edges per face |

The maximum independent-versus-paired complex front-pressure difference was 0.023871% (0.020419 Pa) for the reference fixture at 500 Hz on-axis, and 0.022879% (0.019571 Pa) for the reduced-height fixture at 448.985 Hz on-axis. The comparison retains all 205 frequency/angle samples and the total front/rear fields plus all four individual face contributions. This is sensitivity to one tested construction alternative at 25 mm; it does not identify either construction as more accurate or generally preferable.

### Geometry-difference pattern across construction modes

The geometry difference was also recomputed using paired meshes for both geometries, rather than only the independent/independent pair. The maximum independent/independent geometry difference is 7.19478% (6.154537 Pa); the paired/paired result is 7.19474% (6.154502 Pa), both at 500 Hz on-axis. Across all 205 samples, the relative complex discrepancy between the two geometry-difference fields ranges from 0.0053% to 0.0820% (median 0.0333%). The direction of the magnitude change agrees at every sample.

This supports stability of the sampled geometry-difference pattern across the two tested mesh-construction modes. It does not establish invariance across other meshing strategies or resolutions.

### Combined observed numerical-variation comparison

At each of the 205 samples, the geometry-associated complex-pressure difference was compared with the largest corresponding observed difference among the three mesh-resolution pairings, the independent/paired construction comparison at 25 mm, and the solver-tolerance comparison. Each geometry's own resolution, construction and tolerance variations were retained; all values use the common 85.5416698 Pa reference scale.

| Geometry comparison | Minimum ratio | Median | Maximum | Samples below 3 |
|---|---:|---:|---:|---:|
| Independent / independent | 3.361 | 6.884 | 40.383 | 0 / 205 |
| Paired / paired | 3.363 | 6.886 | 40.397 | 0 / 205 |

The minimum ratio occurs at 50 Hz and 80°, where the geometry-associated difference is smallest relative to the observed resolution spread. All 205 ratios exceed 3 for both construction modes. This remains a descriptive margin against a finite set of observed comparisons, not a formal pass of the proposed 3:1 criterion, an error bound or a total numerical-uncertainty estimate. The tested construction-by-resolution interaction at 20 and 16 mm remains unmeasured.

For this idealised finite-plate / area-equivalent flush-piston model, the height perturbation's sampled complex-field difference is larger than the observed solver-tolerance, three-resolution and 25 mm construction variations throughout the declared sample domain, and its spatial pattern is stable across the two tested construction modes. This does not establish absolute acoustic accuracy, asymptotic convergence or physical-baffle behaviour. No geometry, mesh-size, construction choice or acceptance threshold is adopted.
