# OB-1 finite open-baffle geometry and normal audit

## Purpose and boundary

This is the first executable geometry stage of OB-1. It creates a finite,
rectangular baffle with a conformal circular diaphragm surrogate, exports a
Gmsh MSH 2.2 mesh, and audits the orientation of the two diaphragm faces.

It does **not** run BEM and does not claim acoustic dipole validation. The
purpose is to establish that geometry, physical surface groups and the global
motion convention are represented as intended before interpreting a field
solution.

## Reference projection

Defaults reproduce the published reference dimensions:

- baffle: 508 × 965.2 mm (20 × 38 in);
- diaphragm centre: (254, 254) mm in the baffle plane;
- equivalent piston area: 856 cm²;
- equivalent piston diameter: approximately 330 mm.

The dimensions and position are a reproducible reference projection, not an
adopted construction design. The circular piston is area-equivalent only; it
does not claim to reproduce the actual cone profile. The 385 mm frame outside
diameter and 352 mm cut-out are not used as radiating dimensions.

A 40 mm baffle thickness is supplied only as a temporary geometry/API fixture
so that the finite perimeter exists in the mesh. It is not a material,
construction or acoustic optimisation decision. The value is exposed as a
command-line parameter.

## Geometry and physical groups

The baffle and diaphragm are constructed as adjacent OCC volumes and
fragmented into a conformal assembly. The shared cylindrical diaphragm/baffle
interface is internal and excluded from the exterior boundary. The diaphragm
therefore contributes two exposed planar faces, not a separate exposed rim.
There is no invented annular air gap.

| Physical group | ID | Boundary |
|---|---:|---|
| diaphragm_front | 1 | Front circular piston face |
| diaphragm_rear | 2 | Rear circular piston face |
| baffle_front | 4 | Front annular baffle face |
| baffle_rear | 5 | Rear annular baffle face |
| baffle_perimeter | 6 | Finite outer baffle edges |

The complete exterior boundary is present in the imported mesh. The
diaphragm front and rear groups are the intended prescribed-velocity source
groups for a later BEM run. The stationary baffle remains in the boundary mesh but is not assigned
non-zero source velocity by this geometry audit.

## Normal and source-direction audit

The coordinate convention is x = width, y = height, z = baffle normal, with
the front face at +z. The diaphragm is assumed to translate rigidly in the
global +z direction.

For each triangle, the runner calculates its oriented unit normal from the
exported mesh connectivity and evaluates

    projection = global_motion_direction · triangle_unit_normal

For the planar diaphragm faces, the expected projection is positive on the
front and negative on the rear. The runner fails if the actual triangle
orientations do not satisfy those expectations. This is the geometric
counterpart of ElectroacouPy's direction correction, which projects the
supplied global direction onto each triangle normal.

The intended later BEM input is two physical source groups, both supplied
with the same global +z direction and the same complex global velocity. The
normal projection should then give opposite signs on the front and rear.
This is not equivalent to supplying the same positive normal velocity to
both faces.

The present script verifies mesh orientation and projection signs only. It
does not instantiate the BEM class, execute the correction code, solve the
boundary integral equation, or prove that the resulting far field is
dipolar. Those remain subsequent gates.

## Run

Inside the project acoustic image:

    python validation/open-baffle-geometry/run.py \
      --output-dir artifacts/open-baffle-geometry

Optional geometry fixture parameters:

    --width 0.508
    --height 0.9652
    --thickness 0.04
    --driver-x 0.254
    --driver-y 0.254
    --sd 0.0856
    --mesh-size 0.05

All lengths are metres and Sd is square metres.

## Outputs

- ob-1-reference-geometry.msh — complete exterior boundary, MSH 2.2 ASCII.
- results.json — parameter provenance, physical-group counts, normal
  projections, software versions and limitations.

The mesh and result JSON are workflow artifacts, not committed simulation
outputs. The source runner and README are the reconstructive inputs.

## Next question

After the geometry and normal audit passes, inspect the exact pinned
ElectroacouPy implementation used by the container and run a deliberately
small BEM case. Verify how its selected source groups interact with the full
boundary mesh, then inspect complex pressure at front, rear and lateral field
points. Only after that should the mesh be refined and polar response
interpreted.

No Alpha-15A electromechanical model, room/floor, slot loading, crossover or
other drivers are included here.
