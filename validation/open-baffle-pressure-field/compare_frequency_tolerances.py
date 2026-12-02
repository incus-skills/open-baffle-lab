#!/usr/bin/env python3
"""Compare OB-1 full complex pressure sweeps at two GMRES tolerances.

Each pair must use the identical mesh, geometry, frequency grid, source and
observation coordinates. The primary field difference is normalised by the
baseline's global maximum front pressure over the complete frequency/angle
domain, matching the geometry-comparison scale. No acceptance threshold is
imposed.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def as_complex(value: dict[str, float]) -> complex:
    return complex(float(value["real"]), float(value["imag"]))


def load_result(directory: Path) -> dict:
    path = directory / "pressure-field-results.json"
    require(path.is_file(), f"Pressure result not found: {path}")
    result = json.loads(path.read_text(encoding="utf-8"))
    frequencies = result["solver"]["frequencies_hz"]
    diagnostics = result["solver"]["gmres_source_solve_diagnostics"]
    expected = 2 * len(frequencies)
    require(
        len(diagnostics) == expected,
        f"Expected {expected} GMRES source-solve diagnostics in {path}, got {len(diagnostics)}",
    )
    require(
        all(int(item["info"]) == 0 for item in diagnostics),
        f"At least one GMRES source solve did not report convergence in {path}",
    )
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline-dir", type=Path, required=True)
    parser.add_argument("--comparison-dir", type=Path, required=True)
    parser.add_argument(
        "--normalization-reference-dir",
        type=Path,
        help="Optional common reference pressure sweep used to set the global normalization scale",
    )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    baseline = load_result(args.baseline_dir)
    tighter = load_result(args.comparison_dir)

    controlled = (
        (("solver", "frequencies_hz"), "frequency grid"),
        (("solver", "domain"), "BEM domain"),
        (("solver", "method"), "solver method"),
        (("solver", "sound_speed_m_s"), "sound speed"),
        (("solver", "density_kg_m3"), "density"),
        (("solver", "electroacPy_version"), "ElectroAcouPy version"),
        (("solver", "bempp_cl_version"), "Bempp version"),
        (("mesh", "sha256"), "mesh content hash"),
        (("mesh", "triangle_count"), "mesh triangle count"),
        (("mesh", "physical_group_ids"), "physical group IDs"),
        (("mesh", "physical_group_triangle_counts"), "physical group triangle counts"),
        (("geometry", "baffle_width_m"), "baffle width"),
        (("geometry", "baffle_height_m"), "baffle height"),
        (("geometry", "plate_thickness_m"), "plate thickness"),
        (("geometry", "midplane_z_m"), "plate mid-plane"),
        (("geometry", "diaphragm_centre_m"), "diaphragm centre"),
        (("geometry", "source_model"), "source model"),
        (("evaluation", "observation_radius_m"), "observation radius"),
        (("evaluation", "polar_angles_deg_from_positive_z"), "observation angles"),
        (("evaluation", "observation_points_m"), "observation coordinates"),
        (("convention", "global_diaphragm_velocity_direction"), "source direction"),
        (("convention", "global_diaphragm_velocity_m_s"), "source velocity"),
        (("convention", "ElectroAcouPy_internal_source_coefficients"), "internal source coefficients"),
    )
    for (section, key), label in controlled:
        require(
            baseline[section][key] == tighter[section][key],
            f"Controlled condition differs ({label}): "
            f"{baseline[section][key]} vs {tighter[section][key]}",
        )

    baseline_tol = float(baseline["solver"]["tolerance"])
    tighter_tol = float(tighter["solver"]["tolerance"])
    require(tighter_tol < baseline_tol, "Comparison tolerance must be tighter than baseline")

    baseline_rows = baseline["evaluation"]["front_rear_symmetry_diagnostics"]
    tighter_rows = tighter["evaluation"]["front_rear_symmetry_diagnostics"]
    require(len(baseline_rows) == len(tighter_rows), "Frequency/angle sample counts differ")

    def index_rows(rows: list[dict], label: str) -> dict[tuple[float, float], dict]:
        indexed = {}
        for row in rows:
            key = (float(row["frequency_hz"]), float(row["angle_deg_from_positive_z"]))
            require(key not in indexed, f"Duplicate {label} frequency/angle sample: {key}")
            indexed[key] = row
        return indexed

    base = index_rows(baseline_rows, "baseline")
    tight = index_rows(tighter_rows, "tighter-tolerance")
    require(base.keys() == tight.keys(), "Frequency/angle sample coordinates differ")

    normalization_reference = (
        load_result(args.normalization_reference_dir)
        if args.normalization_reference_dir is not None
        else baseline
    )
    if args.normalization_reference_dir is not None:
        require(
            normalization_reference["solver"]["frequencies_hz"] == baseline["solver"]["frequencies_hz"],
            "Normalization reference frequency grid differs",
        )
        require(
            normalization_reference["evaluation"]["observation_points_m"] == baseline["evaluation"]["observation_points_m"],
            "Normalization reference observation coordinates differ",
        )
        require(
            normalization_reference["evaluation"]["polar_angles_deg_from_positive_z"]
            == baseline["evaluation"]["polar_angles_deg_from_positive_z"],
            "Normalization reference observation angles differ",
        )
        for section, key, label in (
            ("solver", "sound_speed_m_s", "sound speed"),
            ("solver", "density_kg_m3", "density"),
            ("convention", "global_diaphragm_velocity_direction", "source direction"),
            ("convention", "global_diaphragm_velocity_m_s", "source velocity"),
        ):
            require(
                normalization_reference[section][key] == baseline[section][key],
                f"Normalization reference {label} differs",
            )

    normalization_rows = normalization_reference["evaluation"]["front_rear_symmetry_diagnostics"]
    reference_scale = max(abs(as_complex(row["front_pressure_pa"])) for row in normalization_rows)
    require(np.isfinite(reference_scale) and reference_scale > 0.0, "Invalid global reference pressure scale")

    complex_fields = (
        "front_pressure_pa",
        "rear_pressure_pa",
        "front_face_contribution_at_front_pa",
        "rear_face_contribution_at_front_pa",
        "front_face_contribution_at_rear_pa",
        "rear_face_contribution_at_rear_pa",
    )
    rows = []
    primary_by_frequency: dict[float, list[float]] = {}
    primary_by_angle: dict[float, list[float]] = {}
    all_field_absolute = []
    all_field_global = []
    for frequency_hz, angle_deg in sorted(base):
        b = base[(frequency_hz, angle_deg)]
        t = tight[(frequency_hz, angle_deg)]
        differences = {}
        for field in complex_fields:
            b_value = as_complex(b[field])
            t_value = as_complex(t[field])
            delta = t_value - b_value
            absolute = abs(delta)
            global_normalized = absolute / reference_scale
            local_relative = absolute / max(abs(b_value), abs(t_value), np.finfo(float).tiny)
            differences[field] = {
                "baseline_pa": {"real": b_value.real, "imag": b_value.imag},
                "tighter_tolerance_pa": {"real": t_value.real, "imag": t_value.imag},
                "difference_pa": {"real": delta.real, "imag": delta.imag},
                "absolute_difference_pa": float(absolute),
                "global_reference_normalized_difference": float(global_normalized),
                "local_relative_difference": float(local_relative),
            }
            all_field_absolute.append(float(absolute))
            all_field_global.append(float(global_normalized))

        primary = differences["front_pressure_pa"]
        primary_norm = primary["global_reference_normalized_difference"]
        primary_by_frequency.setdefault(frequency_hz, []).append(primary_norm)
        primary_by_angle.setdefault(angle_deg, []).append(primary_norm)
        rows.append({
            "frequency_hz": frequency_hz,
            "angle_deg_from_positive_z": angle_deg,
            "complex_field_differences": differences,
            "antisymmetry_relative_residual_baseline": float(b["antisymmetry_relative_residual"]),
            "antisymmetry_relative_residual_tighter_tolerance": float(t["antisymmetry_relative_residual"]),
            "antisymmetry_global_scale_residual_baseline": float(b["antisymmetry_global_scale_residual"]),
            "antisymmetry_global_scale_residual_tighter_tolerance": float(t["antisymmetry_global_scale_residual"]),
        })

    maximum = max(rows, key=lambda row: row["complex_field_differences"]["front_pressure_pa"]["global_reference_normalized_difference"])
    summary_by_frequency = {str(f): max(v) for f, v in sorted(primary_by_frequency.items())}
    summary_by_angle = {str(a): max(v) for a, v in sorted(primary_by_angle.items())}
    result = {
        "case": "OB-1 frequency-domain GMRES tolerance sensitivity comparison",
        "status": "both runs reported GMRES info=0 for every source solve; complex field differences retained without a pass threshold",
        "geometry": {
            "baffle_width_m": baseline["geometry"]["baffle_width_m"],
            "baffle_height_m": baseline["geometry"]["baffle_height_m"],
        },
        "solver": {
            "baseline_tolerance": baseline_tol,
            "tighter_tolerance": tighter_tol,
            "baseline_gmres_source_solve_diagnostics": baseline["solver"]["gmres_source_solve_diagnostics"],
            "tighter_gmres_source_solve_diagnostics": tighter["solver"]["gmres_source_solve_diagnostics"],
            "frequency_count": len(baseline["solver"]["frequencies_hz"]),
            "source_solve_count_per_run": len(baseline["solver"]["gmres_source_solve_diagnostics"]),
        },
        "controlled_conditions": {
            "mesh_sha256": baseline["mesh"]["sha256"],
            "mesh_triangle_count": baseline["mesh"]["triangle_count"],
            "physical_group_triangle_counts": baseline["mesh"]["physical_group_triangle_counts"],
            "frequencies_hz": baseline["solver"]["frequencies_hz"],
            "observation_radius_m": baseline["evaluation"]["observation_radius_m"],
            "angles_deg": baseline["evaluation"]["polar_angles_deg_from_positive_z"],
            "observation_points_m": baseline["evaluation"]["observation_points_m"],
            "source_velocity_m_s": baseline["convention"]["global_diaphragm_velocity_m_s"],
            "sound_speed_m_s": baseline["solver"]["sound_speed_m_s"],
            "density_kg_m3": baseline["solver"]["density_kg_m3"],
        },
        "normalization": {
            "reference_global_maximum_front_pressure_pa": float(reference_scale),
            "reference_geometry": {
                "baffle_width_m": normalization_reference["geometry"]["baffle_width_m"],
                "baffle_height_m": normalization_reference["geometry"]["baffle_height_m"],
            },
            "reference_mesh_sha256": normalization_reference["mesh"]["sha256"],
            "definition": "absolute complex pressure difference divided by the common reference geometry's global maximum |P_front| over all sampled frequencies and angles",
            "primary_quantity": "total complex front-side pressure",
        },
        "comparison_summary": {
            "maximum_absolute_complex_difference_across_all_reported_fields_pa": float(max(all_field_absolute)),
            "maximum_global_reference_normalized_difference_across_all_reported_fields": float(max(all_field_global)),
            "maximum_front_pressure_absolute_difference_pa": maximum["complex_field_differences"]["front_pressure_pa"]["absolute_difference_pa"],
            "maximum_front_pressure_global_reference_normalized_difference": maximum["complex_field_differences"]["front_pressure_pa"]["global_reference_normalized_difference"],
            "maximum_front_pressure_difference_location": {
                "frequency_hz": maximum["frequency_hz"],
                "angle_deg_from_positive_z": maximum["angle_deg_from_positive_z"],
            },
            "maximum_front_pressure_normalized_difference_by_frequency": summary_by_frequency,
            "maximum_front_pressure_normalized_difference_by_angle": summary_by_angle,
            "baseline_maximum_antisymmetry_global_scale_residual": baseline["evaluation"]["maximum_antisymmetry_global_scale_residual"],
            "tighter_maximum_antisymmetry_global_scale_residual": tighter["evaluation"]["maximum_antisymmetry_global_scale_residual"],
            "baseline_source_summation_relative_error": baseline["evaluation"]["maximum_relative_source_summation_error"],
            "tighter_source_summation_relative_error": tighter["evaluation"]["maximum_relative_source_summation_error"],
        },
        "per_frequency_angle": rows,
        "interpretation_boundary": (
            "This comparison isolates requested GMRES tolerance sensitivity on one "
            "identical mesh, geometry, source, medium and frequency/observation grid. "
            "The global reference normalisation matches the geometry comparison's "
            "primary scale. It does not establish mesh convergence, a discretisation "
            "error bound, absolute acoustic accuracy or a numerical acceptance "
            "threshold. Each geometry must be assessed independently."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"GMRES tolerance: {baseline_tol:g} -> {tighter_tol:g}")
    print(
        "Maximum global-reference-normalized front-field difference: "
        f"{result['comparison_summary']['maximum_front_pressure_global_reference_normalized_difference']:.6e}"
    )
    print(
        "Maximum absolute front-field difference: "
        f"{result['comparison_summary']['maximum_front_pressure_absolute_difference_pa']:.6e} Pa"
    )
    print(
        "Maximum occurs at "
        f"{maximum['frequency_hz']:.3f} Hz, {maximum['angle_deg_from_positive_z']:.1f} degrees"
    )
    print("All source solves in both runs reported GMRES info=0.")
    print(f"Comparison written to {args.output}")


if __name__ == "__main__":
    main()
