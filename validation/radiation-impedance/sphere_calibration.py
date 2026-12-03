#!/usr/bin/env python3
"""Calibrate generalised boundary-pressure integration on a pulsating sphere.

The sphere's uniform outward radial velocity is a separate motion shape from
the OB-1 piston translation. Its analytical radiation impedance provides a
sign, units and boundary-pressure integration check.
"""
from __future__ import annotations

import argparse
import csv
import importlib
import json
import platform
import sys
import traceback
from importlib.metadata import version
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

C0 = 343.0
RHO0 = 1.22
RADIUS_M = 0.05
VELOCITY_M_S = 1.0 + 0.0j
FREQUENCIES_HZ = np.array([200.0, 400.0, 800.0, 1200.0])


def make_sphere_mesh(path: Path, radius: float, mesh_size: float) -> int:
    import gmsh
    import meshio

    gmsh.initialize()
    try:
        gmsh.option.setNumber("General.Terminal", 0)
        gmsh.option.setNumber("Mesh.MshFileVersion", 2.2)
        gmsh.option.setNumber("Mesh.Binary", 0)
        gmsh.option.setNumber("Mesh.MeshSizeMin", mesh_size)
        gmsh.option.setNumber("Mesh.MeshSizeMax", mesh_size)
        gmsh.model.add("radiation-impedance-sphere")
        gmsh.model.occ.addSphere(0.0, 0.0, 0.0, radius)
        gmsh.model.occ.synchronize()
        surfaces = [tag for dimension, tag in gmsh.model.getEntities(2) if dimension == 2]
        if len(surfaces) != 1:
            raise RuntimeError(f"Expected one sphere surface, found {len(surfaces)}")
        gmsh.model.addPhysicalGroup(2, surfaces, 1)
        gmsh.model.setPhysicalName(2, 1, "pulsating_sphere")
        gmsh.model.mesh.generate(2)
        gmsh.write(str(path))
    finally:
        gmsh.finalize()
    mesh = meshio.read(path)
    triangles = mesh.cells_dict.get("triangle")
    if triangles is None or len(triangles) == 0:
        raise RuntimeError("Sphere mesh contains no triangles")
    return int(len(triangles))


