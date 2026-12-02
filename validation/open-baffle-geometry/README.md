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
