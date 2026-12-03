#!/usr/bin/env python3
"""Compare independent and paired OB-1 diaphragm meshes over frequency.

The comparison is within each fixed geometry at one common target mesh size.
All differences use the global maximum front pressure from the reference-
height independent mesh as a shared normalisation scale.
"""
from __future__ import annotations

import argparse
import cmath
import hashlib
import json
import math
from pathlib import Path


COMPLEX_FIELDS = (
    "front_pressure_pa",
    "rear_pressure_pa",
    "front_face_contribution_at_front_pa",
    "rear_face_contribution_at_front_pa",
    "front_face_contribution_at_rear_pa",
    "rear_face_contribution_at_rear_pa",
)
EXPECTED_GROUPS = [1, 2, 3, 4, 5]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def as_complex(value: dict[str, float]) -> complex:
    return complex(float(value["real"]), float(value["imag"]))


def load_run(directory: Path) -> tuple[dict, dict, dict, dict]:
    result_path = directory / "pressure" / "pressure-field-results.json"
    geometry_path = directory / "geometry" / "normal-audit.json"
    import_path = directory / "import" / "bem-import-audit.json"
    correspondence_path = directory / "geometry" / "front-rear-correspondence.json"
    for path in (result_path, geometry_path, import_path, correspondence_path):
        require(path.is_file(), f"Required evidence file not found: {path}")
    result = json.loads(result_path.read_text(encoding="utf-8"))
    geometry = json.loads(geometry_path.read_text(encoding="utf-8"))
    imported = json.loads(import_path.read_text(encoding="utf-8"))
    correspondence = json.loads(correspondence_path.read_text(encoding="utf-8"))

    diagnostics = result["solver"]["gmres_source_solve_diagnostics"]
    expected_solves = 2 * len(result["solver"]["frequencies_hz"])
    require(len(diagnostics) == expected_solves,
            f"Expected {expected_solves} GMRES solves, got {len(diagnostics)} in {result_path}")
    require(all(int(item["info"]) == 0 for item in diagnostics),
            f"At least one GMRES solve did not converge in {result_path}")
    require(result["mesh"]["physical_group_ids"] == EXPECTED_GROUPS,
            f"Unexpected physical group IDs in {result_path}")

    topology = geometry["surface_topology_audit"]
    require(topology["closed_two_manifold"], f"Mesh is not closed: {geometry_path}")
    require(topology["consistently_oriented"], f"Mesh orientation is inconsistent: {geometry_path}")
    normals = geometry["normal_audit"]["groups"]
    require(normals["diaphragm_front"]["mean_global_motion_projection"] > 0.99
            and normals["diaphragm_rear"]["mean_global_motion_projection"] < -0.99,
            f"Diaphragm normal projections are not +1/-1: {geometry_path}")

    require(imported["mesh"]["triangle_count"] == result["mesh"]["triangle_count"],
            f"BEM import mesh count differs from pressure result: {import_path}")
    require(imported["source_setup"]["source_group_set"] == [3, 4],
            f"Unexpected BEM radiating source groups: {import_path}")
    radiating = imported["source_setup"]["radiating_groups"]
    require(len(radiating) == 2
            and {int(item["physical_group"]) for item in radiating} == {3, 4}
            and all(item["velocity_space_dof_count"] == item["triangle_count"] for item in radiating)
            and {int(item["physical_group"]): item["wrapper_internal_gridfunction_coefficient_min"]
                 for item in radiating} == {3: -1.0, 4: 1.0}
            and all(item["wrapper_internal_gridfunction_coefficient_min"]
                    == item["wrapper_internal_gridfunction_coefficient_max"] for item in radiating),
            f"BEM source-space/coefficient audit failed: {import_path}")

    mode = geometry["geometry"]["diaphragm_mesh_mode"]
    require(mode in ("independently generated front/rear surfaces", "paired copied planar surface"),
            f"Unknown diaphragm mesh mode {mode!r} in {geometry_path}")
    require(result["geometry"]["source_model"] == "area-equivalent flush circular piston in a finite rigid rectangular plate",
            f"Unexpected acoustic source model in {result_path}")
    require(result["mesh"]["sha256"] == hashlib.sha256(
        (directory / "geometry" / geometry["mesh"]["file"]).read_bytes()
    ).hexdigest(), f"Mesh SHA-256 does not match file bytes: {result_path}")
    return result, geometry, imported, correspondence


