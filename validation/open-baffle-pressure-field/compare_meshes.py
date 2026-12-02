#!/usr/bin/env python3
"""Compare OB-1 complex pressure fields across two mesh resolutions.

Geometry, source, solver settings and observation points must match. The
comparison mesh must be finer than the baseline. Differences are reported
without an acceptance threshold and are not treated as an absolute error.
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


def read_json(path: Path) -> dict:
    require(path.is_file(), f"Required result file not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline-dir", type=Path, default=Path("artifacts/open-baffle-pressure-field"))
    parser.add_argument("--comparison-dir", type=Path, default=Path("artifacts/open-baffle-pressure-field-fine"))
    parser.add_argument("--baseline-geometry-audit", type=Path, default=Path("artifacts/open-baffle-geometry/normal-audit.json"))
    parser.add_argument("--comparison-geometry-audit", type=Path, default=Path("artifacts/open-baffle-geometry-fine/normal-audit.json"))
    parser.add_argument("--output", type=Path, default=Path("artifacts/open-baffle-pressure-field/mesh-comparison.json"))
    parser.add_argument(
        "--comparison-kind",
        choices=("resolution", "triangulation"),
        default="resolution",
        help="resolution requires a finer mesh; triangulation compares fixtures at the same target size",
    )
    args = parser.parse_args()

    baseline = read_json(args.baseline_dir / "pressure-field-results.json")
    comparison = read_json(args.comparison_dir / "pressure-field-results.json")
    baseline_geometry = read_json(args.baseline_geometry_audit)
    comparison_geometry = read_json(args.comparison_geometry_audit)

    for label, audit in (("baseline", baseline_geometry), ("comparison", comparison_geometry)):
        topology = audit["surface_topology_audit"]
        require(topology["closed_two_manifold"], f"{label} mesh is not a closed two-manifold")
        require(topology["consistently_oriented"], f"{label} mesh has inconsistent orientation")
        require(audit["normal_audit"]["groups"]["diaphragm_front"]["mean_global_motion_projection"] > 0.99,
                f"{label} front diaphragm normal convention differs")
        require(audit["normal_audit"]["groups"]["diaphragm_rear"]["mean_global_motion_projection"] < -0.99,
                f"{label} rear diaphragm normal convention differs")

    geometry_fields = (
        "baffle_width_m", "baffle_height_m", "trial_thickness_m",
        "diaphragm_area_m2", "equivalent_piston_radius_m",
        "diaphragm_centre_m", "source_model",
    )
    for key in geometry_fields:
        require(
            baseline_geometry["geometry"][key] == comparison_geometry["geometry"][key],
            f"Geometry differs in {key}: {baseline_geometry['geometry'][key]} vs {comparison_geometry['geometry'][key]}",
        )

    baseline_mesh = baseline_geometry["mesh"]
    comparison_mesh = comparison_geometry["mesh"]
    require(baseline_mesh["format"] == comparison_mesh["format"], "Mesh formats differ")
    require(baseline_mesh["physical_groups"] == comparison_mesh["physical_groups"], "Physical group definitions differ")
    if args.comparison_kind == "resolution":
        require(float(comparison_mesh["target_size_m"]) < float(baseline_mesh["target_size_m"]),
                "Comparison mesh target size must be finer than baseline")
        require(int(comparison_mesh["triangle_count"]) > int(baseline_mesh["triangle_count"]),
                "Comparison mesh has no increase in triangle count")
    else:
        require(float(comparison_mesh["target_size_m"]) == float(baseline_mesh["target_size_m"]),
                "Triangulation comparison requires equal target mesh sizes")

    controlled_fields = (
        ("solver", "frequency_hz"), ("solver", "domain"), ("solver", "method"),
        ("solver", "tolerance"), ("solver", "sound_speed_m_s"),
        ("solver", "density_kg_m3"), ("solver", "electroacPy_version"),
        ("solver", "bempp_cl_version"), ("mesh", "physical_group_ids"),
        ("geometry", "plate_thickness_m"),
        ("geometry", "midplane_z_m"), ("geometry", "diaphragm_centre_m"),
        ("geometry", "source_model"), ("evaluation", "observation_radius_m"),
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

    require(
        set(baseline["mesh"]["physical_group_triangle_counts"]) == set(comparison["mesh"]["physical_group_triangle_counts"]),
        "Physical-group identities differ between mesh resolutions",
    )
    require(
        sum(baseline["mesh"]["physical_group_triangle_counts"].values()) == int(baseline["mesh"]["triangle_count"]),
        "Baseline physical-group triangle counts do not sum to the mesh total",
    )
    require(
        sum(comparison["mesh"]["physical_group_triangle_counts"].values()) == int(comparison["mesh"]["triangle_count"]),
        "Comparison physical-group triangle counts do not sum to the mesh total",
    )
    require(int(baseline["mesh"]["triangle_count"]) == int(baseline_mesh["triangle_count"]),
            "Baseline pressure result and geometry audit triangle counts differ")
    require(int(comparison["mesh"]["triangle_count"]) == int(comparison_mesh["triangle_count"]),
            "Comparison pressure result and geometry audit triangle counts differ")
    baseline_gmres = gmres_status(baseline)
    comparison_gmres = gmres_status(comparison)

    baseline_pairs = baseline["evaluation"]["front_rear_symmetry_diagnostics"]
    comparison_pairs = comparison["evaluation"]["front_rear_symmetry_diagnostics"]
    require(len(baseline_pairs) == len(comparison_pairs), "Mirrored observation pair counts differ")
    rows = []
    all_relative = []
    all_absolute = []
    for base_pair, fine_pair in zip(baseline_pairs, comparison_pairs):
        require(base_pair["angle_deg_from_positive_z"] == fine_pair["angle_deg_from_positive_z"],
                "Angular sample order differs")
        differences = {}
        for field in COMPLEX_FIELDS:
            base_value = as_complex(base_pair[field])
            fine_value = as_complex(fine_pair[field])
            absolute = abs(fine_value - base_value)
            scale = max(abs(base_value), abs(fine_value), np.finfo(float).tiny)
            relative = absolute / scale
            differences[field] = {
                "absolute_difference_pa": float(absolute),
                "relative_difference": float(relative),
            }
            all_absolute.append(float(absolute))
            all_relative.append(float(relative))
        base_anti = float(base_pair["antisymmetry_relative_residual"])
        fine_anti = float(fine_pair["antisymmetry_relative_residual"])
        rows.append({
            "angle_deg_from_positive_z": base_pair["angle_deg_from_positive_z"],
            "complex_field_differences": differences,
            "antisymmetry_residual_baseline": base_anti,
            "antisymmetry_residual_finer_mesh": fine_anti,
            "antisymmetry_residual_absolute_change": abs(fine_anti - base_anti),
        })

    result = {
        "case": (
            "OB-1 finite-baffle mesh-resolution sensitivity comparison"
            if args.comparison_kind == "resolution"
            else "OB-1 front/rear triangulation sensitivity comparison"
        ),
        "comparison_kind": args.comparison_kind,
        "status": "both meshes passed topology and normal audits; both BEM runs reported GMRES convergence; complex field differences reported without a pass threshold",
        "baseline": {
            "target_size_m": float(baseline_mesh["target_size_m"]),
            "triangle_count": int(baseline_mesh["triangle_count"]),
            "gmres_source_solve_diagnostics": baseline_gmres,
        },
        "comparison": {
            "target_size_m": float(comparison_mesh["target_size_m"]),
            "triangle_count": int(comparison_mesh["triangle_count"]),
            "gmres_source_solve_diagnostics": comparison_gmres,
        },
        "controlled_conditions": {
            "frequency_hz": baseline["solver"]["frequency_hz"],
            "solver_tolerance": baseline["solver"]["tolerance"],
            "plate_thickness_m": baseline["geometry"]["plate_thickness_m"],
            "observation_radius_m": baseline["evaluation"]["observation_radius_m"],
            "observation_points_m": baseline["evaluation"]["observation_points_m"],
            "physical_group_ids": baseline["mesh"]["physical_group_ids"],
            "global_velocity_direction": baseline["convention"]["global_diaphragm_velocity_direction"],
            "global_velocity_m_s": baseline["convention"]["global_diaphragm_velocity_m_s"],
        },
        "mesh_topology": {
            "baseline": baseline_geometry["surface_topology_audit"],
            "comparison": comparison_geometry["surface_topology_audit"],
        },
        "comparison_summary": {
            "maximum_absolute_complex_field_difference_pa": float(max(all_absolute)),
            "maximum_relative_complex_field_difference": float(max(all_relative)),
            "maximum_antisymmetry_residual_baseline": float(
                baseline["evaluation"]["maximum_antisymmetry_relative_residual"]
            ),
            "maximum_antisymmetry_residual_finer_mesh": float(
                comparison["evaluation"]["maximum_antisymmetry_relative_residual"]
            ),
            "baseline_source_summation_error": float(
                baseline["evaluation"]["maximum_relative_source_summation_error"]
            ),
            "finer_mesh_source_summation_error": float(
                comparison["evaluation"]["maximum_relative_source_summation_error"]
            ),
        },
        "per_angle": rows,
        "interpretation_boundary": (
            (
                "This comparison isolates one mesh-resolution change while holding "
                "geometry, source, medium, frequency, solver method/tolerance and "
                "observation points fixed. It reports sensitivity of this finite set "
                "of complex samples; it is not an absolute reference, an error bound, "
                "or proof of asymptotic mesh convergence. No numerical difference "
                "threshold has been adopted."
            )
            if args.comparison_kind == "resolution"
            else (
                "This comparison holds nominal geometry, target mesh size, source, "
                "medium, frequency, solver method/tolerance and observation points "
                "fixed while comparing independently generated and paired diaphragm "
                "triangulations. Actual element counts and seam conformity are reported "
                "separately. It measures sensitivity of this finite set of complex "
                "samples; it is not an absolute reference, an error bound, or evidence "
                "that paired triangulation is more accurate or generally required."
            )
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Mesh target: {baseline_mesh['target_size_m']} m -> {comparison_mesh['target_size_m']} m")
    print(f"Triangles: {baseline_mesh['triangle_count']} -> {comparison_mesh['triangle_count']}")
    print(f"Maximum relative complex field difference: {max(all_relative):.6e}")
    print(f"Maximum absolute complex field difference: {max(all_absolute):.6e} Pa")
    print("Both runs reported GMRES convergence (info=0) for both source solves.")
    print(f"Comparison written to {args.output}")


if __name__ == "__main__":
    main()
