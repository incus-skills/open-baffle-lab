"""Check the acoustic image's imports and Gmsh-to-meshio mesh path.

This is an environment smoke test, not a BEM calibration or a validation of
ElectroacouPy's open-baffle formulation.
"""

from __future__ import annotations

import importlib.metadata
import tempfile
from pathlib import Path

import bempp_cl.api  # noqa: F401
import gmsh
import meshio
import numpy
import scipy
from electroacPy.acousticSim.bem import bem  # noqa: F401


def main() -> None:
    versions = {
        name: importlib.metadata.version(name)
        for name in (
            "electroacPy",
            "bempp-cl",
            "numpy",
            "scipy",
            "numba",
            "meshio",
            "gmsh",
        )
    }
    print("Acoustic environment package versions:")
    for name, version in versions.items():
        print(f"  {name}=={version}")

    with tempfile.TemporaryDirectory(prefix="acoustic-smoke-") as directory:
        mesh_path = Path(directory) / "sphere.msh"

        gmsh.initialize()
        try:
            gmsh.option.setNumber("General.Terminal", 0)
            gmsh.option.setNumber("Mesh.MshFileVersion", 2.2)
            gmsh.model.add("acoustic-environment-smoke")
            gmsh.model.occ.addSphere(0.0, 0.0, 0.0, 1.0)
            gmsh.model.occ.synchronize()

            surfaces = [tag for _, tag in gmsh.model.getEntities(2)]
            if not surfaces:
                raise RuntimeError("Gmsh did not create a sphere surface")

            gmsh.model.addPhysicalGroup(2, surfaces, 1)
            gmsh.model.setPhysicalName(2, 1, "sphere")
            gmsh.model.mesh.generate(2)
            gmsh.write(str(mesh_path))
        finally:
            gmsh.finalize()

        mesh = meshio.read(mesh_path)
        triangles = mesh.cells_dict.get("triangle")
        if triangles is None or len(triangles) == 0:
            raise RuntimeError("Gmsh MSH 2.2 output contains no triangle elements")

        print(
            "Gmsh/meshio check passed: "
            f"{len(triangles)} triangles, {len(mesh.points)} points"
        )

    print("Acoustic environment smoke test passed.")


if __name__ == "__main__":
    main()