def indexed_rows(result: dict) -> dict[tuple[float, float], dict]:
    rows = {}
    for row in result["evaluation"]["front_rear_symmetry_diagnostics"]:
        key = (float(row["frequency_hz"]), float(row["angle_deg_from_positive_z"]))
        require(key not in rows, f"Duplicate frequency/angle sample {key}")
        rows[key] = row
    expected = len(result["solver"]["frequencies_hz"]) * len(
        result["evaluation"]["polar_angles_deg_from_positive_z"])
    require(len(rows) == expected, f"Expected {expected} frequency/angle samples, got {len(rows)}")
    return rows


def signature(result: dict) -> dict:
    return {
        "geometry": {
            "baffle_width_m": result["geometry"]["baffle_width_m"],
            "baffle_height_m": result["geometry"]["baffle_height_m"],
            "plate_thickness_m": result["geometry"]["plate_thickness_m"],
            "midplane_z_m": result["geometry"]["midplane_z_m"],
            "diaphragm_centre_m": result["geometry"]["diaphragm_centre_m"],
            "source_model": result["geometry"]["source_model"],
        },
        "solver": {
            "name": result["solver"]["name"],
            "electroacPy_version": result["solver"]["electroacPy_version"],
            "bempp_cl_version": result["solver"]["bempp_cl_version"],
            "domain": result["solver"]["domain"],
            "method": result["solver"]["method"],
            "tolerance": result["solver"]["tolerance"],
            "frequencies_hz": result["solver"]["frequencies_hz"],
            "sound_speed_m_s": result["solver"]["sound_speed_m_s"],
            "density_kg_m3": result["solver"]["density_kg_m3"],
        },
        "evaluation": {
            "observation_radius_m": result["evaluation"]["observation_radius_m"],
            "angles": result["evaluation"]["polar_angles_deg_from_positive_z"],
            "observation_points_m": result["evaluation"]["observation_points_m"],
        },
        "convention": {
            "global_diaphragm_velocity_direction": result["convention"]["global_diaphragm_velocity_direction"],
            "global_diaphragm_velocity_m_s": result["convention"]["global_diaphragm_velocity_m_s"],
            "ElectroAcouPy_internal_source_coefficients": result["convention"]["ElectroAcouPy_internal_source_coefficients"],
        },
        "physical_group_ids": result["mesh"]["physical_group_ids"],
    }


