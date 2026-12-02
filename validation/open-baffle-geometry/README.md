# OB-1 geometry and normal audit

This is the first executable geometry fixture for the finite rectangular
open-baffle case described in
[`docs/design/solver-validation-case.md`](../../docs/design/solver-validation-case.md).

## Scope

The script generates a Gmsh MSH 2.2 surface mesh and checks that the front and
rear area-equivalent diaphragm faces have opposite oriented normals for one
global +Z diaphragm-motion vector. It preserves separate physical groups for:

| Physical group | ID | Meaning in this fixture |
|---|---:|---|
| `front_baffle` | 1 | Stationary front baffle face |
| `rear_baffle` | 2 | Stationary rear baffle face |
| `diaphragm_front` | 3 | Front area-equivalent piston face |
| `diaphragm_rear` | 4 | Rear area-equivalent piston face |
| `perimeter` | 5 | Finite outer baffle perimeter |

The reference projection is 20 × 38 in (508 × 965.2 mm), with the source centre
254 mm from the bottom and on the horizontal centreline. The piston radius is
derived from (S_d=856\,\mathrm{cm}^2):
(r=\sqrt{S_d/\pi}\), approximately 165 mm. This is an area-equivalent flat
piston surrogate, not the actual cone contour or frame opening.

## Deliberate limitations

- The default 18 mm plate thickness is a trial geometry/API parameter only. It
  is not a construction recommendation or a selected design dimension.
- The cylindrical wall created by the CAD cut is an internal interface in
  this idealised flush-piston projection, not an exposed surface of the
  acoustic domain. It is deliberately omitted from the exported physical
  surface groups; no surround, cone rim, clearance gap or leakage path is
  represented.
- The front and rear diaphragm faces remain distinct source groups, but their
  circular boundaries are welded to the adjacent stationary baffle faces.
  The exported surface mesh is checked for closed two-manifold edge incidence
  and consistent triangle orientation before the normal-sign audit.
- No BEM solve is run. There are no pressure, polar, edge-diffraction or
  convergence results in this stage.

These limitations are intentional: first expose and audit the geometry groups
and source-sign convention before interpreting a computed field.

## Run

Inside the repository acoustic container:

```sh
python validation/open-baffle-geometry/run.py \
  --output-dir artifacts/open-baffle-geometry
```

Optional fixture parameters:

- `--thickness`: plate thickness in metres (default 0.018).
- `--mesh-size`: target surface mesh size in metres (default 0.025).

The run writes:

- `ob-1-reference-fixture.msh`: Gmsh MSH 2.2 ASCII mesh.
- `normal-audit.json`: geometry inputs, physical-group counts, closed-surface
  topology audit, aggregate normals where a directional average is meaningful,
  per-triangle projection bounds, and the audit outcome. A group-level mean
  normal is `null` when differently oriented faces cancel in the vector
  average; the per-triangle projections remain available.

For a global motion vector (\mathbf{v}=(0,0,1)), the expected normal
projections are positive on the front diaphragm and negative on the rear
diaphragm. The script checks these signs from the generated triangle winding;
it does not infer them from the intended CAD orientation.

A passing result establishes a closed, consistently oriented exported surface
mesh, physical-group preservation and the front/rear normal-sign convention
for this idealised fixture. It does not establish BEM boundary-condition
correctness, physical fidelity of the piston/baffle junction, or open-baffle
acoustic validity.

## Next validation stage

After the geometry and normal audit, the repository workflow imports this mesh into the pinned ElectroAcouPy/Bempp environment and checks physical-group preservation and the two diaphragm source spaces. See [the OB-1 BEM import audit](../open-baffle-bem-import/README.md). That stage inspects source-space construction only; it does not run an acoustic solve.


## Front/rear diaphragm mesh correspondence

The normal and topology audits do not establish that the front and rear diaphragm faces use corresponding triangles. The separate `audit_front_rear_correspondence.py` utility compares the two physical groups by canonical XY coordinates, ignoring node IDs, face separation in Z and triangle winding. It reports matched and unmatched vertices, edges and triangles. The default coordinate quantisation tolerance is 1e-9 m.

Run it against a generated fixture:

```sh
python validation/open-baffle-geometry/audit_front_rear_correspondence.py \
  --mesh artifacts/open-baffle-geometry/ob-1-reference-fixture.msh \
  --output artifacts/open-baffle-geometry/front-rear-correspondence.json
```

This is a diagnostic, not a requirement that the two faces be paired. Equal front/rear triangle counts do not imply equal vertex sets or triangle connectivity. The output deliberately reports correspondence without failing when the meshes differ; whether paired triangulation is useful or necessary remains an open modelling question.


## Paired front/rear diaphragm mesh fixture

The geometry generator also exposes an experimental `--paired-diaphragm-mesh`
mode. Instead of creating a second disk independently, it copies the front
diaphragm CAD surface and translates that copy to the rear plane, retaining the
same in-plane parameterisation. After Gmsh generates the surface mesh, the
rear diaphragm triangle winding is reversed so its exported normals point into
the rear half-space. The stationary baffle and outer perimeter are still
generated from the same plate geometry and remain part of the exported
boundary.

