# Reproducible acoustic-simulation environment

## Purpose and boundary

The acoustic environment is a reusable project resource. It provides the computational software; geometry, simulation definitions, inputs and results remain project artefacts outside the image.

The first environment is deliberately CPU-first. It is intended to establish a repeatable software and mesh-generation foundation before the pulsating-sphere calibration is implemented. The current workflow is an **environment build and smoke test**, not an acoustic calibration and not evidence that ElectroacouPy's open-baffle formulation is valid.

## Three separate concerns

### Environment definition

- Python 3.12.
- ElectroacouPy and Bempp-cl.
- NumPy, SciPy and Numba.
- meshio for mesh interchange.
- Gmsh for geometry generation and meshing, installed from the official Linux no-X package index to avoid Gmsh's graphics-enabled wheel dependencies.
- The minimal Tcl/Tk runtime required by ElectroacouPy's current package initialisation path.

The direct package versions are recorded in `containers/acoustic/requirements.lock`; the human-maintained direct dependency list is `containers/acoustic/requirements.in`. Gmsh is resolved through the official `https://gmsh.info/python-packages-dev-nox` index, with the exact wheel version pinned in the lock file.

The current lock file pins the direct dependencies, but is not yet a hash-complete transitive lock. Pip resolves transitive dependencies during the image build. The build records the complete resolved package set in `/opt/acoustic-environment.txt`, and the workflow retains that manifest as an artifact. The published image digest is the authoritative executable environment for subsequent runs. A fully resolved, hash-pinned dependency lock remains a follow-up hardening task after the first successful build exposes the actual dependency graph and any compatibility adjustments.

Python 3.12 is selected because ElectroacouPy documents verification on Linux and Windows for Python 3.9–3.12. ElectroacouPy's published installation route is PyPI. Bempp-cl documents NumPy, SciPy, Numba and meshio as its required base dependencies; OpenCL is optional and is intentionally excluded from this CPU-first baseline. Gmsh is included for our own geometry-generation and meshing work, not because every ElectroacouPy operation requires it.

### Headless Gmsh package choice

The standard PyPI Gmsh wheel includes graphics-related native dependencies. The container instead uses the Gmsh team's Linux no-X package index (`python-packages-dev-nox`), as recommended by the official Gmsh download page for Linux systems without X Windows. The Dockerfile supplies this as an additional package index while the other dependencies continue to resolve from PyPI.

The no-X index exposes Gmsh 5.0.0 development snapshots rather than a no-X wheel matching the project's previous stable 4.15.2 pin. The environment therefore pins `gmsh==5.0.0.dev20261202+nox` explicitly. This is a deliberate trade: avoid Gmsh's graphics-enabled wheel dependencies while accepting a development-version Gmsh API in the environment baseline. The existing import and MSH 2.2 mesh-generation smoke test must pass before this change is treated as validated. If Gmsh 5 introduces compatibility issues, the alternative is to package the official stable 4.15.2 no-X SDK separately rather than silently reinstalling the graphics-enabled PyPI wheel.

### ElectroacouPy's Tk import requirement

The first hosted run using the Gmsh no-X wheel built the image successfully but failed during the smoke-test imports. The traceback showed that importing `electroacPy.acousticSim.bem` first executes ElectroacouPy's top-level package initialisation, which imports `electroAcousticDriver.py`; that module imports Python's `tkinter` unconditionally. The resulting missing library was `libtk8.6.so`.

This is an ElectroacouPy package-initialisation dependency, not a dependency of the Gmsh no-X wheel. The image therefore installs Debian's `libtk8.6` runtime package and lets apt supply its required shared-library dependencies. This does not install a display server, OpenGL stack or FLTK runtime, and the smoke test remains headless. Whether this minimal runtime closure is sufficient is to be established by the next hosted build.

Optional plotting, notebook, IDE and OpenCL packages are not included as deliberate environment features. ElectroacouPy currently brings some plotting packages transitively; those are not yet promoted to direct project dependencies.

## Container image and registry roles

The image definition is `containers/acoustic/Dockerfile`.

