#!/usr/bin/env python3
"""Run a bounded analytical pulsating-sphere comparison with ElectroacouPy.

The script records complex pressure and numerical diagnostics. Successful
execution is not, by itself, acceptance of the solver calibration.
"""
from __future__ import annotations

import argparse
import csv
import json
import platform
from pathlib import Path

import electroacPy
import gmsh
import meshio
import numpy as np
import scipy
from electroacPy.acousticSim.bem import bem

C0 = 343.0
RHO0 = 1.22
RADIUS = 0.05
VELOCITY = 1.0 + 0.0j
FREQUENCIES = np.array([200.0, 400.0, 800.0, 1200.0])
OBSERVATION_RADIUS = 3.0 * RADIUS


def analytical_pressure(
    frequency: np.ndarray,
    radius: float,
    observation_radius: float,
    radial_velocity: complex,
    sound_speed: float = C0,
    density: float = RHO0,
) -> np.ndarray:
    """Outgoing pressure for a sphere with prescribed outward radial velocity.

    Uses exp(+j omega t) time dependence and exp(-j k r) outgoing waves.
    """
    omega = 2.0 * np.pi * frequency
    k = omega / sound_speed
    return (
        1j * omega * density * radial_velocity * radius**2
        / (observation_radius * (1.0 + 1j * k * radius))
        * np.exp(-1j * k * (observation_radius - radius))
    )


