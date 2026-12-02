#!/usr/bin/env python3
"""Compare OB-1 complex front-side pressure for two controlled geometries.

The comparison uses one global reference-pressure scale over the shared
frequency/angle domain. It reports field differences without an acceptance
threshold; mesh and solver numerical variation must be established separately.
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
    diagnostics = result["solver"]["gmres_source_solve_diagnostics"]
    expected = 2 * len(result["solver"]["frequencies_hz"])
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
    parser.add_argument("--reference-dir", type=Path, required=True)
    parser.add_argument("--comparison-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    reference = load_result(args.reference_dir)
    comparison = load_result(args.comparison_dir)

    controlled = (
        (("solver", "frequencies_hz"), "frequency grid"),
        (("solver", "domain"), "BEM domain"),
        (("solver", "method"), "solver method"),
        (("solver", "tolerance"), "requested solver tolerance"),
        (("solver", "sound_speed_m_s"), "sound speed"),
        (("solver", "density_kg_m3"), "density"),
        (("solver", "electroacPy_version"), "ElectroAcouPy version"),
        (("solver", "bempp_cl_version"), "Bempp version"),
        (("mesh", "target_size_m"), "target mesh size"),
        (("mesh", "physical_group_ids"), "physical group IDs"),
        (("geometry", "baffle_width_m"), "baffle width"),
        (("geometry", "plate_thickness_m"), "plate thickness"),
        (("geometry", "diaphragm_centre_m"), "diaphragm centre"),
        (("geometry", "source_model"), "source model"),
        (("evaluation", "observation_radius_m"), "observation radius"),
        (("evaluation", "polar_angles_deg_from_positive_z"), "observation angles"),
        (("evaluation", "observation_points_m"), "observation points"),
        (("convention", "global_diaphragm_velocity_direction"), "source direction"),
        (("convention", "global_diaphragm_velocity_m_s"), "source velocity"),
    )
    for (section, key), label in controlled:
        require(
            reference[section][key] == comparison[section][key],
            f"Controlled condition differs ({label}): "
            f"{reference[section][key]} vs {comparison[section][key]}",
        )

    reference_height = float(reference["geometry"]["baffle_height_m"])
    comparison_height = float(comparison["geometry"]["baffle_height_m"])
    require(
        not np.isclose(reference_height, comparison_height, rtol=0.0, atol=1e-12),
        "The two geometry audits report the same baffle height",
    )

    reference_pairs = reference["evaluation"]["front_rear_symmetry_diagnostics"]
    comparison_pairs = comparison["evaluation"]["front_rear_symmetry_diagnostics"]
    require(len(reference_pairs) == len(comparison_pairs), "Frequency/angle sample counts differ")

    reference_pressure = {}
    comparison_pressure = {}
    for result, target in ((reference, reference_pressure), (comparison, comparison_pressure)):
        for row in result["evaluation"]["front_rear_symmetry_diagnostics"]:
            key = (float(row["frequency_hz"]), float(row["angle_deg_from_positive_z"]))
            require(key not in target, f"Duplicate frequency/angle sample: {key}")
            target[key] = as_complex(row["front_pressure_pa"])

    require(reference_pressure.keys() == comparison_pressure.keys(), "Frequency/angle sample coordinates differ")
    reference_scale = max(abs(value) for value in reference_pressure.values())
    require(np.isfinite(reference_scale) and reference_scale > 0.0, "Invalid reference pressure scale")

    rows = []
    per_frequency: dict[float, list[float]] = {}
    per_angle: dict[float, list[float]] = {}
    for frequency_hz, angle_deg in sorted(reference_pressure):
        p0 = reference_pressure[(frequency_hz, angle_deg)]
        p1 = comparison_pressure[(frequency_hz, angle_deg)]
        difference = p1 - p0
        normalized = abs(difference) / reference_scale
        phase_difference = float(np.angle(p1 / p0, deg=True)) if abs(p0) > 0 else None
        magnitude_difference = abs(p1) - abs(p0)
        rows.append({
            "frequency_hz": frequency_hz,
            "angle_deg_from_positive_z": angle_deg,
            "reference_front_pressure_pa": {"real": p0.real, "imag": p0.imag},
            "comparison_front_pressure_pa": {"real": p1.real, "imag": p1.imag},
            "complex_difference_pa": {"real": difference.real, "imag": difference.imag},
            "absolute_complex_difference_pa": float(abs(difference)),
            "global_reference_normalized_complex_difference": float(normalized),
            "magnitude_difference_pa": float(magnitude_difference),
            "phase_difference_deg": phase_difference,
        })
        per_frequency.setdefault(frequency_hz, []).append(float(normalized))
        per_angle.setdefault(angle_deg, []).append(float(normalized))

    maximum = max(rows, key=lambda row: row["global_reference_normalized_complex_difference"])
    result = {
        "case": "OB-1 controlled baffle-height geometry comparison",
        "status": "complex front-side field difference reported; no numerical acceptance threshold applied",
        "geometries": {
            "reference_baffle_height_m": reference_height,
            "comparison_baffle_height_m": comparison_height,
            "reference_baffle_width_m": reference["geometry"]["baffle_width_m"],
            "comparison_baffle_width_m": comparison["geometry"]["baffle_width_m"],
        },
        "controlled_conditions": {
            "frequencies_hz": reference["solver"]["frequencies_hz"],
            "target_mesh_size_m": reference["mesh"]["target_size_m"],
            "reference_triangle_count": reference["mesh"]["triangle_count"],
            "comparison_triangle_count": comparison["mesh"]["triangle_count"],
            "reference_physical_group_triangle_counts": reference["mesh"]["physical_group_triangle_counts"],
            "comparison_physical_group_triangle_counts": comparison["mesh"]["physical_group_triangle_counts"],
            "observation_radius_m": reference["evaluation"]["observation_radius_m"],
            "angles_deg": reference["evaluation"]["polar_angles_deg_from_positive_z"],
            "source_velocity_m_s": reference["convention"]["global_diaphragm_velocity_m_s"],
            "sound_speed_m_s": reference["solver"]["sound_speed_m_s"],
            "density_kg_m3": reference["solver"]["density_kg_m3"],
        },
        "normalization": {
            "reference_global_maximum_front_pressure_pa": float(reference_scale),
            "definition": "max over frequency and angle of |P_comparison - P_reference| divided by the global maximum |P_reference|",
        },
        "comparison_summary": {
            "maximum_absolute_complex_difference_pa": maximum["absolute_complex_difference_pa"],
            "maximum_global_reference_normalized_complex_difference": maximum["global_reference_normalized_complex_difference"],
            "maximum_difference_location": {
                "frequency_hz": maximum["frequency_hz"],
                "angle_deg_from_positive_z": maximum["angle_deg_from_positive_z"],
            },
            "maximum_normalized_difference_by_frequency": {
                str(frequency): max(values) for frequency, values in sorted(per_frequency.items())
            },
            "maximum_normalized_difference_by_angle": {
                str(angle): max(values) for angle, values in sorted(per_angle.items())
            },
        },
        "symmetry_integrity": {
            "reference_maximum_global_scale_residual": reference["evaluation"]["maximum_antisymmetry_global_scale_residual"],
            "comparison_maximum_global_scale_residual": comparison["evaluation"]["maximum_antisymmetry_global_scale_residual"],
        },
        "per_frequency_angle": rows,
        "interpretation_boundary": (
            "This reports the sampled complex front-side pressure difference between "
            "two geometries under matched source, medium, mesh target, solver and "
            "observation conditions. It does not isolate mesh-resolution or mesh-"
            "construction variation, establish an error bound, satisfy the proposed "
            "3:1 criterion, or demonstrate absolute acoustic accuracy. Numerical "
            "variation must be assessed separately for each geometry."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(
        "Maximum global-reference-normalized complex difference: "
        f"{maximum['global_reference_normalized_complex_difference']:.6e}"
    )
    print(
        "Maximum absolute complex difference: "
        f"{maximum['absolute_complex_difference_pa']:.6e} Pa"
    )
    print(
        "Maximum occurs at "
        f"{maximum['frequency_hz']:.3f} Hz, "
        f"{maximum['angle_deg_from_positive_z']:.1f} degrees"
    )
    print(f"Comparison written to {args.output}")


if __name__ == "__main__":
    main()
