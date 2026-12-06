# Parameterised baffle geometry model

## Purpose and boundary

This is an independent, dependency-free description of baffle design intent
and reference relationships. It does not replace or modify the OB-1
single-piston fixture in `validation/open-baffle-geometry/`. It does not
generate CAD, meshes, acoustic source surfaces, or BEM results.

The model keeps five concerns distinct:

1. **Target surface** — intended mounting surface in baffle-local space.
2. **Physical realisation** — continuous or faceted construction.
3. **Driver mounting** — mounting position and mounting axis.
4. **Source reference** — separate provenance-bearing pointer to an acoustic
   source representation.
5. **World placement** — rigid transform from baffle-local to world space.

The acoustic axis is independent of the target-surface normal and mounting
axis. These are separate relationships, not aliases for one another.

## Initial target-surface profile

The first evaluable profile is a quadratic height field:

`z = c00 + c10*x + c01*y + c20*x² + c11*x*y + c02*y²`

Coordinates and coefficients are in SI units. The flat reference is the
zero-coefficient case. This profile is an initial implementation convenience,
not a commitment to quadratic surfaces as the only possible representation.
Spline, sampled, and general parametric surfaces remain possible extensions.

## Physical realisation

A continuous realisation is represented without panel decomposition. A
faceted realisation carries planar panel transforms and optional half-extents.
Panel records are descriptive only: intersection, seam, gap, watertightness,
and approximation-error analysis are not implemented yet.

Thickness is optional. No material, structural behaviour, or construction
recommendation is implied. The target surface is not altered when the
realisation changes.

## Driver mounting and source

Mounting positions use baffle-local `(x, y)` coordinates and an offset along
the target-surface normal. Positions can be queried in baffle-local or world
coordinates. Mounting and acoustic axes are independently represented.

A source reference has an explicit status: unresolved, provisional, measured,
or validated. The initial driver identifiers may be Alpha-15A, Beta-12LTA,
and FT17H, but this model assigns none of them a selected position or
radiating geometry.

## Coordinate frames

The baffle-local frame describes the target and mounts. The world frame
locates and orients the baffle relative to its environment. Observation and
listener geometry are deliberately outside this model and will be represented
separately.

## Run tests

From this directory:

```bash
python -m unittest -v
```

Only the Python standard library is required. No Gmsh, ElectroAcouPy, or
Bempp dependency is introduced.
