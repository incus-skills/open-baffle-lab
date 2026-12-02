#!/usr/bin/env python3
"""Compare OB-1 complex pressure fields from two GMRES tolerances.

The geometry, mesh, source convention, frequency and observation points must
match. Differences are reported without imposing a numerical acceptance
threshold; GMRES convergence status is checked independently.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

COMPLEX_FIELDS = (
    "front_pressure_pa",
    "rear_pressure_pa",
    "front_face_contribution_at_front_pa",
    "rear_face_contribution_at_front_pa",
    "front_face_contribution_at_rear_pa",
    "rear_face_contribution_at_rear_pa",
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def as_complex(value: dict[str, float]) -> complex:
    return complex(float(value["real"]), float(value["imag"]))


def gmres_status(result: dict) -> list[dict]:
    diagnostics = result["solver"]["gmres_source_solve_diagnostics"]
    require(len(diagnostics) == 2, f"Expected two source-solve diagnostics, got {len(diagnostics)}")
    require(
        all(int(item["info"]) == 0 for item in diagnostics),
        f"At least one GMRES solve did not report convergence: {diagnostics}",
    )
    return diagnostics


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--baseline-dir",
        type=Path,
        default=Path("artifacts/open-baffle-pressure-field"),
    )
    parser.add_argument(
        "--comparison-dir",
        type=Path,
        default=Path("artifacts/open-baffle-pressure-field-tol-1e-6"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("artifacts/open-baffle-pressure-field/tolerance-comparison.json"),
    )
    args = parser.parse_args()

    baseline_path = args.baseline_dir / "pressure-field-results.json"
    comparison_path = args.comparison_dir / "pressure-field-results.json"
    require(baseline_path.is_file(), f"Baseline results not found: {baseline_path}")
    require(comparison_path.is_file(), f"Comparison results not found: {comparison_path}")

    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
    comparison = json.loads(comparison_path.read_text(encoding="utf-8"))

    controlled_fields = (
        ("solver", "frequency_hz"),
        ("solver", "domain"),
        ("solver", "method"),
        ("solver", "sound_speed_m_s"),
        ("solver", "density_kg_m3"),
        ("solver", "electroacPy_version"),
        ("solver", "bempp_cl_version"),
        ("mesh", "triangle_count"),
        ("mesh", "physical_group_ids"),
        ("geometry", "baffle_width_m"),
        ("geometry", "baffle_height_m"),
        ("geometry", "plate_thickness_m"),
        ("geometry", "midplane_z_m"),
        ("geometry", "diaphragm_centre_m"),
        ("geometry", "source_model"),
        ("evaluation", "observation_radius_m"),
        ("evaluation", "polar_angles_deg_from_positive_z"),
        ("evaluation", "observation_points_m"),
        ("convention", "global_diaphragm_velocity_direction"),
        ("convention", "global_diaphragm_velocity_m_s"),
        ("convention", "ElectroAcouPy_internal_source_coefficients"),
    )
    for section, key in controlled_fields:
        require(
            baseline[section][key] == comparison[section][key],
            f"Runs differ in {section}.{key}: {baseline[section][key]} vs {comparison[section][key]}",
        )

    baseline_tol = float(baseline["solver"]["tolerance"])
    comparison_tol = float(comparison["solver"]["tolerance"])
    require(comparison_tol < baseline_tol, "Comparison tolerance must be tighter than baseline")

    baseline_gmres = gmres_status(baseline)
    comparison_gmres = gmres_status(comparison)
    base_pairs = baseline["evaluation"]["front_rear_symmetry_diagnostics"]
    comparison_pairs = comparison["evaluation"]["front_rear_symmetry_diagnostics"]
    require(len(base_pairs) == len(comparison_pairs), "Mirrored pair counts differ")

    rows = []
    all_relative = []
    all_absolute = []
    for base_pair, tight_pair in zip(base_pairs, comparison_pairs):
        require(
            base_pair["angle_deg_from_positive_z"] == tight_pair["angle_deg_from_positive_z"],
            "Angular sample order differs",
        )
        field_differences = {}
        for field in COMPLEX_FIELDS:
            base_value = as_complex(base_pair[field])
            tight_value = as_complex(tight_pair[field])
            absolute = abs(tight_value - base_value)
            scale = max(abs(base_value), abs(tight_value), np.finfo(float).tiny)
            relative = absolute / scale
            field_differences[field] = {
                "absolute_difference_pa": float(absolute),
                "relative_difference": float(relative),
            }
            all_absolute.append(float(absolute))
            all_relative.append(float(relative))

        anti_base = float(base_pair["antisymmetry_relative_residual"])
        anti_tight = float(tight_pair["antisymmetry_relative_residual"])
        rows.append({
            "angle_deg_from_positive_z": base_pair["angle_deg_from_positive_z"],
            "complex_field_differences": field_differences,
            "antisymmetry_residual_baseline": anti_base,
            "antisymmetry_residual_tighter_tolerance": anti_tight,
            "antisymmetry_residual_absolute_change": abs(anti_tight - anti_base),
        })

    result = {
        "case": "OB-1 GMRES tolerance sensitivity comparison",
        "status": "both runs reported GMRES convergence; complex field differences reported without a pass threshold",
        "baseline": {
            "tolerance": baseline_tol,
            "gmres_source_solve_diagnostics": baseline_gmres,
        },
        "comparison": {
            "tolerance": comparison_tol,
            "gmres_source_solve_diagnostics": comparison_gmres,
        },
        "controlled_conditions": {
            "frequency_hz": baseline["solver"]["frequency_hz"],
            "mesh_triangle_count": baseline["mesh"]["triangle_count"],
            "physical_group_ids": baseline["mesh"]["physical_group_ids"],
            "plate_thickness_m": baseline["geometry"]["plate_thickness_m"],
            "observation_radius_m": baseline["evaluation"]["observation_radius_m"],
            "observation_points_m": baseline["evaluation"]["observation_points_m"],
            "global_velocity_direction": baseline["convention"]["global_diaphragm_velocity_direction"],
            "global_velocity_m_s": baseline["convention"]["global_diaphragm_velocity_m_s"],
        },
        "comparison_summary": {
            "maximum_absolute_complex_field_difference_pa": float(max(all_absolute)),
            "maximum_relative_complex_field_difference": float(max(all_relative)),
            "maximum_antisymmetry_residual_baseline": float(
                baseline["evaluation"]["maximum_antisymmetry_relative_residual"]
            ),
            "maximum_antisymmetry_residual_tighter_tolerance": float(
                comparison["evaluation"]["maximum_antisymmetry_relative_residual"]
            ),
            "baseline_source_summation_error": float(baseline["evaluation"]["maximum_relative_source_summation_error"]),
            "tighter_tolerance_source_summation_error": float(comparison["evaluation"]["maximum_relative_source_summation_error"]),
        },
        "per_angle": rows,
        "interpretation_boundary": (
            "This comparison isolates the effect of tightening the requested GMRES "
            "relative tolerance on one fixed mesh, frequency, source and observation "
            "set. GMRES info=0 is required for both source solves in both runs. "
            "The reported callback residual is retained as a package diagnostic; "
            "no absolute acoustic accuracy or mesh convergence is established, "
            "and no numerical field-difference threshold has been adopted."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    print(f"GMRES tolerance: {baseline_tol:g} -> {comparison_tol:g}")
    print(
        "Maximum relative complex field difference: "
        f"{result['comparison_summary']['maximum_relative_complex_field_difference']:.6e}"
    )
    print(
        "Maximum absolute complex field difference: "
        f"{result['comparison_summary']['maximum_absolute_complex_field_difference_pa']:.6e} Pa"
    )
    print("Both runs reported GMRES convergence (info=0) for both source solves.")
    print(f"Comparison written to {args.output}")


if __name__ == "__main__":
    main()
