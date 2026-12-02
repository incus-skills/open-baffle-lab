#!/usr/bin/env python3
"""Run a bounded OB-1 two-sided pressure-field diagnostic.

This executes prescribed-velocity exterior BEM solves at one or more explicit
frequencies. It checks finite complex pressure and linear source summation,
then reports front/rear antisymmetry under reflection about the plate
mid-plane. No acoustic acceptance threshold or design interpretation is
imposed.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import importlib
import importlib.metadata
import json
import platform
from pathlib import Path

import numpy as np
from electroacPy.acousticSim.bem import bem

C0 = 343.0
RHO0 = 1.22
FREQUENCY_HZ = 200.0
VELOCITY_M_S = 1.0 + 0.0j
GLOBAL_MOTION = np.array([0.0, 0.0, 1.0])
POLAR_ANGLES_DEG = np.array([0.0, 20.0, 40.0, 60.0, 80.0])
OBSERVATION_RADIUS_M = 1.0
FRONT_GROUP = 3
REAR_GROUP = 4
EXPECTED_GROUPS = {1, 2, 3, 4, 5}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def complex_pair(value: complex) -> dict[str, float]:
    return {"real": float(value.real), "imag": float(value.imag)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mesh",
        type=Path,
        default=Path("artifacts/open-baffle-geometry/ob-1-reference-fixture.msh"),
    )
    parser.add_argument(
        "--geometry-audit",
        type=Path,
        default=Path("artifacts/open-baffle-geometry/normal-audit.json"),
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("artifacts/open-baffle-pressure-field"),
    )
    frequency_group = parser.add_mutually_exclusive_group()
    frequency_group.add_argument("--frequency", type=float, default=None, help="single-frequency mode; defaults to 200 Hz")
    frequency_group.add_argument("--frequencies", type=str, default=None, help="comma-separated, strictly increasing frequency list for a sweep")
    parser.add_argument("--radius", type=float, default=OBSERVATION_RADIUS_M)
    parser.add_argument("--tolerance", type=float, default=1e-5)
    args = parser.parse_args()

    if args.frequencies is None:
        single_frequency = FREQUENCY_HZ if args.frequency is None else args.frequency
        frequencies = np.asarray([single_frequency], dtype=float)
    else:
        try:
            frequencies = np.asarray([float(value.strip()) for value in args.frequencies.split(",")], dtype=float)
        except ValueError as exc:
            parser.error(f"Could not parse --frequencies: {exc}")
    require(frequencies.ndim == 1 and len(frequencies) > 0, "At least one frequency is required")
    require(np.all(np.isfinite(frequencies)) and np.all(frequencies > 0.0), "Frequencies must be finite and positive")
    require(np.all(np.diff(frequencies) > 0.0), "Frequencies must be strictly increasing")
    require(args.radius > 0.0, "Observation radius must be positive")
    require(args.tolerance > 0.0, "Solver tolerance must be positive")

    mesh_path = args.mesh.resolve()
    audit_path = args.geometry_audit.resolve()
    require(mesh_path.is_file(), f"Mesh does not exist: {mesh_path}")
    require(audit_path.is_file(), f"Geometry audit does not exist: {audit_path}")

    geometry_audit = json.loads(audit_path.read_text(encoding="utf-8"))
    geometry = geometry_audit["geometry"]
    mesh_audit = geometry_audit["mesh"]
    thickness = float(geometry["trial_thickness_m"])
    centre_x, centre_y = map(float, geometry["diaphragm_centre_m"])
    midplane_z = thickness / 2.0
    require(thickness > 0.0, "Geometry audit contains a non-positive plate thickness")

    electroacpy_version = importlib.metadata.version("electroacPy")
    bempp_version = importlib.metadata.version("bempp-cl")
    require(electroacpy_version == "2025.7.1", f"Unexpected electroacPy version: {electroacpy_version}")
    require(bempp_version == "0.4.2", f"Unexpected bempp-cl version: {bempp_version}")

    # Each angle creates a front/rear observation pair mirrored about the
    # geometric mid-plane of the finite-thickness plate.
    points = []
    point_pairs = []
    for angle_deg in POLAR_ANGLES_DEG:
        angle = np.deg2rad(angle_deg)
        x = centre_x + args.radius * np.sin(angle)
        y = centre_y
        z_offset = args.radius * np.cos(angle)
        front_index = len(points)
        points.append([x, y, midplane_z + z_offset])
        rear_index = len(points)
        points.append([x, y, midplane_z - z_offset])
        point_pairs.append({
            "angle_deg_from_positive_z": float(angle_deg),
            "front_index": front_index,
            "rear_index": rear_index,
        })
    observation_points = np.asarray(points, dtype=float)

    velocity = np.full(len(frequencies), VELOCITY_M_S, dtype=complex)
    study = bem(
        str(mesh_path),
        [FRONT_GROUP, REAR_GROUP],
        [velocity.copy(), velocity.copy()],
        frequencies,
        domain="exterior",
        c_0=C0,
        rho_0=RHO0,
        tol=args.tolerance,
        direction=[GLOBAL_MOTION.tolist(), GLOBAL_MOTION.tolist()],
    )

    require(study.isComputed is False, "BEM object unexpectedly computed before solve")
    internal_source_coefficients = []
    for index, expected_sign in enumerate((-1.0, 1.0)):
        coefficients = np.asarray(study.u_mesh[0, index].coefficients if study.isComputed else (
            -study.coeff_radSurf[0, index, :int(study.dof[index])] *
            study.correctionCoefficients[index]
        ), dtype=complex)
        require(
            np.allclose(coefficients, expected_sign * VELOCITY_M_S, rtol=0.0, atol=1e-12),
            f"Unexpected internal source coefficient sign for source index {index}",
        )
        internal_source_coefficients.append({
            "physical_group": [FRONT_GROUP, REAR_GROUP][index],
            "expected_internal_coefficient": complex_pair(complex(expected_sign) * VELOCITY_M_S),
            "coefficient_min": complex_pair(complex(np.min(coefficients))),
            "coefficient_max": complex_pair(complex(np.max(coefficients))),
        })

    # ElectroAcouPy's solve() wrapper discards the GMRES info return value.
    # Temporarily wrap the installed module reference to retain convergence
    # status and the callback residual sequence for each source solve.
    bem_module = importlib.import_module("electroacPy.acousticSim.bem")
    original_gmres = bem_module.gmres
    gmres_diagnostics = []

    def tracked_gmres(*gmres_args, **gmres_kwargs):
        gmres_kwargs["return_residuals"] = True
        solution, info, residuals = original_gmres(*gmres_args, **gmres_kwargs)
        residual_values = np.asarray(residuals, dtype=float).reshape(-1)
        gmres_diagnostics.append({
            "solve_call_index": len(gmres_diagnostics),
            "info": int(info),
            "iteration_count": int(len(residual_values)),
            "final_callback_residual": (
                float(residual_values[-1]) if len(residual_values) else None
            ),
            "callback_residual_interpretation": (
                "Bempp IterationCounter value from the SciPy GMRES callback; "
                "not independently normalised"
            ),
        })
        return solution, info

    bem_module.gmres = tracked_gmres
    try:
        study.solve(solver="gmres")
    finally:
        bem_module.gmres = original_gmres
    require(study.isComputed is True, "BEM solve did not mark the study computed")

    pressure_total, pressure_by_source = study.getMicPressure(
        observation_points,
        individualSpeakers=True,
    )
    pressure_total = np.asarray(pressure_total, dtype=complex)
    pressure_by_source = np.asarray(pressure_by_source, dtype=complex)
    require(
        pressure_total.shape == (len(frequencies), len(observation_points)),
        f"Unexpected total pressure shape: {pressure_total.shape}",
    )
    require(
        pressure_by_source.shape == (len(frequencies), len(observation_points), 2),
        f"Unexpected per-source pressure shape: {pressure_by_source.shape}",
    )
    require(np.all(np.isfinite(pressure_total)), "Total pressure contains non-finite values")
    require(np.all(np.isfinite(pressure_by_source)), "Per-source pressure contains non-finite values")

    reconstructed_total = np.sum(pressure_by_source, axis=2)
    summation_error = np.abs(pressure_total - reconstructed_total)
    summation_scale = np.maximum(np.abs(pressure_total), np.finfo(float).tiny)
    max_relative_summation_error = float(np.max(summation_error / summation_scale))
    require(
        np.allclose(pressure_total, reconstructed_total, rtol=1e-10, atol=1e-12),
        "Total pressure is inconsistent with the sum of individual source contributions",
    )

    rows = []
    symmetry = []
    front_indices = [pair["front_index"] for pair in point_pairs]
    pressure_reference_scale = float(np.max(np.abs(pressure_total[:, front_indices])))
    require(
        np.isfinite(pressure_reference_scale) and pressure_reference_scale > 0.0,
        "Front-side pressure reference scale must be finite and positive",
    )
    for frequency_index, frequency_hz in enumerate(frequencies):
        for pair in point_pairs:
            fi = pair["front_index"]
            ri = pair["rear_index"]
            p_front = complex(pressure_total[frequency_index, fi])
            p_rear = complex(pressure_total[frequency_index, ri])
            local_scale = max(abs(p_front), abs(p_rear), np.finfo(float).tiny)
            anti_residual = abs(p_front + p_rear) / local_scale
            anti_global_scale_residual = abs(p_front + p_rear) / pressure_reference_scale
            magnitude_ratio = abs(p_front) / max(abs(p_rear), np.finfo(float).tiny)
            phase_residual = float(np.angle(p_front / (-p_rear), deg=True)) if abs(p_rear) > 0 else None

            front_source_front = complex(pressure_by_source[frequency_index, fi, 0])
            rear_source_front = complex(pressure_by_source[frequency_index, fi, 1])
            front_source_rear = complex(pressure_by_source[frequency_index, ri, 0])
            rear_source_rear = complex(pressure_by_source[frequency_index, ri, 1])

            row = {
                "frequency_hz": float(frequency_hz),
                "angle_deg_from_positive_z": pair["angle_deg_from_positive_z"],
                "observation_radius_m": float(args.radius),
                "front_x_m": float(observation_points[fi, 0]),
                "front_y_m": float(observation_points[fi, 1]),
                "front_z_m": float(observation_points[fi, 2]),
                "rear_x_m": float(observation_points[ri, 0]),
                "rear_y_m": float(observation_points[ri, 1]),
                "rear_z_m": float(observation_points[ri, 2]),
                "front_pressure_real_pa": p_front.real,
                "front_pressure_imag_pa": p_front.imag,
                "rear_pressure_real_pa": p_rear.real,
                "rear_pressure_imag_pa": p_rear.imag,
                "front_face_source_at_front_real_pa": front_source_front.real,
                "front_face_source_at_front_imag_pa": front_source_front.imag,
                "rear_face_source_at_front_real_pa": rear_source_front.real,
                "rear_face_source_at_front_imag_pa": rear_source_front.imag,
                "front_face_source_at_rear_real_pa": front_source_rear.real,
                "front_face_source_at_rear_imag_pa": front_source_rear.imag,
                "rear_face_source_at_rear_real_pa": rear_source_rear.real,
                "rear_face_source_at_rear_imag_pa": rear_source_rear.imag,
                "front_rear_antisymmetry_relative_residual": float(anti_residual),
                "front_rear_antisymmetry_global_scale_residual": float(anti_global_scale_residual),
                "front_to_rear_magnitude_ratio": float(magnitude_ratio),
                "phase_residual_from_180_deg": phase_residual,
            }
            rows.append(row)
            symmetry.append({
                "frequency_hz": float(frequency_hz),
                "angle_deg_from_positive_z": pair["angle_deg_from_positive_z"],
                "front_pressure_pa": complex_pair(p_front),
                "rear_pressure_pa": complex_pair(p_rear),
                "front_face_contribution_at_front_pa": complex_pair(front_source_front),
                "rear_face_contribution_at_front_pa": complex_pair(rear_source_front),
                "front_face_contribution_at_rear_pa": complex_pair(front_source_rear),
                "rear_face_contribution_at_rear_pa": complex_pair(rear_source_rear),
                "antisymmetry_relative_residual": float(anti_residual),
                "antisymmetry_global_scale_residual": float(anti_global_scale_residual),
                "front_to_rear_magnitude_ratio": float(magnitude_ratio),
                "phase_residual_from_180_deg": phase_residual,
            })

    args.output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = args.output_dir / "complex-pressure-symmetry.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    mesh_grid = study.grid_init
    actual_group_ids, actual_group_counts = np.unique(
        np.asarray(mesh_grid.domain_indices, dtype=int), return_counts=True
    )
    actual_group_ids = [int(value) for value in actual_group_ids]
    require(actual_group_ids == sorted(EXPECTED_GROUPS), f"Unexpected imported physical groups: {actual_group_ids}")
    require(
        int(mesh_grid.elements.shape[1]) == int(mesh_audit["triangle_count"]),
        "Geometry audit and imported BEM mesh triangle counts differ",
    )
    result = {
        "case": "OB-1 two-sided finite-baffle pressure-field diagnostic",
        "status": "BEM solve executed; GMRES status and callback residuals captured; finite complex pressure and source summation checked; symmetry diagnostics reported without a pass threshold",
        "convention": {
            "time_dependence": "exp(+j omega t)",
            "outgoing_wave": "exp(-j k r)",
            "global_diaphragm_velocity_direction": GLOBAL_MOTION.tolist(),
            "global_diaphragm_velocity_m_s": complex_pair(VELOCITY_M_S),
            "front_surface_normal_projection": 1.0,
            "rear_surface_normal_projection": -1.0,
            "ElectroAcouPy_internal_source_coefficients": internal_source_coefficients,
            "physical_interpretation": (
                "One diaphragm translates in global +Z. The two face normals are "
                "opposite; the wrapper's internal source coefficients include its "
                "additional leading minus sign. The resulting pressure field, not "
                "the algebraic coefficients alone, is used for the symmetry diagnostic."
            ),
        },
        "geometry": {
            "baffle_width_m": float(geometry["baffle_width_m"]),
            "baffle_height_m": float(geometry["baffle_height_m"]),
            "plate_thickness_m": thickness,
            "midplane_z_m": midplane_z,
            "diaphragm_centre_m": [centre_x, centre_y],
            "source_model": "area-equivalent flush circular piston in a finite rigid rectangular plate",
            "limitations": [
                "No cone contour, surround, rim, clearance gap or leakage",
                "No floor, room, slot, cavity, H-frame or crossover",
                "Plate thickness and mesh target remain fixture parameters, not design selections",
            ],
        },
        "mesh": {
            "file": mesh_path.name,
            "format": "Gmsh MSH 2.2 ASCII",
            "triangle_count": int(mesh_grid.elements.shape[1]),
            "sha256": hashlib.sha256(mesh_path.read_bytes()).hexdigest(),
            "target_size_m": float(mesh_audit["target_size_m"]),
            "physical_group_ids": actual_group_ids,
            "physical_group_triangle_counts": {
                str(int(tag)): int(count) for tag, count in zip(actual_group_ids, actual_group_counts)
            },
            "expected_physical_group_ids": sorted(EXPECTED_GROUPS),
        },
        "solver": {
            "name": "ElectroAcouPy lower-level BEM",
            "electroacPy_version": electroacpy_version,
            "bempp_cl_version": bempp_version,
            "python_version": platform.python_version(),
            "domain": "exterior",
            "method": "gmres",
            "tolerance": float(args.tolerance),
            "gmres_source_solve_diagnostics": gmres_diagnostics,
            "frequency_hz": float(frequencies[0]) if len(frequencies) == 1 else None,
            "frequencies_hz": frequencies.tolist(),
            "sound_speed_m_s": C0,
            "density_kg_m3": RHO0,
        },
        "evaluation": {
            "observation_radius_m": float(args.radius),
            "polar_angles_deg_from_positive_z": POLAR_ANGLES_DEG.tolist(),
            "observation_points_m": observation_points.tolist(),
            "pressure_reference_scale_pa": pressure_reference_scale,
            "maximum_relative_source_summation_error": max_relative_summation_error,
            "front_rear_symmetry_diagnostics": symmetry,
            "maximum_antisymmetry_relative_residual": float(max(x["antisymmetry_relative_residual"] for x in symmetry)),
            "maximum_antisymmetry_global_scale_residual": float(max(x["antisymmetry_global_scale_residual"] for x in symmetry)),
        },
        "interpretation_boundary": (
            "This is a prescribed-velocity pressure solve at one or more frequencies and a finite set of "
            "complex field samples. Front/rear antisymmetry is a diagnostic implied "
            "by reflection symmetry of the idealised geometry and source. No "
            "acceptance threshold has been adopted, and this is not a converged "
            "dipole polar, mesh-refinement study, edge-diffraction validation, "
            "Alpha-15A electromechanical model or loudspeaker design result."
        ),
    }
    (args.output_dir / "pressure-field-results.json").write_text(
        json.dumps(result, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"ElectroAcouPy {electroacpy_version}; Bempp {bempp_version}")
    print(f"Mesh: {mesh_grid.elements.shape[1]} triangles")
    print(f"Frequencies: {frequencies[0]:.3f}–{frequencies[-1]:.3f} Hz ({len(frequencies)} samples); GMRES tolerance: {args.tolerance:g}")
    for index, diagnostic in enumerate(gmres_diagnostics):
        print("  source {}: GMRES info={}, iterations={}, final callback residual={}".format(
            index,
            diagnostic["info"],
            diagnostic["iteration_count"],
            diagnostic["final_callback_residual"],
        ))
    print("Freq (Hz) | Angle | |p(front)| Pa | |p(rear)| Pa | anti-symmetry residual")
    for row in rows:
        print(
            f"{row['frequency_hz']:8.2f} | {row['angle_deg_from_positive_z']:5.1f} | "
            f"{abs(complex(row['front_pressure_real_pa'], row['front_pressure_imag_pa'])):13.6e} | "
            f"{abs(complex(row['rear_pressure_real_pa'], row['rear_pressure_imag_pa'])):13.6e} | "
            f"{row['front_rear_antisymmetry_relative_residual']:22.6e}"
        )
    print(f"Maximum relative source summation error: {max_relative_summation_error:.3e}")
    print("Pressure solve and finite-output checks completed; symmetry remains diagnostic.")
    print(f"Results written to {args.output_dir}")
    require(
        len(gmres_diagnostics) == 2 * len(frequencies),
        f"Expected {2 * len(frequencies)} GMRES source solves, captured {len(gmres_diagnostics)}",
    )
    require(
        all(item["info"] == 0 for item in gmres_diagnostics),
        f"At least one GMRES source solve did not report convergence: {gmres_diagnostics}",
    )


if __name__ == "__main__":
    main()
