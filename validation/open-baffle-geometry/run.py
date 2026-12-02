#!/usr/bin/env python3
"""Generate and audit the OB-1 finite-baffle geometry; no BEM solve is run."""
from __future__ import annotations
import argparse, json, math, platform
from pathlib import Path
import electroacPy, gmsh, meshio, numpy as np

GROUPS = {
    "diaphragm_front": 1, "diaphragm_rear": 2,
    "baffle_front": 4, "baffle_rear": 5, "baffle_perimeter": 6,
}

def generate_mesh(mesh_path, width, height, thickness, driver_x, driver_y, piston_radius, mesh_size):
    """Create a conformal, zero-gap baffle/piston assembly in MSH 2.2."""
    gmsh.initialize()
    try:
        gmsh.option.setNumber("General.Terminal", 0)
        gmsh.option.setNumber("Mesh.MshFileVersion", 2.2)
        gmsh.option.setNumber("Mesh.Binary", 0)
        gmsh.option.setNumber("Mesh.MeshSizeMin", mesh_size * 0.5)
        gmsh.option.setNumber("Mesh.MeshSizeMax", mesh_size)
        gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 12)
        gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 1)
        gmsh.model.add("ob-1-finite-open-baffle")
        plate = gmsh.model.occ.addBox(0, 0, -thickness / 2, width, height, thickness)
        piston = gmsh.model.occ.addCylinder(
            driver_x, driver_y, -thickness / 2, 0, 0, thickness, piston_radius
        )
        _, output_map = gmsh.model.occ.fragment(
            [(3, plate)], [(3, piston)], removeObject=True, removeTool=True
        )
        gmsh.model.occ.synchronize()
        piston_volumes = sorted({tag for dim, tag in output_map[1] if dim == 3})
        object_volumes = sorted({tag for dim, tag in output_map[0] if dim == 3})
        # The object map can include both the remaining plate volume and the
        # intersection volume shared with the tool. Identify the plate remainder
        # by excluding the tool's mapped volume(s).
        plate_volumes = [tag for tag in object_volumes if tag not in piston_volumes]
        if len(plate_volumes) != 1 or len(piston_volumes) != 1:
            raise RuntimeError(
                f"Unexpected fragmented volumes: {plate_volumes=} {piston_volumes=}"
            )
        plate_volume, piston_volume = plate_volumes[0], piston_volumes[0]
        surface_tags = {name: [] for name in GROUPS}
        tolerance = max(thickness * 1e-5, 1e-7)
        for _, surface in gmsh.model.getEntities(2):
            upward, _ = gmsh.model.getAdjacencies(2, surface)
            if len(upward) != 1:
                continue
            owner = int(upward[0])
            _, _, zmin, _, _, zmax = gmsh.model.getBoundingBox(2, surface)
            if owner == piston_volume:
                if abs(zmin - thickness / 2) < tolerance and abs(zmax - thickness / 2) < tolerance:
                    name = "diaphragm_front"
                elif abs(zmin + thickness / 2) < tolerance and abs(zmax + thickness / 2) < tolerance:
                    name = "diaphragm_rear"
                else:
                    raise RuntimeError(
                        f"Unexpected exposed diaphragm surface {surface}; "
                        "the zero-gap piston should expose only its front and rear faces"
                    )
            elif owner == plate_volume:
                if abs(zmin - thickness / 2) < tolerance and abs(zmax - thickness / 2) < tolerance:
                    name = "baffle_front"
                elif abs(zmin + thickness / 2) < tolerance and abs(zmax + thickness / 2) < tolerance:
                    name = "baffle_rear"
                else:
                    name = "baffle_perimeter"
            else:
                raise RuntimeError(f"Unexpected adjacent volume {owner} for surface {surface}")
            surface_tags[name].append(surface)
        for name, tags in surface_tags.items():
            if not tags:
                raise RuntimeError(f"No exterior surfaces classified as {name}")
            group_id = GROUPS[name]
            gmsh.model.addPhysicalGroup(2, tags, group_id)
            gmsh.model.setPhysicalName(2, group_id, name)
        gmsh.model.mesh.generate(2)
        gmsh.write(str(mesh_path))
    finally:
        gmsh.finalize()

    mesh = meshio.read(mesh_path)
    triangle_blocks = [
        (cell.data, data)
        for cell, data in zip(mesh.cells, mesh.cell_data["gmsh:physical"])
        if cell.type == "triangle"
    ]
    if not triangle_blocks:
        raise RuntimeError("Generated mesh contains no physical triangles")
    triangles = np.concatenate([block[0] for block in triangle_blocks])
    physical_ids = np.concatenate([block[1] for block in triangle_blocks])
    points = np.asarray(mesh.points[:, :3], dtype=float)
    vectors = np.cross(
        points[triangles[:, 1]] - points[triangles[:, 0]],
        points[triangles[:, 2]] - points[triangles[:, 0]],
    )
    lengths = np.linalg.norm(vectors, axis=1)
    if np.any(lengths <= np.finfo(float).tiny):
        raise RuntimeError("Generated mesh contains degenerate triangles")
    normals = vectors / lengths[:, None]
    global_motion = np.array([0.0, 0.0, 1.0])
    group_audit = {}
    for name, group_id in GROUPS.items():
        selected = physical_ids == group_id
        if not np.any(selected):
            raise RuntimeError(f"Physical group {name} ({group_id}) has no triangles")
        group_normals = normals[selected]
        projections = group_normals @ global_motion
        group_audit[name] = {
            "physical_group": group_id,
            "triangle_count": int(np.count_nonzero(selected)),
            "mean_outward_normal": np.mean(group_normals, axis=0).tolist(),
            "global_plus_z_motion_normal_projection": {
                "minimum": float(np.min(projections)),
                "maximum": float(np.max(projections)),
                "mean": float(np.mean(projections)),
            },
        }
    front = group_audit["diaphragm_front"]["global_plus_z_motion_normal_projection"]
    rear = group_audit["diaphragm_rear"]["global_plus_z_motion_normal_projection"]
    if front["minimum"] < 0.99:
        raise RuntimeError(f"Front diaphragm normals do not consistently face +z: {front}")
    if rear["maximum"] > -0.99:
        raise RuntimeError(f"Rear diaphragm normals do not consistently face -z: {rear}")
    return {
        "mesh_file": mesh_path.name,
        "mesh_format": "Gmsh MSH 2.2 ASCII",
        "triangle_count": int(len(triangles)),
        "physical_surface_groups": group_audit,
        "source_direction_audit": {
            "global_diagram_motion_vector": global_motion.tolist(),
            "front_expected_normal_velocity_sign": "positive",
            "rear_expected_normal_velocity_sign": "negative",
            "front_projection_range": [front["minimum"], front["maximum"]],
            "rear_projection_range": [rear["minimum"], rear["maximum"]],
            "interpretation": (
                "Geometric normal-projection audit only. No BEM solve or acoustic "
                "dipole validation is performed by this runner."
            ),
        },
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("artifacts/open-baffle-geometry"))
    parser.add_argument("--width", type=float, default=0.508)
    parser.add_argument("--height", type=float, default=0.9652)
    parser.add_argument("--thickness", type=float, default=0.04,
                        help="Temporary geometry/API fixture, not a design choice")
    parser.add_argument("--driver-x", type=float, default=0.254)
    parser.add_argument("--driver-y", type=float, default=0.254)
    parser.add_argument("--sd", type=float, default=0.0856, help="Area-equivalent piston area, m^2")
    parser.add_argument("--mesh-size", type=float, default=0.05)
    args = parser.parse_args()
    if any(v <= 0 for v in (args.width, args.height, args.thickness, args.sd, args.mesh_size)):
        parser.error("width, height, thickness, Sd and mesh-size must be positive")
    if args.sd >= args.width * args.height:
        parser.error("piston area must be smaller than baffle face area")
    radius = math.sqrt(args.sd / math.pi)
    if (args.driver_x - radius <= 0 or args.driver_x + radius >= args.width
            or args.driver_y - radius <= 0 or args.driver_y + radius >= args.height):
        parser.error("area-equivalent piston must lie wholly inside the baffle outline")
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    mesh_path = output_dir / "ob-1-reference-geometry.msh"
    audit = generate_mesh(mesh_path, args.width, args.height, args.thickness,
                          args.driver_x, args.driver_y, radius, args.mesh_size)
    result = {
        "case": "OB-1 geometry and source-normal audit",
        "status": "mesh generated; geometry and normal audit passed; no BEM solve",
        "reference_projection": {
            "source": "Martin J. King, 20 x 38 in open-baffle reference",
            "baffle_width_m": args.width, "baffle_height_m": args.height,
            "driver_centre_m": [args.driver_x, args.driver_y, 0.0],
            "published_reference_only": True,
        },
        "piston_surrogate": {
            "area_m2": args.sd, "equivalent_radius_m": radius,
            "equivalent_diameter_m": 2 * radius,
            "interpretation": "Area-equivalent flat circular piston; not actual cone contour or frame diameter.",
        },
        "mesh_fixture": {
            "baffle_thickness_m": args.thickness,
            "thickness_status": "temporary geometry/API fixture; not a construction decision",
            "target_element_size_m": args.mesh_size,
        },
        "coordinate_convention": {
            "x": "baffle width", "y": "baffle height",
            "z": "baffle normal; front is +z", "time_dependence": "exp(+j omega t)",
        },
        "groups": GROUPS, "audit": audit,
        "software": {
            "electroacoupy_version": getattr(electroacPy, "__version__", "not exposed"),
            "gmsh_version": gmsh.__version__, "meshio_version": meshio.__version__,
            "numpy_version": np.__version__, "python_version": platform.python_version(),
        },
        "limitations": [
            "No BEM solve is run.",
            "No physical diaphragm cone profile, surround or frame is represented.",
            "The zero-gap conformal diaphragm/baffle interface is a numerical geometry idealisation.",
            "The baffle is rigid and finite; floor, room, slot loading and electromechanics are excluded.",
            "Mesh convergence and complex pressure/polar response remain untested.",
        ],
    }
    (output_dir / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Mesh: {audit['triangle_count']} triangles")
    for name, data in audit["physical_surface_groups"].items():
        p = data["global_plus_z_motion_normal_projection"]
        print(f"{name}: {data['triangle_count']} triangles; global +z projection {p['minimum']:.6f} .. {p['maximum']:.6f}")
    print(f"Geometry and normal audit written to {output_dir}")

if __name__ == "__main__":
    main()
