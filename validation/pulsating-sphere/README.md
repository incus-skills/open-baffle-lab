# Pulsating-sphere analytical calibration

## Question

Does the selected ElectroacouPy/Bempp exterior BEM path reproduce the complex
outgoing pressure field of a closed sphere with prescribed, uniform outward
radial velocity?

This isolates the acoustic solver from open-baffle geometry, driver
electromechanics, crossover, room and floor. It is the first executable
calibration step in the bounded solver-validation case.

## Analytical reference

For a sphere of radius a, uniform complex outward radial velocity U,
observation radius r >= a, angular frequency omega, and k = omega/c, the
reference pressure is

    p(r, omega) = j omega rho U a^2 / (r (1 + j k a))
                  * exp[-j k (r - a)]

The convention is time dependence exp(+j omega t), with outgoing spherical
waves proportional to exp(-j k r). The expression follows from the outgoing
spherical velocity potential and the prescribed radial derivative at the
sphere surface. The implementation uses the complex expression directly;
magnitude-only comparison is insufficient.

## Initial numerical projection

The runner run.py:

- creates a closed sphere in Gmsh and exports MSH 2.2 ASCII;
- assigns the sphere surface to physical group 1;
- imports that group as one radiating surface in ElectroacouPy's lower-level
  bem class;
- prescribes a uniform 1 m/s outward normal velocity;
- solves an exterior problem at 200, 400, 800 and 1200 Hz;
- evaluates complex pressure at three orthogonal points at the same radius;
- records analytical pressure, BEM pressure, relative complex error and
  spherical-symmetry spread in CSV and JSON.

The default sphere radius is 50 mm, the observation radius is 150 mm, and the
target mesh size is one sixth of the sphere radius. These are numerical test
parameters, not loudspeaker dimensions or acoustic design choices.

## Execution

Run inside the project acoustic image:

    mkdir -p artifacts/pulsating-sphere
    docker run --rm \
      --volume "$PWD:/workspace" \
      --workdir /workspace \
      --user "$(id -u):$(id -g)" \
      --env HOME=/tmp \
      --env NUMBA_CACHE_DIR=/tmp/numba-cache \
      ghcr.io/incus-skills/open-baffle-acoustic:<validated-tag-or-digest> \
      python validation/pulsating-sphere/run.py

Replace the image reference with a validated immutable digest when one has
been published. Until then, the repository workflow builds the Dockerfile
from source and runs the case in that image.

## Interpretation boundary

The initial runner is diagnostic. It checks that the solver executes and
returns finite complex pressure, and reports disagreement with the analytical
solution and symmetry between orthogonal observation points. It does not
declare a numerical pass threshold. That threshold should be considered only
after inspecting the first result, mesh sensitivity and solver behaviour.

A single mesh is not convergence evidence. A later refinement comparison
should hold geometry, frequencies, observation points, boundary condition and
solver tolerance fixed while varying mesh size. Any numerical acceptance
criterion must be stated with its tested range and basis.

Passing this closed-radiator calibration would not validate two-sided
open-baffle radiation, finite baffle edges, the direction-vector sign
convention, the Alpha-15A electromechanical model, or the complete loudspeaker.
Those remain separate tests.

## Outputs

- pulsating-sphere.msh — generated MSH 2.2 surface mesh.
- complex-pressure.csv — complex BEM and analytical pressure at each point.
- results.json — case definition, software versions, mesh details and error
  diagnostics.

The outputs are workflow artefacts, not committed source data. Retain the
workflow run and source commit with them.

## Mesh-refinement series

The CI workflow runs the same physical case at four target mesh sizes while
holding the sphere radius, medium, velocity, frequencies, observation points
and solver tolerance fixed:

| Resolution | Target element size |
|---|---:|
| Coarse | 12.5 mm |
| Medium | 8.333 mm |
| Fine | 6.25 mm |
| Very fine | 5 mm |

Each run writes its own mesh, complex-pressure CSV and JSON diagnostics under
`artifacts/pulsating-sphere/{coarse,medium,fine,very-fine}/`. Compare triangle
counts, complex error and symmetry across the series. The sequence is a mesh
sensitivity study, not by itself proof of asymptotic convergence. Element
quality, curvature representation and the observed error trend still need
inspection.
