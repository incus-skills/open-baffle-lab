# ElectroacouPy BEM suitability assessment

_Last checked: 2026-12-01_

## Purpose

Assess whether ElectroacouPy is a plausible tool for the initial continuous-baffle loudspeaker model, and identify the capabilities that must be verified before its results are treated as design evidence.

This is a documentation-based assessment of the published project handbook. No installation, code execution, mesh generation or simulation has been performed in this work unit.

## What the published documentation establishes

ElectroacouPy combines:
- a lumped-element model (LEM) for driver/enclosure interaction; and
- a boundary-element model (BEM) for acoustic radiation.

The BEM documentation describes exterior acoustic radiation as its primary focus and explicitly identifies diffraction studies as a suitable application. It supports imported meshes, radiating surface velocities, observation-point evaluation and boundary conditions. The evaluation interface includes polar radiation, pressure fields and field points.

The geometry workflow accepts CAD exported as STEP, meshes through Gmsh, and groups individual radiating surfaces so that they can be treated independently. The documentation's three-way loudspeaker example simplifies detailed driver geometry to flat radiating surfaces and an outer shell for exterior-field studies.

The BEM API also exposes direction coefficients for radiating surfaces. Its examples include multiple radiators with different radiation directions. This is potentially useful for representing several drivers on a common baffle, but it does not by itself prove that the two faces of an open-baffle diaphragm are represented with the correct phase and boundary conditions.

The handbook describes an infinite-boundary condition used to represent a floor by mirroring the mesh. It also notes a limitation: automatic re-meshing is not provided where the original and mirrored surfaces contact, so an offset is recommended to avoid overlap.

## Suitability for the initial flat-baffle case

**Promising, but not yet validated.**

ElectroacouPy's exterior BEM and diffraction functionality appears relevant to:
- finite baffle edge diffraction;
- interaction between several radiating surfaces;
- on-axis and off-axis pressure;
- horizontal and vertical polar response;
- free-field and idealised floor-reflection comparisons.

The LEM may provide a route to driver/enclosure interaction and driver surface velocity. The exact driver model import requirements and the relationship between LEM output and BEM radiator surfaces must be tested with the actual Alpha-15A data.

## Open-baffle-specific validation gates

Before using ElectroacouPy for the project model, test the following explicitly:

1. **Two-sided diaphragm radiation.** Establish how a single open-baffle driver is represented on both the front and rear faces. Confirm the sign, normal direction and phase relationship. If the software expects one radiator surface with a single direction, determine whether separate front/rear source surfaces or another representation is required.
2. **Finite-thickness baffle edges.** Confirm that the exported geometry includes the front, rear and edge surfaces required for the chosen BEM formulation. A zero-thickness panel or a single planar face may not reproduce the intended edge behaviour.
3. **Rigid baffle assumption.** The documented BEM workflow does not provide structural analysis. Treat the baffle as rigid unless a separate structural/acoustic model is coupled to it.
4. **Multiple drivers and complex summation.** Verify that the pressure contributions retain a consistent phase reference and can be exported or combined as complex quantities before crossover filtering.
5. **Frequency and mesh convergence.** Establish a mesh-refinement study at the highest frequency of interest. The handbook's wavelength-based mesh sizing is a starting point, not convergence evidence for this geometry.
6. **Ground plane.** Validate the mirrored-mesh floor model against a simple analytical or independently modelled case. Keep free-field results separate from floor-reflected results.
7. **Slot-loaded bass.** Do not assume the exterior BEM example captures internal slot/cavity resonances or coupled interior/exterior fields. The documentation notes that interfaces between domains and structural analysis are not available in the BEM modeler. Determine whether the proposed slot geometry can be represented adequately as exterior surfaces, or whether a different solver/model is required.

## Minimal validation sequence

1. Reproduce a simple rigid circular piston or equivalent baffled radiator case and compare against a known analytical result.
2. Reproduce a simple finite rectangular open-baffle dipole with both front and rear radiation represented. Check the front/rear phase relationship and the angular null.
3. Refine the mesh and compare complex pressure, not only SPL magnitude.
4. Add a second radiating surface and verify phase-coherent summation.
5. Add the three project drivers one at a time on a simplified continuous baffle.
6. Only after the flat-baffle case is credible, test whether the slot-loaded bass geometry can be represented within the same formulation.

Retain solver version, mesh settings, boundary conditions, source definitions and convergence results with every model.

## Current assessment

ElectroacouPy is a reasonable candidate for the **flat continuous-baffle exterior-radiation stage** because its published workflow explicitly targets loudspeaker radiation and diffraction and supports multiple radiating surfaces.

It is not yet established as a complete model for:
- both sides of an open-baffle diaphragm with correct phase;
- flexible baffle behaviour;
- coupled slot/cavity and exterior radiation;
- the full electrical crossover and amplifier interaction without additional circuit modelling.

The initial project should therefore keep the flat-baffle acoustic model, driver/electrical model and any later slot/cavity model as separable components until their interfaces are demonstrated.

## Sources

- [ElectroacouPy — Introduction](https://electroacpy.readthedocs.io/en/latest/)
- [ElectroacouPy — Boundary Element Modeler](https://electroacpy.readthedocs.io/en/latest/ad-bem/)
- [ElectroacouPy — Geometry import and meshing](https://electroacpy.readthedocs.io/en/latest/ab-system-and-mesh/)
- [ElectroacouPy — Lumped Element Modeler](https://electroacpy.readthedocs.io/en/latest/ac-lem/)
- [ElectroacouPy — Boundary Conditions](https://electroacpy.readthedocs.io/en/latest/ac-boundary-conditions/)

## Related project work

- [Initial continuous-baffle model baseline](../../design/initial-model-baseline.md)
- [Issue #1 — Baffle geometry and dipole response](https://github.com/incus-skills/open-baffle-lab/issues/1)