def make_sphere_mesh(mesh_path: Path, radius: float, mesh_size: float) -> int:
    """Create a closed spherical surface in Gmsh MSH 2.2, physical group 1."""
    gmsh.initialize()
    try:
        gmsh.option.setNumber("General.Terminal", 0)
        gmsh.option.setNumber("Mesh.MshFileVersion", 2.2)
        gmsh.option.setNumber("Mesh.Binary", 0)
        gmsh.option.setNumber("Mesh.MeshSizeMin", mesh_size)
        gmsh.option.setNumber("Mesh.MeshSizeMax", mesh_size)
        gmsh.model.add("pulsating-sphere")
        gmsh.model.occ.addSphere(0.0, 0.0, 0.0, radius)
        gmsh.model.occ.synchronize()
        surfaces = [tag for dimension, tag in gmsh.model.getEntities(2) if dimension == 2]
        if len(surfaces) != 1:
            raise RuntimeError(f"Expected one spherical surface, found {len(surfaces)}")
        gmsh.model.addPhysicalGroup(2, surfaces, 1)
        gmsh.model.setPhysicalName(2, 1, "pulsating_sphere")
        gmsh.model.mesh.generate(2)
        gmsh.write(str(mesh_path))
    finally:
        gmsh.finalize()

    mesh = meshio.read(mesh_path)
    triangles = mesh.cells_dict.get("triangle")
    if triangles is None or len(triangles) == 0:
        raise RuntimeError("Generated sphere mesh contains no triangles")
    return int(len(triangles))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("artifacts/pulsating-sphere"))
    parser.add_argument("--radius", type=float, default=RADIUS)
    parser.add_argument("--mesh-size", type=float, default=RADIUS / 6.0)
    parser.add_argument("--frequencies", type=float, nargs="+", default=FREQUENCIES.tolist())
    parser.add_argument("--observation-radius", type=float, default=OBSERVATION_RADIUS)
    parser.add_argument("--tolerance", type=float, default=1e-5)
    args = parser.parse_args()

    if args.radius <= 0 or args.mesh_size <= 0:
        parser.error("radius and mesh-size must be positive")
    if args.observation_radius <= args.radius:
        parser.error("observation-radius must be outside the sphere")
    frequencies = np.asarray(args.frequencies, dtype=float)
    if frequencies.ndim != 1 or len(frequencies) == 0 or np.any(frequencies <= 0):
        parser.error("frequencies must be positive")
    if np.any(np.diff(frequencies) <= 0):
        parser.error("frequencies must be strictly increasing")

    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    mesh_path = output_dir / "pulsating-sphere.msh"
    triangle_count = make_sphere_mesh(mesh_path, args.radius, args.mesh_size)

    # One closed radiating surface; the default normal direction is outward.
    study = bem(
        str(mesh_path),
        [1],
        [np.full(frequencies.shape, VELOCITY, dtype=complex)],
        frequencies,
        domain="exterior",
        c_0=C0,
        rho_0=RHO0,
        tol=args.tolerance,
    )
    study.solve(solver="gmres")

    observation_points = np.array([
        [args.observation_radius, 0.0, 0.0],
        [0.0, args.observation_radius, 0.0],
        [0.0, 0.0, args.observation_radius],
    ], dtype=float)
    calculated = np.asarray(study.getMicPressure(observation_points))
    if calculated.shape != (len(frequencies), len(observation_points)):
        raise RuntimeError(f"Unexpected pressure array shape: {calculated.shape}")
    if not np.all(np.isfinite(calculated)):
        raise RuntimeError("BEM pressure contains non-finite values")

    reference = analytical_pressure(frequencies, args.radius, args.observation_radius, VELOCITY)
    relative_error = np.abs(calculated - reference[:, None]) / np.maximum(
        np.abs(reference[:, None]), np.finfo(float).tiny
    )
    symmetry_spread = np.max(np.abs(calculated - calculated[:, :1]), axis=1) / np.maximum(
        np.abs(calculated[:, :1]).ravel(), np.finfo(float).tiny
    )

    rows = []
    for fi, frequency in enumerate(frequencies):
        for pi, point in enumerate(observation_points):
            pressure = calculated[fi, pi]
            expected = reference[fi]
            rows.append({
                "frequency_hz": float(frequency),
                "point_index": pi,
                "x_m": float(point[0]),
                "y_m": float(point[1]),
                "z_m": float(point[2]),
                "bem_real_pa": float(pressure.real),
                "bem_imag_pa": float(pressure.imag),
                "analytic_real_pa": float(expected.real),
                "analytic_imag_pa": float(expected.imag),
                "relative_complex_error": float(relative_error[fi, pi]),
            })

    csv_path = output_dir / "complex-pressure.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    result = {
        "case": "pulsating-sphere",
        "status": "executed; numerical acceptance not yet assessed",
        "convention": {
            "time_dependence": "exp(+j omega t)",
            "outgoing_wave": "exp(-j k r)",
            "positive_radial_velocity": "outward",
            "pressure_units": "Pa",
            "length_units": "m",
        },
        "medium": {"sound_speed_m_s": C0, "density_kg_m3": RHO0},
        "source": {
            "geometry": "rigid spherical surface",
            "radius_m": args.radius,
            "uniform_radial_velocity_m_s": {"real": VELOCITY.real, "imag": VELOCITY.imag},
            "physical_group": 1,
        },
        "mesh": {
            "file": mesh_path.name,
            "format": "Gmsh MSH 2.2 ASCII",
            "target_size_m": args.mesh_size,
            "triangle_count": triangle_count,
        },
        "solver": {
            "name": "ElectroacouPy lower-level BEM",
            "domain": "exterior",
            "method": "gmres",
            "tolerance": args.tolerance,
            "package_version": getattr(electroacPy, "__version__", "not exposed"),
            "numpy_version": np.__version__,
            "scipy_version": scipy.__version__,
            "python_version": platform.python_version(),
        },
        "evaluation": {
            "frequencies_hz": frequencies.tolist(),
            "observation_radius_m": args.observation_radius,
            "points_m": observation_points.tolist(),
            "analytical_pressure_pa": [
                {"real": float(value.real), "imag": float(value.imag)} for value in reference
            ],
            "maximum_relative_complex_error_by_frequency": np.max(relative_error, axis=1).tolist(),
            "spherical_symmetry_relative_spread_by_frequency": symmetry_spread.tolist(),
        },
        "interpretation": (
            "Execution and finite-output checks only. No numerical pass threshold "
            "has been adopted; inspect complex magnitude, phase, symmetry and mesh "
            "refinement before accepting the calibration."
        ),
    }
    (output_dir / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    print(f"Mesh: {triangle_count} triangles")
    print("Frequency (Hz) | max complex relative error | symmetry spread")
    for frequency, error, spread in zip(frequencies, np.max(relative_error, axis=1), symmetry_spread):
        print(f"{frequency:14.1f} | {error:26.6g} | {spread:15.6g}")
    print(f"Results written to {output_dir}")


if __name__ == "__main__":
    main()