def track_gmres(study):
    module = importlib.import_module("electroacPy.acousticSim.bem")
    original = module.gmres
    diagnostics = []

    def wrapped(*args, **kwargs):
        kwargs["return_residuals"] = True
        solution, info, residuals = original(*args, **kwargs)
        values = np.asarray(residuals, dtype=float).reshape(-1)
        diagnostics.append({
            "info": int(info),
            "iteration_count": int(len(values)),
            "final_callback_residual": float(values[-1]) if len(values) else None,
        })
        return solution, info

    module.gmres = wrapped
    try:
        study.solve(solver="gmres")
    finally:
        module.gmres = original
    if len(diagnostics) != len(study.frequency) or any(item["info"] != 0 for item in diagnostics):
        raise RuntimeError(f"Sphere BEM source solves did not all converge: {diagnostics}")
    return diagnostics


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("artifacts/radiation-impedance-sphere"))
    parser.add_argument("--radius", type=float, default=RADIUS_M)
    parser.add_argument("--mesh-size", type=float, default=RADIUS_M / 6.0)
    parser.add_argument("--frequencies", type=float, nargs="+", default=FREQUENCIES_HZ.tolist())
    parser.add_argument("--tolerance", type=float, default=1e-5)
    args = parser.parse_args()
    if args.radius <= 0.0 or args.mesh_size <= 0.0 or args.tolerance <= 0.0:
        parser.error("radius, mesh size and tolerance must be positive")
    frequencies = np.asarray(args.frequencies, dtype=float)
    if frequencies.ndim != 1 or len(frequencies) == 0 or np.any(~np.isfinite(frequencies)) or np.any(frequencies <= 0.0):
        parser.error("frequencies must be finite and positive")
    if np.any(np.diff(frequencies) <= 0.0):
        parser.error("frequencies must be strictly increasing")

    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    print(f"[radiation-impedance] output directory: {output}", flush=True)
    import electroacPy
    import gmsh
    import meshio
    import scipy
    from electroacPy.acousticSim.bem import bem
    from radiation_impedance import integrate_generalised_pressure
    print("[radiation-impedance] dependencies imported", flush=True)
    mesh_path = output / "pulsating-sphere.msh"
    triangle_count = make_sphere_mesh(mesh_path, args.radius, args.mesh_size)
    print(f"[radiation-impedance] sphere mesh generated: {triangle_count} triangles", flush=True)

    study = bem(
        str(mesh_path),
        [1],
        [np.full(len(frequencies), VELOCITY_M_S, dtype=complex)],
        frequencies,
        domain="exterior",
        c_0=C0,
        rho_0=RHO0,
        tol=args.tolerance,
    )
    print("[radiation-impedance] BEM object created", flush=True)
    gmres = track_gmres(study)
    print(f"[radiation-impedance] BEM solves converged: {gmres}", flush=True)

    rows = []
    diagnostics = []
    for index, frequency in enumerate(frequencies):
        print(f"[radiation-impedance] integrate boundary pressure at {frequency:g} Hz", flush=True)
        pressure = study.p_mesh[index, 0]
        force, integration = integrate_generalised_pressure(
            study.grid_sim,
            pressure,
            [1],
            mode="uniform_normal",
        )
        z_numerical = force / VELOCITY_M_S
        omega = 2.0 * np.pi * frequency
        k = omega / C0
        p_surface_analytic = 1j * omega * RHO0 * VELOCITY_M_S * args.radius / (1.0 + 1j * k * args.radius)
        z_analytic = 4.0 * np.pi * args.radius**2 * p_surface_analytic / VELOCITY_M_S
        relative_error = abs(z_numerical - z_analytic) / abs(z_analytic)
        if not np.isfinite(z_numerical.real) or not np.isfinite(z_numerical.imag):
            raise RuntimeError(f"Non-finite radiation impedance at {frequency:g} Hz")
        if z_numerical.real <= 0.0:
            raise RuntimeError(
                f"Non-positive radiation resistance at {frequency:g} Hz: {z_numerical}"
            )
        row = {
            "frequency_hz": float(frequency),
            "numerical_zrad_real_n_s_m": float(z_numerical.real),
            "numerical_zrad_imag_n_s_m": float(z_numerical.imag),
            "analytical_zrad_real_n_s_m": float(z_analytic.real),
            "analytical_zrad_imag_n_s_m": float(z_analytic.imag),
            "relative_complex_error": float(relative_error),
            "numerical_boundary_force_real_n": float(force.real),
            "numerical_boundary_force_imag_n": float(force.imag),
        }
        rows.append(row)
        diagnostics.append({
            **row,
            "integration": integration,
            "gmres": gmres[index],
            "analytical_surface_pressure_pa": {
                "real": float(p_surface_analytic.real),
                "imag": float(p_surface_analytic.imag),
            },
        })

    with (output / "radiation-impedance.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    result = {
        "case": "pulsating-sphere-generalised-radiation-impedance",
        "status": "executed; integration sign and units compared with analytical sphere impedance",
        "convention": {
            "time_dependence": "exp(+j omega t)",
            "outgoing_wave": "exp(-j k r)",
            "positive_surface_velocity": "outward radial",
            "generalised_force": "integral of boundary pressure over the closed sphere",
            "radiation_impedance": "generalised force divided by prescribed radial velocity",
        },
        "medium": {"rho_kg_m3": RHO0, "c_m_s": C0},
        "geometry": {
            "radius_m": float(args.radius),
            "analytical_surface_area_m2": float(4.0 * np.pi * args.radius**2),
            "mesh_triangle_count": triangle_count,
            "mesh_target_size_m": float(args.mesh_size),
            "mesh_sha256": __import__("hashlib").sha256(mesh_path.read_bytes()).hexdigest(),
        },
        "solver": {
            "electroacPy_version": version("electroacPy"),
            "bempp_cl_version": version("bempp-cl"),
            "python_version": platform.python_version(),
            "numpy_version": np.__version__,
            "scipy_version": scipy.__version__,
            "domain": "exterior",
            "gmres_tolerance": float(args.tolerance),
            "gmres_source_solves": gmres,
        },
        "frequency_results": diagnostics,
        "maximum_relative_complex_impedance_error": float(max(row["relative_complex_error"] for row in rows)),
        "interpretation": [
            "P1 pressure evaluated at each planar triangle centroid; centroid quadrature integrates a linear P1 field exactly on each triangle.",
            "The sphere's faceted mesh approximates the analytical curved surface; the impedance discrepancy includes geometry discretisation and BEM solution effects.",
            "The test checks the integration sign, units and extraction against a known passive radial source. It does not establish finite-plate radiation impedance accuracy.",
        ],
    }
    (output / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("Frequency (Hz) | Zrad numerical (N s/m) | Zrad analytical (N s/m) | complex error")
    for row in rows:
        print(
            f"{row['frequency_hz']:14.1f} | "
            f"{row['numerical_zrad_real_n_s_m']:+.6e}{row['numerical_zrad_imag_n_s_m']:+.6e}j | "
            f"{row['analytical_zrad_real_n_s_m']:+.6e}{row['analytical_zrad_imag_n_s_m']:+.6e}j | "
            f"{row['relative_complex_error']:.6e}"
        )
    print(f"Results written to {output}")


if __name__ == "__main__":
    try:
        main()
    except BaseException:
        debug_dir = Path("artifacts/radiation-impedance-sphere")
        debug_dir.mkdir(parents=True, exist_ok=True)
        (debug_dir / "exception.txt").write_text(traceback.format_exc(), encoding="utf-8")
        raise
