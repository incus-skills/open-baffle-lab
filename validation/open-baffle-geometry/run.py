#!/usr/bin/env python3
"""Generate the OB-1 finite-baffle mesh fixture and audit source-face normals.

This stage deliberately stops before a BEM solve. The trial plate thickness and
the aperture-wall closure are geometry/API fixtures, not construction decisions
or a claim that the diaphragm/edge representation is acoustically adequate.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import gmsh
import meshio
import numpy as np

WIDTH_M = 20.0 * 0.0254
HEIGHT_M = 38.0 * 0.0254
DIAPHRAGM_AREA_M2 = 856.0e-4
DIAPHRAGM_RADIUS_M = math.sqrt(DIAPHRAGM_AREA_M2 / math.pi)
DIAPHRAGM_X_M = WIDTH_M / 2.0
DIAPHRAGM_Y_M = 10.0 * 0.0254
TRIAL_THICKNESS_M = 0.018
TRIAL_MESH_SIZE_M = 0.025
GLOBAL_MOTION = np.array([0.0, 0.0, 1.0])

GROUPS = {
    "front_baffle": 1,
    "rear_baffle": 2,
    "diaphragm_front": 3,
    "diaphragm_rear": 4,
    "perimeter": 5,
}


def classify_surfaces(thickness: float) -> dict[str, list[int]]:
    """Classify fragmented OCC faces into stable physical surface groups."""
    grouped = {name: [] for name in GROUPS}
    # OCC bounding boxes include geometric tolerances on both sides of an
    # exactly planar face. Use a tolerance comfortably above that expansion.
    tol = max(1e-5, thickness * 1e-4)
    diaphragm_area = DIAPHRAGM_AREA_M2
    for _, tag in gmsh.model.getEntities(2):
        bounds = gmsh.model.getBoundingBox(2, tag)
        xmin, ymin, zmin, xmax, ymax, zmax = bounds
        cx, cy, cz = gmsh.model.occ.getCenterOfMass(2, tag)
        radial = math.hypot(cx - DIAPHRAGM_X_M, cy - DIAPHRAGM_Y_M)
        planar = abs(zmax - zmin) <= tol
        face_area = gmsh.model.occ.getMass(2, tag)
        is_diaphragm_sized = face_area <= diaphragm_area * 1.01

        if planar and abs(cz - thickness) <= tol:
            name = "diaphragm_front" if is_diaphragm_sized else "front_baffle"
        elif planar and abs(cz) <= tol:
            name = "diaphragm_rear" if is_diaphragm_sized else "rear_baffle"
        else:
            # The cylindrical aperture wall closes the cut-out in this first
            # mesh/API fixture. It is not asserted to be the final diaphragm
            # rim or an acoustically correct representation of the cone edge.
            # The cylindrical cut wall is an internal piston/baffle interface,
            # not an exposed surface of the idealised flush-piston assembly.
            # Leave it ungrouped so it is excluded from the physical-group MSH
            # export used by BEM. Only the outer plate perimeter is exposed.
            name = "perimeter" if radial >= DIAPHRAGM_RADIUS_M * 1.5 else None
        if name is not None:
            grouped[name].append(tag)

    missing = [name for name, tags in grouped.items() if not tags]
    if missing:
        diagnostics = []
        for _, tag in gmsh.model.getEntities(2):
            bounds = gmsh.model.getBoundingBox(2, tag)
            area = gmsh.model.occ.getMass(2, tag)
            diagnostics.append({
                "tag": tag,
                "bounds": [round(value, 9) for value in bounds],
                "area_m2": area,
            })
        raise RuntimeError(
            f"Could not identify expected surface groups: {missing}; "
            f"surface diagnostics: {diagnostics}"
        )
    return grouped


def generate_mesh(mesh_path: Path, thickness: float, mesh_size: float, paired_diaphragm_mesh: bool = False, height: float = HEIGHT_M) -> dict:
    gmsh.initialize()
    try:
        gmsh.option.setNumber("General.Terminal", 0)
        gmsh.option.setNumber("Mesh.MshFileVersion", 2.2)
        gmsh.option.setNumber("Mesh.Binary", 0)
        gmsh.option.setNumber("Mesh.MeshSizeMin", mesh_size)
        gmsh.option.setNumber("Mesh.MeshSizeMax", mesh_size)
        gmsh.option.setNumber("Mesh.Algorithm", 6)
        gmsh.model.add("ob-1-finite-baffle-normal-audit")

        occ = gmsh.model.occ
        plate = occ.addBox(0.0, 0.0, 0.0, WIDTH_M, height, thickness)
        aperture = occ.addCylinder(
            DIAPHRAGM_X_M, DIAPHRAGM_Y_M, 0.0,
            0.0, 0.0, thickness, DIAPHRAGM_RADIUS_M,
        )
        cut, _ = occ.cut([(3, plate)], [(3, aperture)], removeObject=True, removeTool=True)
        occ.synchronize()
        plate_surfaces = gmsh.model.getBoundary(cut, oriented=False, recursive=False)
        plate_surface_tags = [tag for dim, tag in plate_surfaces if dim == 2]

        # Add the two planar diaphragm faces as separate surfaces. The rear
        # face is rotated so its normal points out of the rear half-space.
        front_disk = occ.addDisk(
            DIAPHRAGM_X_M, DIAPHRAGM_Y_M, thickness,
            DIAPHRAGM_RADIUS_M, DIAPHRAGM_RADIUS_M,
        )
        if paired_diaphragm_mesh:
            # Copy the front CAD surface and translate it without changing its
            # in-plane parameterisation. The rear mesh can then be generated
            # from the same planar triangulation; its element winding is
            # reversed after meshing to recover the outward -Z orientation.
            rear_disk = occ.copy([(2, front_disk)])[0][1]
            occ.translate([(2, rear_disk)], 0.0, 0.0, -thickness)
        else:
            rear_disk = occ.addDisk(
                DIAPHRAGM_X_M, DIAPHRAGM_Y_M, 0.0,
                DIAPHRAGM_RADIUS_M, DIAPHRAGM_RADIUS_M,
            )
            occ.rotate([(2, rear_disk)], DIAPHRAGM_X_M, DIAPHRAGM_Y_M, 0.0, 1.0, 0.0, 0.0, math.pi)

        # Fragment the coplanar faces at the circular boundary so the
        # diaphragm and stationary baffle retain distinct physical groups.
        occ.fragment(
            [(2, tag) for tag in plate_surface_tags],
            [(2, front_disk), (2, rear_disk)],
            removeObject=True,
            removeTool=True,
        )
        occ.synchronize()

        grouped = classify_surfaces(thickness)
        for name, physical_tag in GROUPS.items():
            gmsh.model.addPhysicalGroup(2, grouped[name], physical_tag)
            gmsh.model.setPhysicalName(2, physical_tag, name)

        gmsh.model.mesh.generate(2)
        if paired_diaphragm_mesh:
            rear_elements = []
            for surface_tag in grouped["diaphragm_rear"]:
                element_types, element_tags, _ = gmsh.model.mesh.getElements(2, surface_tag)
                for element_type, tags in zip(element_types, element_tags):
                    if element_type == 2:
                        rear_elements.extend(int(tag) for tag in tags)
            if not rear_elements:
                raise RuntimeError("Paired diaphragm fixture produced no rear linear triangles")
            gmsh.model.mesh.reverseElements(rear_elements)
        # OCC fragmentation leaves coincident but separately numbered nodes
        # along the diaphragm/baffle seams. Weld those nodes so the exported
        # physical surfaces form one conformal boundary mesh.
        gmsh.model.mesh.removeDuplicateNodes()
        gmsh.write(str(mesh_path))
        surface_counts = {name: len(tags) for name, tags in grouped.items()}
    finally:
        gmsh.finalize()

    mesh = meshio.read(mesh_path)
    triangles = mesh.cells_dict.get("triangle")
    physical = mesh.cell_data_dict.get("gmsh:physical", {}).get("triangle")
    if triangles is None or physical is None or len(triangles) != len(physical):
        raise RuntimeError("MSH readback did not expose aligned triangle and physical-tag arrays")
    return {
        "triangle_count": int(len(triangles)),
        "surface_entity_count": surface_counts,
        "points": np.asarray(mesh.points[:, :3], dtype=float),
        "triangles": np.asarray(triangles, dtype=int),
        "physical_tags": np.asarray(physical, dtype=int),
    }


def audit_surface_topology(mesh_data: dict) -> dict:
    """Check that the exported acoustic boundary is a closed, oriented mesh."""
    triangles = mesh_data["triangles"]
    tags = mesh_data["physical_tags"]
    edge_uses: dict[tuple[int, int], list[tuple[int, int]]] = {}
    for physical_tag, tri in zip(tags, triangles):
        for a, b in ((tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])):
            key = (int(min(a, b)), int(max(a, b)))
            direction = 1 if a < b else -1
            edge_uses.setdefault(key, []).append((int(physical_tag), direction))

    incidence = np.asarray([len(uses) for uses in edge_uses.values()], dtype=int)
    non_manifold = int(np.count_nonzero(incidence > 2))
    open_edges = int(np.count_nonzero(incidence < 2))
    inconsistent = sum(
        1 for uses in edge_uses.values()
        if len(uses) == 2 and uses[0][1] + uses[1][1] != 0
    )
    adjacency: dict[str, int] = {}
    for uses in edge_uses.values():
        if len(uses) == 2:
            pair = "-".join(map(str, sorted((uses[0][0], uses[1][0]))))
            adjacency[pair] = adjacency.get(pair, 0) + 1

    result = {
        "triangle_count": int(len(triangles)),
        "unique_edge_count": int(len(edge_uses)),
        "open_edge_count": open_edges,
        "non_manifold_edge_count": non_manifold,
        "inconsistently_oriented_shared_edge_count": int(inconsistent),
        "shared_edge_group_adjacency": adjacency,
        "closed_two_manifold": open_edges == 0 and non_manifold == 0,
        "consistently_oriented": inconsistent == 0,
    }
    if not result["closed_two_manifold"] or not result["consistently_oriented"]:
        raise RuntimeError(f"Acoustic boundary topology audit failed: {result}")
    return result


def audit_normals(mesh_data: dict) -> dict:
    points = mesh_data["points"]
    triangles = mesh_data["triangles"]
    tags = mesh_data["physical_tags"]
    vertices = points[triangles]
    cross = np.cross(vertices[:, 1] - vertices[:, 0], vertices[:, 2] - vertices[:, 0])
    lengths = np.linalg.norm(cross, axis=1)
    if np.any(lengths <= np.finfo(float).eps):
        raise RuntimeError("Mesh contains degenerate triangles")
    normals = cross / lengths[:, None]

    audit = {}
    for name, tag in GROUPS.items():
        selected = normals[tags == tag]
        if len(selected) == 0:
            raise RuntimeError(f"Physical group {name} ({tag}) has no triangles")
        mean = np.mean(selected, axis=0)
        mean_length = float(np.linalg.norm(mean))
        # The perimeter contains differently oriented faces, so its vector
        # average can cancel. Do not normalise a near-zero vector into
        # meaningless values or emit NaN in the JSON.
        mean_oriented_normal = (
            (mean / mean_length).tolist() if mean_length > 1e-12 else None
        )
        audit[name] = {
            "triangle_count": int(len(selected)),
            "mean_oriented_normal": mean_oriented_normal,
            "mean_global_motion_projection": float(np.mean(selected @ GLOBAL_MOTION)),
            "minimum_global_motion_projection": float(np.min(selected @ GLOBAL_MOTION)),
            "maximum_global_motion_projection": float(np.max(selected @ GLOBAL_MOTION)),
        }

    front = audit["diaphragm_front"]["mean_global_motion_projection"]
    rear = audit["diaphragm_rear"]["mean_global_motion_projection"]
    if front <= 0.99 or rear >= -0.99:
        raise RuntimeError(
            "Diaphragm face normals do not produce opposite signs for the same +Z motion: "
            f"front={front:.6f}, rear={rear:.6f}"
        )
    return {
        "global_motion_vector": GLOBAL_MOTION.tolist(),
        "expected_normal_velocity_sign": {
            "diaphragm_front": "positive",
            "diaphragm_rear": "negative",
        },
        "groups": audit,
        "result": "normal orientation audit passed",
        "scope": "mesh orientation and global-vector projection only; no BEM solve",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("artifacts/open-baffle-geometry"))
    parser.add_argument("--thickness", type=float, default=TRIAL_THICKNESS_M)
    parser.add_argument("--height", type=float, default=HEIGHT_M, help="baffle height in metres; diaphragm centre remains fixed")
    parser.add_argument("--mesh-size", type=float, default=TRIAL_MESH_SIZE_M)
    parser.add_argument(
        "--paired-diaphragm-mesh",
        action="store_true",
        help="copy the front diaphragm CAD surface to the rear plane and reverse rear triangle winding",
    )
    args = parser.parse_args()
    if args.thickness <= 0 or args.mesh_size <= 0 or args.height <= 0:
        parser.error("thickness, height and mesh-size must be positive")
    if args.height <= DIAPHRAGM_Y_M + DIAPHRAGM_RADIUS_M:
        parser.error("height must contain the complete area-equivalent diaphragm aperture")

    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    mesh_path = output / "ob-1-reference-fixture.msh"
    mesh_data = generate_mesh(mesh_path, args.thickness, args.mesh_size, args.paired_diaphragm_mesh, args.height)
    topology = audit_surface_topology(mesh_data)
    audit = audit_normals(mesh_data)
    result = {
        "case": "OB-1 geometry and normal audit",
        "status": "mesh generated; no acoustic solve performed",
        "geometry": {
            "baffle_width_m": WIDTH_M,
            "baffle_height_m": args.height,
            "trial_thickness_m": args.thickness,
            "trial_thickness_status": "mesh/API fixture only; not a construction selection",
            "diaphragm_area_m2": DIAPHRAGM_AREA_M2,
            "equivalent_piston_radius_m": DIAPHRAGM_RADIUS_M,
            "diaphragm_centre_m": [DIAPHRAGM_X_M, DIAPHRAGM_Y_M],
            "source_model": "area-equivalent flat circular piston surrogate",
            "diaphragm_mesh_mode": (
                "paired copied planar surface" if args.paired_diaphragm_mesh
                else "independently generated front/rear surfaces"
            ),
        },
        "mesh": {
            "file": mesh_path.name,
            "format": "Gmsh MSH 2.2 ASCII",
            "target_size_m": args.mesh_size,
            "triangle_count": mesh_data["triangle_count"],
            "physical_groups": GROUPS,
            "surface_entity_count": mesh_data["surface_entity_count"],
        },
        "surface_topology_audit": topology,
        "normal_audit": audit,
        "interpretation_boundary": (
            "This fixture tests a closed exterior surface mesh, physical-group "
            "separation and the front/rear normal-sign convention only. It is "
            "an idealised flush piston and does not model the surround, cone rim, "
            "clearance gap or leakage. No pressure, dipole polar, edge "
            "diffraction or mesh-convergence result is claimed."
        ),
    }
    (output / "normal-audit.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Baffle height: {args.height:.4f} m")
    print(f"Mesh: {mesh_data['triangle_count']} triangles")
    print("Diaphragm normal projection (+Z global motion):")
    for face in ("diaphragm_front", "diaphragm_rear"):
        row = audit["groups"][face]
        print(f"  {face}: mean projection {row['mean_global_motion_projection']:+.6f}")
    print("Closed, consistently oriented surface topology audit passed.")
    print("Normal orientation audit passed; no BEM solve performed.")


if __name__ == "__main__":
    main()
