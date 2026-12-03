#!/usr/bin/env python3
"""Compare OB-1 full-frequency fields across three mesh target sizes.

All differences use one common scale: the global maximum front pressure from
the reference-height 25 mm mesh. Each geometry is assessed independently.
No numerical threshold or convergence order is imposed.
"""
from __future__ import annotations

import argparse
import cmath
import json
import math
from pathlib import Path


RESOLUTIONS_MM = (25, 20, 16)
EXPECTED_GROUPS = [1, 2, 3, 4, 5]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def as_complex(value: dict[str, float]) -> complex:
    return complex(float(value["real"]), float(value["imag"]))


def load_result(directory: Path) -> tuple[dict, dict]:
    result_path = directory / "pressure" / "pressure-field-results.json"
    audit_path = directory / "geometry" / "normal-audit.json"
    import_path = directory / "import" / "bem-import-audit.json"
    require(result_path.is_file(), f"Pressure result not found: {result_path}")
    require(audit_path.is_file(), f"Geometry audit not found: {audit_path}")
    require(import_path.is_file(), f"BEM import audit not found: {import_path}")
    result = json.loads(result_path.read_text(encoding="utf-8"))
    audit = json.loads(audit_path.read_text(encoding="utf-8"))
    import_audit = json.loads(import_path.read_text(encoding="utf-8"))

    frequencies = result["solver"]["frequencies_hz"]
    diagnostics = result["solver"]["gmres_source_solve_diagnostics"]
    expected = 2 * len(frequencies)
    require(
        len(diagnostics) == expected,
        f"Expected {expected} GMRES source solves in {result_path}, got {len(diagnostics)}",
    )
    require(
        all(int(item["info"]) == 0 for item in diagnostics),
        f"At least one GMRES source solve did not converge in {result_path}",
    )
    require(
        result["mesh"]["physical_group_ids"] == EXPECTED_GROUPS,
        f"Unexpected physical groups in {result_path}",
    )
    require(
        import_audit["mesh"]["triangle_count"] == result["mesh"]["triangle_count"],
        f"BEM import triangle count differs from pressure mesh in {import_path}",
    )
    require(
        import_audit["source_setup"]["source_group_set"] == [3, 4],
        f"Unexpected BEM source group set in {import_path}",
    )
    source_groups = import_audit["source_setup"]["radiating_groups"]
    require(
        len(source_groups) == 2
        and {int(item["physical_group"]) for item in source_groups} == {3, 4}
        and all(item["velocity_space_dof_count"] == item["triangle_count"] for item in source_groups)
        and all(item["wrapper_internal_gridfunction_coefficient_min"] == item["wrapper_internal_gridfunction_coefficient_max"] for item in source_groups)
        and {int(item["physical_group"]): item["wrapper_internal_gridfunction_coefficient_min"] for item in source_groups} == {3: -1.0, 4: 1.0},
        f"BEM source-space or coefficient audit failed in {import_path}",
    )
    topology = audit["surface_topology_audit"]
    require(topology["closed_two_manifold"], f"Mesh is not a closed two-manifold: {audit_path}")
    require(topology["consistently_oriented"], f"Mesh orientation is inconsistent: {audit_path}")
    groups = audit["normal_audit"]["groups"]
    require(
        groups["diaphragm_front"]["mean_global_motion_projection"] > 0.99
        and groups["diaphragm_rear"]["mean_global_motion_projection"] < -0.99,
        f"Diaphragm normal projections are not +1/-1: {audit_path}",
    )
    return result, {"geometry": audit, "import": import_audit}


def index_pressure(result: dict) -> dict[tuple[float, float], complex]:
    indexed = {}
    for row in result["evaluation"]["front_rear_symmetry_diagnostics"]:
        key = (float(row["frequency_hz"]), float(row["angle_deg_from_positive_z"]))
        require(key not in indexed, f"Duplicate frequency/angle sample: {key}")
        indexed[key] = as_complex(row["front_pressure_pa"])
    expected = len(result["solver"]["frequencies_hz"]) * len(
        result["evaluation"]["polar_angles_deg_from_positive_z"]
    )
    require(len(indexed) == expected, f"Expected {expected} unique field samples, got {len(indexed)}")
    return indexed


