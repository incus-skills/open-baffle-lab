#!/usr/bin/env python3
"""Import the OB-1 MSH fixture into the pinned ElectroAcouPy BEM wrapper.

This is an API/source-convention audit only. It instantiates the BEM model and
inspects imported physical groups and source spaces, but deliberately does not
call solve() or calculate acoustic pressure.
"""
from __future__ import annotations

import argparse
import importlib.metadata
import json
from collections import Counter
from pathlib import Path

import numpy as np
import bempp_cl.api as bempp
from electroacPy.acousticSim.bem import bem

EXPECTED_GROUPS = {
    1: ("front_baffle", 1596),
    2: ("rear_baffle", 1596),
    3: ("diaphragm_front", 348),
    4: ("diaphragm_rear", 348),
    5: ("perimeter", 480),
}
FRONT_GROUP = 3
REAR_GROUP = 4
GLOBAL_MOTION = np.array([0.0, 0.0, 1.0])
FREQUENCY_HZ = np.array([200.0])
VELOCITY_M_S = 1.0 + 0.0j


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mesh",
        type=Path,
        default=Path("artifacts/open-baffle-geometry/ob-1-reference-fixture.msh"),
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("artifacts/open-baffle-bem-import"),
    )
    args = parser.parse_args()

    mesh_path = args.mesh.resolve()
    require(mesh_path.is_file(), f"Mesh does not exist: {mesh_path}")
    package_version = importlib.metadata.version("electroacPy")
    require(
        package_version == "2025.7.1",
        f"Expected electroacPy 2025.7.1, found {package_version}",
    )

    # Independently import through Bempp before constructing ElectroAcouPy.
    grid = bempp.import_grid(str(mesh_path))
    domain_indices = np.asarray(grid.domain_indices, dtype=int)
    normals = np.asarray(grid.normals, dtype=float)
    elements = np.asarray(grid.elements, dtype=int)
    require(elements.ndim == 2 and elements.shape[0] == 3, "Unexpected triangle array shape")
    require(domain_indices.shape == (elements.shape[1],), "Domain indices do not align with elements")
    require(normals.shape == (elements.shape[1], 3), "Imported normal array has unexpected shape")

    imported_counts = Counter(int(tag) for tag in domain_indices)
    expected_counts = {tag: count for tag, (_, count) in EXPECTED_GROUPS.items()}
    require(
        dict(imported_counts) == expected_counts,
        f"Imported physical-group counts differ: {dict(imported_counts)}",
    )

    imported_normal_audit = {}
    for tag, (name, _) in EXPECTED_GROUPS.items():
        selected = normals[domain_indices == tag]
        projection = selected @ GLOBAL_MOTION
        imported_normal_audit[name] = {
            "triangle_count": int(len(selected)),
            "global_z_projection_min": float(np.min(projection)),
            "global_z_projection_max": float(np.max(projection)),
            "global_z_projection_mean": float(np.mean(projection)),
        }

    require(
        imported_normal_audit["diaphragm_front"]["global_z_projection_min"] > 0.99,
        "Bempp import changed or contradicted the front diaphragm normal orientation",
    )
    require(
        imported_normal_audit["diaphragm_rear"]["global_z_projection_max"] < -0.99,
        "Bempp import changed or contradicted the rear diaphragm normal orientation",
    )

    # The only prescribed-velocity groups are the two faces of one diaphragm.
    # The same global +Z direction is supplied for both; ElectroAcouPy computes
    # each group's triangle-wise projection onto its imported surface normals.
    velocity = np.array([VELOCITY_M_S], dtype=complex)
    study = bem(
        str(mesh_path),
        [FRONT_GROUP, REAR_GROUP],
        [velocity.copy(), velocity.copy()],
        FREQUENCY_HZ,
        domain="exterior",
        direction=[GLOBAL_MOTION.tolist(), GLOBAL_MOTION.tolist()],
    )

    require(study.isComputed is False, "BEM unexpectedly solved during construction")
    require(study.grid_init.elements.shape[1] == elements.shape[1], "ElectroAcouPy grid element count changed")
    require(
        np.array_equal(np.asarray(study.grid_init.domain_indices, dtype=int), domain_indices),
        "ElectroAcouPy grid import changed physical-group domain indices",
    )
    require(len(study.spaceU_freq) == 2, "Expected exactly two radiating source spaces")

    source_spaces = []
    for index, tag in enumerate((FRONT_GROUP, REAR_GROUP)):
        name, expected_count = EXPECTED_GROUPS[tag]
        space = study.spaceU_freq[index]
        support = np.asarray(space.support_elements, dtype=int)
        support_tags = np.asarray(study.grid_init.domain_indices, dtype=int)[support]
        require(len(support) == expected_count, f"{name} source space has {len(support)} elements")
        require(np.all(support_tags == tag), f"{name} source space includes elements from another group")

        correction = np.asarray(study.correctionCoefficients[index], dtype=float)
        expected_projection = (
            np.asarray(study.grid_init.normals, dtype=float)[support] @ GLOBAL_MOTION
        )
        require(
            correction.shape == expected_projection.shape,
            f"{name} correction coefficient shape does not match its source elements",
        )
        require(
            np.allclose(correction, expected_projection, rtol=0.0, atol=1e-12),
            f"{name} correction coefficients do not match the imported normal projections",
        )

        expected_sign = 1.0 if tag == FRONT_GROUP else -1.0
        require(
            np.all(expected_sign * correction > 0.99),
            f"{name} does not have the expected global-motion projection sign",
        )

        dof = int(study.dof[index])
        prescribed = np.asarray(study.coeff_radSurf[0, index, :dof], dtype=complex)
        require(
            np.allclose(prescribed, VELOCITY_M_S, rtol=0.0, atol=1e-12),
            f"{name} prescribed velocity coefficients differ from the 1 m/s input",
        )

        # The wrapper applies an additional leading minus sign when creating
        # its internal Bempp GridFunction. Record this implementation detail
        # without treating that algebraic sign alone as a physical phase result.
        internal_coefficients = -prescribed * correction
        source_spaces.append({
            "physical_group": tag,
            "name": name,
            "triangle_count": int(len(support)),
            "velocity_space_dof_count": dof,
            "input_velocity_m_s": [float(VELOCITY_M_S.real), float(VELOCITY_M_S.imag)],
            "direction_correction_min": float(np.min(correction)),
            "direction_correction_max": float(np.max(correction)),
            "direction_correction_mean": float(np.mean(correction)),
            "wrapper_internal_gridfunction_coefficient_min": float(np.min(internal_coefficients.real)),
            "wrapper_internal_gridfunction_coefficient_max": float(np.max(internal_coefficients.real)),
        })

    # The full imported surface remains the pressure boundary space. Only the
    # diaphragm groups are selected as radiators; stationary baffle/perimeter
    # groups therefore receive no prescribed non-zero source velocity here.
    stationary_tags = {1, 2, 5}
    source_tags = set()
    for space in study.spaceU_freq:
        source_tags.update(
            int(tag)
            for tag in np.unique(
                np.asarray(study.grid_init.domain_indices, dtype=int)[
                    np.asarray(space.support_elements, dtype=int)
                ]
            )
        )
    require(source_tags == {FRONT_GROUP, REAR_GROUP}, f"Unexpected radiating groups: {source_tags}")
    require(stationary_tags.isdisjoint(source_tags), "A stationary surface was assigned as a radiator")

    result = {
        "case": "OB-1 ElectroAcouPy import and source-convention audit",
        "status": "import and source-space inspection passed; no BEM solve performed",
        "package": {
            "electroacPy": package_version,
            "bempp_cl": importlib.metadata.version("bempp-cl"),
        },
        "mesh": {
            "file": mesh_path.name,
            "format": "Gmsh MSH 2.2 ASCII",
            "triangle_count": int(elements.shape[1]),
            "imported_physical_group_triangle_counts": {
                str(tag): int(imported_counts[tag]) for tag in sorted(imported_counts)
            },
        },
        "bempp_imported_normal_audit": imported_normal_audit,
        "source_setup": {
            "frequency_hz": FREQUENCY_HZ.tolist(),
            "global_motion_vector": GLOBAL_MOTION.tolist(),
            "radiating_groups": source_spaces,
            "stationary_groups": {
                str(tag): EXPECTED_GROUPS[tag][0] for tag in sorted(stationary_tags)
            },
            "stationary_group_velocity_interpretation": (
                "These groups remain in the full pressure boundary mesh but are not "
                "selected as radiatingElement groups; this setup assigns them no "
                "non-zero prescribed source velocity."
            ),
            "pressure_space_grid_element_count": int(study.grid_sim.elements.shape[1]),
            "pressure_space_dof_count": int(study.spaceP.grid_dof_count),
            "source_group_set": sorted(source_tags),
        },
        "interpretation_boundary": (
            "This confirms MSH import, physical-group identity, imported normal "
            "orientation and ElectroAcouPy's direction-projection/source-space "
            "construction for the pinned package. The BEM solve was not called. "
            "No pressure, dipole polar, phase-coherence, edge-diffraction or "
            "acoustic-validation result is claimed."
        ),
    }

    args.output_dir.mkdir(parents=True, exist_ok=True)
    output_path = args.output_dir / "bem-import-audit.json"
    output_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"ElectroAcouPy {package_version}; imported {elements.shape[1]} triangles")
    print("Imported physical groups:", dict(imported_counts))
    print("Global +Z direction corrections:")
    for row in source_spaces:
        print(
            f"  {row['name']}: "
            f"{row['direction_correction_min']:+.6f} .. "
            f"{row['direction_correction_max']:+.6f}"
        )
    print("Stationary surfaces remain in the full boundary mesh and outside the source spaces.")
    print("Import/source-convention audit passed; no BEM solve performed.")


if __name__ == "__main__":
    main()