- The image contains the runtime and installed packages only.
- It does not copy project geometry, simulation cases or results into the image.
- The workflow builds the image once per environment validation run and tests that same local image.
- **GHCR is the canonical operational registry:** `ghcr.io/incus-skills/open-baffle-acoustic`.
- Successful pushes to `main` publish commit-specific and `latest` tags to GHCR using the workflow's `GITHUB_TOKEN`; no separate registry credential is required.
- Use the commit-specific tag or, preferably, the registry digest for scientific runs. Treat `latest` as a convenience pointer, not a reproducibility identifier.

Docker Hub is an optional distribution mirror, not a second source of truth and not part of routine publication. An intentional mirror can be published by manually dispatching the environment workflow on `main` and selecting `publish_dockerhub`. That operation requires repository Actions secrets `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN`, and publishes the same source-commit-tagged image plus `latest` to `<DOCKERHUB_USERNAME>/open-baffle-acoustic`.

A Docker Hub mirror should be made only when there is a concrete distribution or operational reason—for example, a consumer environment that relies on Docker Hub, a planned external release, or a registry-access contingency. Periodic mirroring may be introduced if an actual cadence or retention requirement emerges; it is not scheduled by default. A mirror must correspond to an already validated main-branch image and retain the source commit identity. GHCR remains canonical if the registries diverge.

BuildKit's GitHub Actions cache is used to reuse unchanged Docker layers. A change to the Python requirements invalidates the package-install layer; a change to simulation code or geometry will not, because those inputs are not copied into the image.

## Workflow

`.github/workflows/acoustic-environment.yml` runs on:

- pull requests that change the environment definition, workflow or this document;
- pushes to `main` that change those paths;
- manual dispatch.

Pull requests build and smoke-test locally without publishing. A successful push to `main` publishes the canonical image to GHCR. Manual dispatch normally performs a build and smoke test only; the optional Docker Hub mirror is available only when manually requested from `main`. The workflow also uploads an environment manifest containing the resolved Python package versions, local image ID and source commit.

The smoke test checks that the primary Python interfaces import, creates a small sphere surface mesh through the Gmsh Python API using MSH 2.2, and reads the resulting triangles through meshio. It does not solve a BEM problem, instantiate an ElectroacouPy model, or validate acoustic output. Gmsh itself uses the no-X wheel; the image separately supplies the Tk shared library required by ElectroacouPy's current top-level import path. Successful CI execution will establish whether this combination is sufficient for the headless environment.

## Repeated simulation and result retention

Simulation inputs and outputs will be mounted into the container at runtime. A simulation run should record at least:

- source Git commit;
- container image tag and immutable digest;
- simulation case and geometry identifiers;
- mesh generator version, mesh format, resolution and physical groups;
- frequency array;
- source velocity, direction and phase convention;
- boundary conditions and solver settings;
- evaluation points and requested outputs;
- convergence and validation information.

Keep generated meshes, solver state and results outside the image. The first calibration workflow should upload numerical outputs, run metadata and relevant logs as GitHub Actions artifacts. Larger or long-lived result collections may later need a dedicated storage location; that decision should follow actual result size and retention requirements rather than being built into this environment bootstrap.

The computational lifecycle should remain separable: environment build, geometry/mesh generation, model assembly, BEM solve, field evaluation and plotting. A change to an evaluation grid should not force mesh generation or a BEM solve when the underlying model state remains reusable, provided the solver exposes a safe way to persist and restore that state.

## Initial validation boundary

The current smoke test establishes only that the selected packages can be imported and that the Gmsh-to-meshio mesh path works in the container. The next engineering validation remains separate:

1. establish a small analytical radiator reference;
2. generate and load its mesh through the intended ElectroacouPy API;
3. run the solver and compare complex pressure with the analytical result;
4. then test the finite rectangular open-baffle dipole and its two-sided velocity convention.

No calibration, open-baffle simulation or measurement result is claimed by this environment setup.

## References

- [ElectroacouPy installation and supported Python versions](https://electroacpy.readthedocs.io/en/latest/)
- [Bempp installation and CPU/Numba backend](https://bempp.com/installation.html)
- [Docker BuildKit cache in GitHub Actions](https://docs.docker.com/build/ci/github-actions/cache/)