def controlled_signature(result: dict, include_height: bool = True) -> dict:
    geometry = {
        "baffle_width_m": result["geometry"]["baffle_width_m"],
        "trial_thickness_m": result["geometry"]["plate_thickness_m"],
        "diaphragm_centre_m": result["geometry"]["diaphragm_centre_m"],
        "source_model": result["geometry"]["source_model"],
    }
    if include_height:
        geometry["baffle_height_m"] = result["geometry"]["baffle_height_m"]
    return {
        "geometry": geometry,
        "solver": {
            "name": result["solver"]["name"],
            "domain": result["solver"]["domain"],
            "method": result["solver"]["method"],
            "tolerance": result["solver"]["tolerance"],
            "frequencies_hz": result["solver"]["frequencies_hz"],
            "sound_speed_m_s": result["solver"]["sound_speed_m_s"],
            "density_kg_m3": result["solver"]["density_kg_m3"],
            "electroacPy_version": result["solver"]["electroacPy_version"],
            "bempp_cl_version": result["solver"]["bempp_cl_version"],
        },
        "evaluation": {
            "observation_radius_m": result["evaluation"]["observation_radius_m"],
            "angles_deg": result["evaluation"]["polar_angles_deg_from_positive_z"],
            "observation_points_m": result["evaluation"]["observation_points_m"],
        },
        "convention": {
            "global_diaphragm_velocity_direction": result["convention"]["global_diaphragm_velocity_direction"],
            "global_diaphragm_velocity_m_s": result["convention"]["global_diaphragm_velocity_m_s"],
            "ElectroAcouPy_internal_source_coefficients": result["convention"]["ElectroAcouPy_internal_source_coefficients"],
        },
    }