This is an attempt to isolate whether matching source-face triangulations can
be obtained without changing the idealised flush-piston boundary geometry. It
is not assumed that copied CAD surfaces necessarily produce identical meshes:
the correspondence audit remains the check. The CI experiment uses
`audit_front_rear_correspondence.py --require-paired`, which requires identical
coordinate sets for diaphragm vertices, edges and triangles, in addition to
the existing closed-surface, orientation, BEM-import and pressure checks.

The paired fixture is compared with the independent-face 25 mm fixture at the
same target mesh size using:

```sh
python validation/open-baffle-pressure-field/compare_meshes.py \
  --baseline-dir artifacts/open-baffle-pressure-field \
  --comparison-dir artifacts/open-baffle-pressure-field-paired \
  --baseline-geometry-audit artifacts/open-baffle-geometry/normal-audit.json \
  --comparison-geometry-audit artifacts/open-baffle-geometry-paired/normal-audit.json \
  --comparison-kind triangulation \
  --output artifacts/open-baffle-pressure-field-paired/triangulation-comparison.json
```

The comparison reports actual element counts and sampled complex-field
differences without a numerical threshold. A passing paired correspondence
audit would establish geometric matching of the two diaphragm triangulations
for this fixture, not that pairing is required or more accurate. If the
copied-surface construction fails correspondence, conformity, topology,
normal or BEM-import checks, no pressure comparison should be interpreted.


### Observed paired-fixture result (workflow #48)

The copied-surface construction produced exact front/rear coordinate
correspondence at the 25 mm target size:

| Measure | Front | Rear | Correspondence |
|---|---:|---:|---:|
| Triangles | 348 | 348 | 348 / 348 |
| Unique vertices | 196 | 196 | 196 / 196 |
| Unique edges | 543 | 543 | 543 / 543 |

The paired fixture contains 4,368 triangles and 6,552 unique edges. Its
exterior surface is a closed two-manifold, with no open, non-manifold or
inconsistently oriented shared edges. Front and rear diaphragm normal
projections are +1 and -1 for the global +Z motion vector. The BEM import
retained all five physical groups and the expected source-space direction
corrections.

This establishes feasibility for this fixture and pinned Gmsh/ElectroAcouPy
path. It does not establish that pairing is generally required.


## Second paired-resolution comparison

Issue [#26](https://github.com/incus-skills/open-baffle-lab/issues/26) tracks a second paired fixture at a 20 mm target mesh size. It is compared with the existing independent-face 20 mm fixture, not with the 25 mm paired fixture. The comparison holds the nominal geometry, prescribed source, medium, 200 Hz frequency, solver settings and observation points fixed. Exact correspondence, closed topology, orientation, BEM source-space import and both GMRES convergence statuses remain prerequisites. Actual element counts are recorded rather than assumed equal. This is a second-resolution sensitivity observation only; neither mesh is an accuracy reference and no numerical threshold or general preference for paired triangulation is implied.


### Observed paired-fixture result at 20 mm (workflow #55)

The second same-target-size comparison completed in [workflow #55](https://github.com/incus-skills/open-baffle-lab/actions/runs/46899882462), with the paired fixture compared against the independent-face 20 mm pressure result.

The paired diaphragm correspondence audit found exact front/rear coordinate correspondence:

| Measure | Front | Rear | Correspondence |
|---|---:|---:|---:|
| Triangles | 520 | 520 | 520 / 520 |
| Unique vertices | 287 | 287 | 287 / 287 |
| Unique edges | 806 | 806 | 806 / 806 |

The paired exterior mesh contains 6,584 triangles and 9,876 unique edges. It has no open, non-manifold or inconsistently oriented shared edges. The independent-face baseline contains 6,586 triangles and 9,879 unique edges; it also passes the topology audit. Its diaphragm groups contain 520 front and 522 rear triangles, whereas the paired fixture contains 520 on each face. Both meshes preserve the five physical groups. BEM import produced 520 source-space elements per paired diaphragm face, with the expected +1/-1 normal projections for global +Z motion.

Both source solves for both meshes returned GMRES info=0 in 23 iterations at tolerance 1e-5. The callback residuals were approximately 6.60e-6 to 6.67e-6; these are Bempp IterationCounter values and are not independently normalised. Source-summation discrepancy was zero. Maximum mirrored antisymmetry residual was 8.15e-8 for the independent mesh and 2.10e-8 for the paired mesh.

The maximum sampled complex-field difference was 0.000744 Pa absolute and 3.7643e-5 relative (approximately 0.003764%). This is smaller than the 25 mm comparison's approximately 0.0285% relative difference. The two observations do not establish a resolution trend: the meshes differ in actual element counts and triangulations, and the finite set of samples is not an accuracy reference. They do not show that paired triangulation is more accurate, necessary or generally preferable. No numerical threshold or design choice is adopted.


## Controlled baffle-height input

The geometry runner accepts `--height` in metres. The default remains the 965.2 mm reference height. The diaphragm centre remains fixed at (254, 254) mm when height changes; the selected height is written to `normal-audit.json`. This parameter supports controlled geometry probes and does not select a construction dimension. The candidate 868.68 mm height is tracked in [issue #29](https://github.com/incus-skills/open-baffle-lab/issues/29).
