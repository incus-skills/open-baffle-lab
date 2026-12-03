#!/usr/bin/env python3
"""Compare OB-1 generalised radiation impedance across a small mesh/tolerance matrix.

The comparison is descriptive. It reports complex impedance changes and the
corresponding change in Im(Zrad)/omega without imposing an acceptance threshold.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def load_result(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("case") != "OB-1 rigid translating area-equivalent piston radiation impedance":
        raise ValueError(f"Unexpected case in {path}")
    return data


def frequency_map(data: dict) -> dict[float, dict]:
    result = {}
    for item in data["frequency_results"]:
        frequency = float(item["frequency_hz"])
        if frequency in result:
            raise ValueError(f"Duplicate frequency {frequency:g} Hz")
        result[frequency] = item
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument(
        "--case",
        action="append",
        required=True,
        metavar="NAME=RESULTS_JSON",
        help="Comparison case; repeat for each mesh/tolerance variant.",
    )
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    baseline_path = args.baseline.resolve()
    baseline = load_result(baseline_path)
    base_frequencies = frequency_map(baseline)
    base_geometry = baseline["geometry"]
    base_medium = baseline["medium"]
    base_rows = {}
    for frequency, item in base_frequencies.items():
        z = item["zrad_n_s_m"]
        impedance = complex(float(z["real"]), float(z["imag"]))
        base_rows[frequency] = impedance

    cases = []
    seen_names = set()
    for specification in args.case:
        if "=" not in specification:
            parser.error(f"Invalid --case {specification!r}; expected NAME=RESULTS_JSON")
        name, raw_path = specification.split("=", 1)
        if not name or name in seen_names or not raw_path:
            parser.error(f"Invalid or duplicate --case name/path: {specification!r}")
        seen_names.add(name)
        path = Path(raw_path).resolve()
        data = load_result(path)
        if data["medium"] != base_medium:
            raise ValueError(f"Medium differs for case {name}")
        if data["convention"] != baseline["convention"]:
            raise ValueError(f"Sign/phasor convention differs for case {name}")
        for key in ("trial_thickness_m", "baffle_width_m", "baffle_height_m",
                    "diaphragm_centre_m", "physical_groups_integrated"):
            if data["geometry"].get(key) != base_geometry.get(key):
                raise ValueError(f"Geometry parameter {key} differs for case {name}")
        if not all(solve["info"] == 0 for solve in data["solver"]["source_solves"]):
            raise ValueError(f"At least one source solve did not converge for case {name}")
        frequencies = frequency_map(data)
        if set(frequencies) != set(base_frequencies):
            raise ValueError(f"Frequency set differs for case {name}")
        cases.append((name, path, data, frequencies))

    rows = []
    summaries = []
    for name, path, data, frequencies in cases:
        per_case = []
        for frequency in sorted(base_frequencies):
            base_z = base_rows[frequency]
            z_data = frequencies[frequency]["zrad_n_s_m"]
            case_z = complex(float(z_data["real"]), float(z_data["imag"]))
            delta = case_z - base_z
            relative_complex = abs(delta) / abs(base_z) * 100.0 if abs(base_z) else None
            base_mass = base_z.imag / (2.0 * 3.141592653589793 * frequency)
            case_mass = case_z.imag / (2.0 * 3.141592653589793 * frequency)
            row = {
                "case": name,
                "frequency_hz": frequency,
                "baseline_real_n_s_m": base_z.real,
                "baseline_imag_n_s_m": base_z.imag,
                "case_real_n_s_m": case_z.real,
                "case_imag_n_s_m": case_z.imag,
                "delta_real_n_s_m": delta.real,
                "delta_imag_n_s_m": delta.imag,
                "relative_complex_difference_percent": relative_complex,
                "baseline_effective_reactive_mass_g": base_mass * 1000.0,
                "case_effective_reactive_mass_g": case_mass * 1000.0,
                "delta_effective_reactive_mass_g": (case_mass - base_mass) * 1000.0,
                "mesh_triangles": data["geometry"]["triangle_count"],
                "solver_tolerance": data["solver"]["tolerance"],
                "source_solve_count": len(data["solver"]["source_solves"]),
                "all_source_solves_converged": all(
                    solve["info"] == 0 for solve in data["solver"]["source_solves"]
                ),
            }
            rows.append(row)
            per_case.append(row)

        summaries.append({
            "case": name,
            "results_file": str(path),
            "mesh_triangles": data["geometry"]["triangle_count"],
            "mesh_sha256": data["geometry"]["mesh_sha256"],
            "solver_tolerance": data["solver"]["tolerance"],
            "source_solve_count": len(data["solver"]["source_solves"]),
            "all_source_solves_converged": all(
                solve["info"] == 0 for solve in data["solver"]["source_solves"]
            ),
            "max_relative_complex_difference_percent": max(
                row["relative_complex_difference_percent"] for row in per_case
            ),
            "max_absolute_real_difference_n_s_m": max(
                abs(row["delta_real_n_s_m"]) for row in per_case
            ),
            "max_absolute_imag_difference_n_s_m": max(
                abs(row["delta_imag_n_s_m"]) for row in per_case
            ),
            "max_absolute_effective_mass_difference_g": max(
                abs(row["delta_effective_reactive_mass_g"]) for row in per_case
            ),
        })

    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = output_dir / "impedance-sensitivity-comparison.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    report = {
        "purpose": "Descriptive OB-1 generalised radiation-impedance mesh/tolerance sensitivity",
        "baseline": {
            "results_file": str(baseline_path),
            "mesh_triangles": base_geometry["triangle_count"],
            "mesh_sha256": base_geometry["mesh_sha256"],
            "solver_tolerance": baseline["solver"]["tolerance"],
            "frequencies_hz": sorted(base_frequencies),
            "source_solve_count": len(baseline["solver"]["source_solves"]),
            "all_source_solves_converged": all(
                solve["info"] == 0 for solve in baseline["solver"]["source_solves"]
            ),
        },
        "cases": summaries,
        "interpretation": [
            "Differences are finite comparisons against the declared baseline, not formal error bounds.",
            "Mesh and solver-tolerance effects are sampled separately; no interaction study is implied.",
            "No acceptance threshold, asymptotic convergence claim or absolute finite-plate accuracy claim is imposed.",
            "The model remains the idealised rigid finite plate and area-equivalent flush piston.",
        ],
    }
    (output_dir / "impedance-sensitivity-summary.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