def compare_pair(
    baseline: dict,
    comparison: dict,
    baseline_pressure: dict[tuple[float, float], complex],
    comparison_pressure: dict[tuple[float, float], complex],
    reference_scale: float,
    baseline_mm: int,
    comparison_mm: int,
) -> dict:
    require(
        controlled_signature(baseline) == controlled_signature(comparison),
        f"Controlled geometry/source/solver/observation conditions differ for {baseline_mm}→{comparison_mm} mm",
    )
    require(
        baseline_pressure.keys() == comparison_pressure.keys(),
        f"Frequency/angle coordinates differ for {baseline_mm}→{comparison_mm} mm",
    )
    rows = []
    per_frequency: dict[float, list[float]] = {}
    per_angle: dict[float, list[float]] = {}
    for frequency_hz, angle_deg in sorted(baseline_pressure):
        p0 = baseline_pressure[(frequency_hz, angle_deg)]
        p1 = comparison_pressure[(frequency_hz, angle_deg)]
        delta = p1 - p0
        absolute = float(abs(delta))
        normalized = absolute / reference_scale
        rows.append({
            "frequency_hz": frequency_hz,
            "angle_deg_from_positive_z": angle_deg,
            "baseline_pressure_pa": {"real": p0.real, "imag": p0.imag},
            "comparison_pressure_pa": {"real": p1.real, "imag": p1.imag},
            "complex_difference_pa": {"real": delta.real, "imag": delta.imag},
            "absolute_complex_difference_pa": absolute,
            "global_reference_normalized_complex_difference": float(normalized),
            "magnitude_difference_pa": float(abs(p1) - abs(p0)),
            "phase_difference_deg": float(math.degrees(cmath.phase(p1 / p0))) if abs(p0) > 0 else None,
        })
        per_frequency.setdefault(frequency_hz, []).append(float(normalized))
        per_angle.setdefault(angle_deg, []).append(float(normalized))
    maximum = max(rows, key=lambda row: row["global_reference_normalized_complex_difference"])
    return {
        "baseline_target_size_mm": baseline_mm,
        "comparison_target_size_mm": comparison_mm,
        "baseline_mesh": {
            "sha256": baseline["mesh"]["sha256"],
            "triangle_count": baseline["mesh"]["triangle_count"],
            "physical_group_triangle_counts": baseline["mesh"]["physical_group_triangle_counts"],
        },
        "comparison_mesh": {
            "sha256": comparison["mesh"]["sha256"],
            "triangle_count": comparison["mesh"]["triangle_count"],
            "physical_group_triangle_counts": comparison["mesh"]["physical_group_triangle_counts"],
        },
        "comparison_summary": {
            "sample_count": len(rows),
            "maximum_absolute_complex_difference_pa": maximum["absolute_complex_difference_pa"],
            "maximum_global_reference_normalized_complex_difference": maximum["global_reference_normalized_complex_difference"],
            "maximum_difference_location": {
                "frequency_hz": maximum["frequency_hz"],
                "angle_deg_from_positive_z": maximum["angle_deg_from_positive_z"],
            },
            "maximum_normalized_difference_by_frequency": {
                str(f): max(values) for f, values in sorted(per_frequency.items())
            },
            "maximum_normalized_difference_by_angle": {
                str(a): max(values) for a, values in sorted(per_angle.items())
            },
        },
        "per_frequency_angle": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    for geometry in ("reference", "reduced"):
        for resolution in RESOLUTIONS_MM:
            parser.add_argument(
                f"--{geometry}-{resolution}-dir",
                type=Path,
                required=True,
                help=f"{geometry} geometry result root at {resolution} mm target size",
            )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    loaded: dict[str, dict[int, tuple[dict, dict]]] = {"reference": {}, "reduced": {}}
    for geometry in loaded:
        for resolution in RESOLUTIONS_MM:
            result, audit = load_result(getattr(args, f"{geometry}_{resolution}_dir"))
            actual_mm = int(round(float(result["mesh"]["target_size_m"]) * 1000.0))
            require(actual_mm == resolution, f"Expected {resolution} mm mesh, got {actual_mm} mm")
            loaded[geometry][resolution] = (result, audit)

    # A single scale makes the two geometries and all resolution pairs comparable.
    reference_25 = loaded["reference"][25][0]
    reference_pressure = index_pressure(reference_25)
    reference_scale = max(abs(value) for value in reference_pressure.values())
    require(math.isfinite(reference_scale) and reference_scale > 0.0, "Invalid reference pressure scale")

    geometry_heights = {}
    results = {}
    for geometry, resolutions in loaded.items():
        heights = {float(resolutions[mm][0]["geometry"]["baffle_height_m"]) for mm in RESOLUTIONS_MM}
        require(len(heights) == 1, f"{geometry} geometry height changed across mesh resolutions")
        geometry_heights[geometry] = heights.pop()

        hashes = [resolutions[mm][0]["mesh"]["sha256"] for mm in RESOLUTIONS_MM]
        require(len(set(hashes)) == len(hashes), f"{geometry} mesh hashes are not distinct across target sizes")
        counts = [resolutions[mm][0]["mesh"]["triangle_count"] for mm in RESOLUTIONS_MM]
        require(len(set(counts)) == len(counts), f"{geometry} triangle counts are not distinct across target sizes")

        geometry_baseline = resolutions[25][0]
        for mm in RESOLUTIONS_MM:
            result = resolutions[mm][0]
            require(
                result["mesh"]["physical_group_ids"] == EXPECTED_GROUPS,
                f"{geometry} {mm} mm result has unexpected physical groups",
            )
            require(
                controlled_signature(geometry_baseline) == controlled_signature(result),
                f"Controlled conditions differ across {geometry} mesh resolutions at {mm} mm",
            )
            require(
                controlled_signature(reference_25, include_height=False)
                == controlled_signature(result, include_height=False),
                f"Source, medium, frequency grid or observation conditions differ for {geometry} {mm} mm",
            )

        pressure = {mm: index_pressure(resolutions[mm][0]) for mm in RESOLUTIONS_MM}
        comparisons = {}
        for baseline_mm, comparison_mm, key in (
            (25, 20, "25_to_20"),
            (20, 16, "20_to_16"),
            (25, 16, "25_to_16"),
        ):
            comparisons[key] = compare_pair(
                resolutions[baseline_mm][0],
                resolutions[comparison_mm][0],
                pressure[baseline_mm],
                pressure[comparison_mm],
                reference_scale,
                baseline_mm,
                comparison_mm,
            )
        results[geometry] = {
            "baffle_height_m": geometry_heights[geometry],
            "meshes": {
                str(mm): {
                    "sha256": resolutions[mm][0]["mesh"]["sha256"],
                    "target_size_m": resolutions[mm][0]["mesh"]["target_size_m"],
                    "triangle_count": resolutions[mm][0]["mesh"]["triangle_count"],
                    "physical_group_triangle_counts": resolutions[mm][0]["mesh"]["physical_group_triangle_counts"],
                    "gmres_source_solve_count": len(resolutions[mm][0]["solver"]["gmres_source_solve_diagnostics"]),
                    "gmres_all_info_zero": all(
                        int(item["info"]) == 0
                        for item in resolutions[mm][0]["solver"]["gmres_source_solve_diagnostics"]
                    ),
                    "topology_audit": resolutions[mm][1]["geometry"]["surface_topology_audit"],
                    "diaphragm_normal_projections": {
                        "front": resolutions[mm][1]["geometry"]["normal_audit"]["groups"]["diaphragm_front"]["mean_global_motion_projection"],
                        "rear": resolutions[mm][1]["geometry"]["normal_audit"]["groups"]["diaphragm_rear"]["mean_global_motion_projection"],
                    },
                    "bem_import_source_groups": resolutions[mm][1]["import"]["source_setup"]["source_group_set"],
                }
                for mm in RESOLUTIONS_MM
            },
            "comparisons": comparisons,
        }

    result = {
        "case": "OB-1 full-frequency mesh-resolution sensitivity",
        "status": "six geometry/resolution sweeps and all source solves passed; complex field differences retained without a numerical threshold",
        "frequency_count": len(reference_25["solver"]["frequencies_hz"]),
        "frequency_grid_hz": reference_25["solver"]["frequencies_hz"],
        "observation_angles_deg": reference_25["evaluation"]["polar_angles_deg_from_positive_z"],
        "normalization": {
            "reference_global_maximum_front_pressure_pa": float(reference_scale),
            "reference_geometry": {
                "baffle_width_m": reference_25["geometry"]["baffle_width_m"],
                "baffle_height_m": reference_25["geometry"]["baffle_height_m"],
            },
            "reference_target_size_mm": 25,
            "reference_mesh_sha256": reference_25["mesh"]["sha256"],
            "definition": "absolute complex front-pressure difference divided by the global maximum |P_front| from the reference-height 25 mm sweep",
        },
        "geometry_fixtures": geometry_heights,
        "resolutions_mm": list(RESOLUTIONS_MM),
        "geometries": results,
        "interpretation_boundary": (
            "These are frequency-dependent mesh-resolution sensitivity observations for "
            "the stated idealised fixtures. Three resolutions do not establish an "
            "asymptotic convergence regime, discretisation-error bound, absolute acoustic "
            "accuracy or finite-edge model validity. Each geometry is assessed separately. "
            "The results do not by themselves isolate geometry effect from mesh "
            "presentation, and no numerical acceptance threshold or 3:1 decision is applied."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Common reference scale: {reference_scale:.9g} Pa")
    for geometry, data in results.items():
        print(f"{geometry} ({data['baffle_height_m']:.5f} m)")
        for key, comparison in data["comparisons"].items():
            summary = comparison["comparison_summary"]
            print(
                f"  {key}: max normalized={summary['maximum_global_reference_normalized_complex_difference']:.6e}, "
                f"max absolute={summary['maximum_absolute_complex_difference_pa']:.6e} Pa, "
                f"at {summary['maximum_difference_location']}"
            )
    print(f"Comparison written to {args.output}")


if __name__ == "__main__":
    main()