def compare_pair(independent: tuple, paired: tuple, reference_scale: float, geometry_label: str) -> dict:
    base, base_geometry, base_import, base_corr = independent
    other, other_geometry, other_import, other_corr = paired
    require(signature(base) == signature(other),
            f"Controlled geometry/source/solver/observation conditions differ for {geometry_label}")
    require(float(base["mesh"]["target_size_m"]) == float(other["mesh"]["target_size_m"]),
            f"Target mesh sizes differ for {geometry_label}")
    require(base["mesh"]["sha256"] != other["mesh"]["sha256"],
            f"Mesh hashes are identical; no construction perturbation for {geometry_label}")
    require(base_geometry["geometry"]["diaphragm_mesh_mode"] == "independently generated front/rear surfaces",
            f"Expected independent baseline for {geometry_label}")
    require(other_geometry["geometry"]["diaphragm_mesh_mode"] == "paired copied planar surface",
            f"Expected paired comparison mesh for {geometry_label}")
    corr = other_corr["correspondence"]
    require(corr["triangle_sets_identical"] and corr["vertex_sets_identical"] and corr["edge_sets_identical"],
            f"Paired mesh does not have exact front/rear correspondence for {geometry_label}: {corr}")

    base_rows = indexed_rows(base)
    paired_rows = indexed_rows(other)
    require(base_rows.keys() == paired_rows.keys(),
            f"Frequency/angle coordinates differ for {geometry_label}")

    rows = []
    per_frequency: dict[float, dict[str, list[float]]] = {}
    per_angle: dict[float, dict[str, list[float]]] = {}
    maxima = {field: 0.0 for field in COMPLEX_FIELDS}
    absolute_maxima = {field: 0.0 for field in COMPLEX_FIELDS}
    for frequency, angle in sorted(base_rows):
        b = base_rows[(frequency, angle)]
        p = paired_rows[(frequency, angle)]
        fields = {}
        for field in COMPLEX_FIELDS:
            bval, pval = as_complex(b[field]), as_complex(p[field])
            delta = pval - bval
            absolute = abs(delta)
            normalized = absolute / reference_scale
            maxima[field] = max(maxima[field], normalized)
            absolute_maxima[field] = max(absolute_maxima[field], absolute)
            fields[field] = {
                "independent_pa": {"real": bval.real, "imag": bval.imag},
                "paired_pa": {"real": pval.real, "imag": pval.imag},
                "complex_difference_pa": {"real": delta.real, "imag": delta.imag},
                "absolute_complex_difference_pa": float(absolute),
                "global_reference_normalized_complex_difference": float(normalized),
                "magnitude_difference_pa": float(abs(pval) - abs(bval)),
                "phase_difference_deg": float(math.degrees(cmath.phase(pval / bval))) if abs(bval) > 0 else None,
            }
            per_frequency.setdefault(frequency, {}).setdefault(field, []).append(float(normalized))
            per_angle.setdefault(angle, {}).setdefault(field, []).append(float(normalized))
        rows.append({
            "frequency_hz": frequency,
            "angle_deg_from_positive_z": angle,
            "fields": fields,
            "antisymmetry_global_scale_residual_independent": b["antisymmetry_global_scale_residual"],
            "antisymmetry_global_scale_residual_paired": p["antisymmetry_global_scale_residual"],
        })

    return {
        "geometry": geometry_label,
        "height_m": base["geometry"]["baffle_height_m"],
        "target_size_m": base["mesh"]["target_size_m"],
        "independent_mesh": {
            "sha256": base["mesh"]["sha256"],
            "triangle_count": base["mesh"]["triangle_count"],
            "physical_group_triangle_counts": base["mesh"]["physical_group_triangle_counts"],
            "gmres_source_solve_count": len(base["solver"]["gmres_source_solve_diagnostics"]),
            "gmres_iteration_range": [
                min(x["iteration_count"] for x in base["solver"]["gmres_source_solve_diagnostics"]),
                max(x["iteration_count"] for x in base["solver"]["gmres_source_solve_diagnostics"]),
            ],
            "topology_audit": base_geometry["surface_topology_audit"],
            "front_rear_correspondence": base_corr["correspondence"],
            "source_setup": base_import["source_setup"],
        },
        "paired_mesh": {
            "sha256": other["mesh"]["sha256"],
            "triangle_count": other["mesh"]["triangle_count"],
            "physical_group_triangle_counts": other["mesh"]["physical_group_triangle_counts"],
            "gmres_source_solve_count": len(other["solver"]["gmres_source_solve_diagnostics"]),
            "gmres_iteration_range": [
                min(x["iteration_count"] for x in other["solver"]["gmres_source_solve_diagnostics"]),
                max(x["iteration_count"] for x in other["solver"]["gmres_source_solve_diagnostics"]),
            ],
            "topology_audit": other_geometry["surface_topology_audit"],
            "front_rear_correspondence": other_corr["correspondence"],
            "source_setup": other_import["source_setup"],
        },
        "comparison_summary": {
            "sample_count": len(rows),
            "maximum_global_reference_normalized_complex_difference_by_field": maxima,
            "maximum_absolute_complex_difference_pa_by_field": absolute_maxima,
            "maximum_global_reference_normalized_front_pressure_difference": maxima["front_pressure_pa"],
            "maximum_absolute_front_pressure_difference_pa": absolute_maxima["front_pressure_pa"],
            "maximum_front_pressure_difference_location": {
                "frequency_hz": max(
                    rows,
                    key=lambda row: row["fields"]["front_pressure_pa"]["global_reference_normalized_complex_difference"],
                )["frequency_hz"],
                "angle_deg_from_positive_z": max(
                    rows,
                    key=lambda row: row["fields"]["front_pressure_pa"]["global_reference_normalized_complex_difference"],
                )["angle_deg_from_positive_z"],
            },
            "maximum_normalized_front_pressure_difference_by_frequency": {
                str(f): max(values["front_pressure_pa"]) for f, values in sorted(per_frequency.items())
            },
            "maximum_normalized_front_pressure_difference_by_angle": {
                str(a): max(values["front_pressure_pa"]) for a, values in sorted(per_angle.items())
            },
        },
        "per_frequency_angle": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    for geometry in ("reference", "reduced"):
        for mode in ("independent", "paired"):
            parser.add_argument(f"--{geometry}-{mode}-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    loaded = {}
    for geometry in ("reference", "reduced"):
        for mode in ("independent", "paired"):
            loaded[(geometry, mode)] = load_run(getattr(args, f"{geometry}_{mode}_dir"))

    reference_independent = loaded[("reference", "independent")][0]
    reference_rows = indexed_rows(reference_independent)
    reference_scale = max(abs(as_complex(row["front_pressure_pa"])) for row in reference_rows.values())
    require(math.isfinite(reference_scale) and reference_scale > 0.0, "Invalid common reference pressure scale")

    comparisons = {
        geometry: compare_pair(
            loaded[(geometry, "independent")],
            loaded[(geometry, "paired")],
            reference_scale,
            geometry,
        )
        for geometry in ("reference", "reduced")
    }
    output = {
        "case": "OB-1 full-frequency mesh-construction sensitivity",
        "status": "four geometry/construction sweeps and all source solves passed; complex field differences retained without a numerical threshold",
        "frequency_count": len(reference_independent["solver"]["frequencies_hz"]),
        "frequency_grid_hz": reference_independent["solver"]["frequencies_hz"],
        "observation_angles_deg": reference_independent["evaluation"]["polar_angles_deg_from_positive_z"],
        "normalization": {
            "reference_global_maximum_front_pressure_pa": reference_scale,
            "reference_geometry_height_m": reference_independent["geometry"]["baffle_height_m"],
            "reference_mesh_target_size_m": reference_independent["mesh"]["target_size_m"],
            "reference_mesh_sha256": reference_independent["mesh"]["sha256"],
            "definition": "absolute complex-field difference divided by the global maximum |P_front| from the reference-height independent mesh",
        },
        "comparisons": comparisons,
        "interpretation_boundary": (
            "This compares independent and paired diaphragm triangulation for two fixed "
            "idealised geometries at one target mesh size. It measures sensitivity to "
            "this mesh-construction choice, not which construction is more accurate or "
            "generally preferable. It is not an absolute error bound or a complete "
            "numerical-uncertainty estimate. No numerical threshold or design choice "
            "is applied."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(f"Common reference scale: {reference_scale:.9g} Pa")
    for geometry, result in comparisons.items():
        summary = result["comparison_summary"]
        print(
            f"{geometry}: maximum front-pressure difference "
            f"{summary['maximum_global_reference_normalized_front_pressure_difference']:.6e} "
            f"({summary['maximum_absolute_front_pressure_difference_pa']:.6e} Pa)"
        )
    print(f"Comparison written to {args.output}")


if __name__ == "__main__":
    main()
