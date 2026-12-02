# OB-1 ElectroAcouPy import and source-convention audit

This case follows the closed, consistently oriented MSH 2.2 geometry fixture. It checks whether the pinned ElectroAcouPy/Bempp environment imports that mesh with the physical surface groups and orientation intact, and whether its lower-level BEM wrapper constructs the expected two diaphragm source spaces from one global motion vector.

## Run

The repository's CPU-first acoustic image contains the pinned dependencies:

```bash
python validation/open-baffle-geometry/run.py \
  --output-dir artifacts/open-baffle-geometry

python validation/open-baffle-bem-import/run.py \
  --mesh artifacts/open-baffle-geometry/ob-1-reference-fixture.msh \
  --output-dir artifacts/open-baffle-bem-import
```

The runner requires `electroacPy==2025.7.1`, imports the MSH through `bempp_cl.api.import_grid`, then instantiates `electroacPy.acousticSim.bem.bem` with the front and rear diaphragm groups only. Both receive a 1 m/s complex velocity input at 200 Hz and the same global +Z direction vector.

## Checks

- All five MSH physical groups survive import with their expected triangle counts.
- The imported front and rear diaphragm normals retain opposite +Z projections.
- The two radiating velocity spaces contain only their respective diaphragm group elements.
- ElectroAcouPy's per-triangle direction-correction coefficients match the imported normal projections: positive on the front face and negative on the rear.
- The prescribed complex velocity input remains 1 + 0j m/s in both source arrays.
- The complete mesh remains the pressure-boundary grid; only the diaphragm faces are selected as radiating source groups. The stationary front/rear baffle and perimeter groups are not assigned a non-zero source velocity in this setup.

The wrapper applies an additional leading minus sign when it constructs its internal Bempp velocity GridFunction. The audit records those resulting algebraic coefficients separately; it does not interpret that implementation detail alone as a physical phase result.

## Boundary

This is an import and source-space construction audit only. It deliberately does **not** call `solve()` or `getMicPressure()`. It therefore establishes no acoustic pressure, dipole polar, phase-coherence, edge-diffraction, mesh-convergence or solver-accuracy result. It also does not validate the physical Alpha-15A cone/baffle junction, surround, rim, clearance gap or leakage.

The geometry remains an idealised area-equivalent flush piston. The 18 mm plate thickness is still an API/mesh fixture parameter, not a construction choice.

## Follow-on pressure-field diagnostic

The next bounded stage now exercises a one-frequency prescribed-velocity pressure solve and reports complex front/rear mirrored-point symmetry. See [OB-1 pressure-field symmetry diagnostic](../open-baffle-pressure-field/README.md). It remains a separate gate and does not alter the interpretation boundary of this import-only test.


The subsequent pressure-field stage now also captures the GMRES convergence status that ElectroAcouPy's `solve()` wrapper otherwise discards. See the [GMRES tolerance sensitivity gate](../open-baffle-pressure-field/README.md).


## Mesh-resolution use

The import audit checks the stable physical-group IDs and source-space membership, not fixed triangle counts. Triangle counts are expected to vary with target mesh size; each run records its observed per-group counts. This allows the same source-convention audit to be reused for a mesh-refinement comparison without treating the baseline discretisation as a required topology.
