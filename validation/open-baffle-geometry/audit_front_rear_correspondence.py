#!/usr/bin/env python3
"""Audit whether the OB-1 front/rear diaphragm meshes are geometrically paired.

The comparison reflects neither triangle winding nor node identifiers. It
compares canonical XY coordinates because the two diaphragm faces occupy
parallel planes at opposite sides of the trial plate. Equal triangle counts
alone do not establish correspondence.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def read_msh22(path: Path) -> tuple[dict[int, tuple[float, float, float]], list[tuple[int, tuple[int, int, int]]]]:
    """Read nodes and physical-tagged linear triangles from ASCII MSH 2.2."""
    lines = path.read_text(encoding="utf-8").splitlines()
    try:
        fmt = lines.index("$MeshFormat")
        version, binary, _ = lines[fmt + 1].split()
        if version != "2.2" or binary != "0":
            raise ValueError(f"Expected ASCII MSH 2.2, found version={version}, binary={binary}")

        node_start = lines.index("$Nodes")
        node_count = int(lines[node_start + 1])
        nodes: dict[int, tuple[float, float, float]] = {}
        for line in lines[node_start + 2:node_start + 2 + node_count]:
            fields = line.split()
            nodes[int(fields[0])] = tuple(map(float, fields[1:4]))

        element_start = lines.index("$Elements")
        element_count = int(lines[element_start + 1])
        triangles: list[tuple[int, tuple[int, int, int]]] = []
        for line in lines[element_start + 2:element_start + 2 + element_count]:
            fields = list(map(int, line.split()))
            element_type, tag_count = fields[1], fields[2]
            if element_type != 2:
                continue
            tags = fields[3:3 + tag_count]
            connectivity = fields[3 + tag_count:]
            if len(connectivity) != 3:
                raise ValueError("Encountered a non-linear triangle element")
            if not tags:
                raise ValueError("Triangle element has no physical-group tag")
            triangles.append((tags[0], tuple(connectivity)))
    except (ValueError, IndexError) as exc:
        raise ValueError(f"Could not parse required MSH 2.2 sections in {path}: {exc}") from exc
    return nodes, triangles


def coordinate_key(
    node_ids: tuple[int, ...],
    nodes: dict[int, tuple[float, float, float]],
    tolerance_m: float,
) -> tuple[tuple[int, int], ...]:
    """Return an order-independent XY key quantised at the stated tolerance."""
    return tuple(sorted(
        (round(nodes[node_id][0] / tolerance_m), round(nodes[node_id][1] / tolerance_m))
        for node_id in node_ids
    ))


def audit(mesh_path: Path, tolerance_m: float) -> dict:
    nodes, elements = read_msh22(mesh_path)
    faces: dict[int, list[tuple[int, int, int]]] = {3: [], 4: []}
    for physical_tag, connectivity in elements:
        if physical_tag in faces:
            faces[physical_tag].append(connectivity)

    if not faces[3] or not faces[4]:
        raise ValueError("Expected non-empty physical groups 3 (front) and 4 (rear)")

    front_triangles = [coordinate_key(tri, nodes, tolerance_m) for tri in faces[3]]
    rear_triangles = [coordinate_key(tri, nodes, tolerance_m) for tri in faces[4]]
    front_set, rear_set = set(front_triangles), set(rear_triangles)

    def vertices(triangles: list[tuple[tuple[int, int], ...]]) -> set[tuple[int, int]]:
        return {vertex for triangle in triangles for vertex in triangle}

    def edges(triangles: list[tuple[tuple[int, int], ...]]) -> set[tuple[tuple[int, int], tuple[int, int]]]:
        result = set()
        for triangle in triangles:
            for a, b in ((triangle[0], triangle[1]), (triangle[1], triangle[2]), (triangle[2], triangle[0])):
                result.add(tuple(sorted((a, b))))
        return result

    front_vertices, rear_vertices = vertices(front_triangles), vertices(rear_triangles)
    front_edges, rear_edges = edges(front_triangles), edges(rear_triangles)
    matched_triangles = len(front_set & rear_set)
    matched_vertices = len(front_vertices & rear_vertices)
    matched_edges = len(front_edges & rear_edges)

    def fraction(matched: int, count: int) -> float:
        return matched / count if count else 0.0

    return {
        "case": "OB-1 front/rear diaphragm mesh correspondence audit",
        "status": "correspondence measured; paired triangulation is not required by this audit",
        "mesh": mesh_path.name,
        "format": "Gmsh MSH 2.2 ASCII",
        "physical_groups": {"diaphragm_front": 3, "diaphragm_rear": 4},
        "coordinate_comparison": {
            "basis": "canonical XY coordinates; z separation and triangle winding ignored",
            "quantisation_tolerance_m": tolerance_m,
            "node_ids_used_as_correspondence": False,
        },
        "front": {
            "triangle_count": len(front_triangles),
            "unique_triangle_keys": len(front_set),
            "unique_vertices": len(front_vertices),
            "unique_edges": len(front_edges),
            "duplicate_triangle_keys": len(front_triangles) - len(front_set),
        },
        "rear": {
            "triangle_count": len(rear_triangles),
            "unique_triangle_keys": len(rear_set),
            "unique_vertices": len(rear_vertices),
            "unique_edges": len(rear_edges),
            "duplicate_triangle_keys": len(rear_triangles) - len(rear_set),
        },
        "correspondence": {
            "matched_triangles": matched_triangles,
            "front_unmatched_triangles": len(front_set - rear_set),
            "rear_unmatched_triangles": len(rear_set - front_set),
            "front_triangle_match_fraction": fraction(matched_triangles, len(front_set)),
            "rear_triangle_match_fraction": fraction(matched_triangles, len(rear_set)),
            "matched_vertices": matched_vertices,
            "front_unmatched_vertices": len(front_vertices - rear_vertices),
            "rear_unmatched_vertices": len(rear_vertices - front_vertices),
            "front_vertex_match_fraction": fraction(matched_vertices, len(front_vertices)),
            "rear_vertex_match_fraction": fraction(matched_vertices, len(rear_vertices)),
            "matched_edges": matched_edges,
            "front_unmatched_edges": len(front_edges - rear_edges),
            "rear_unmatched_edges": len(rear_edges - front_edges),
            "front_edge_match_fraction": fraction(matched_edges, len(front_edges)),
            "rear_edge_match_fraction": fraction(matched_edges, len(rear_edges)),
            "triangle_sets_identical": front_set == rear_set,
            "vertex_sets_identical": front_vertices == rear_vertices,
            "edge_sets_identical": front_edges == rear_edges,
        },
        "interpretation_boundary": (
            "This is a geometric correspondence audit of the two planar source-face "
            "triangulations. It does not test BEM accuracy, pressure-field sensitivity, "
            "or whether paired triangulation is necessary for the intended formulation. "
            "Equal triangle counts do not imply matching vertices or triangle connectivity."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mesh", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--tolerance", type=float, default=1e-9)
    parser.add_argument(
        "--require-paired",
        action="store_true",
        help="fail unless front/rear vertex, edge and triangle coordinate sets are identical",
    )
    args = parser.parse_args()
    if args.tolerance <= 0:
        parser.error("tolerance must be positive")

    result = audit(args.mesh, args.tolerance)
    if args.require_paired:
        correspondence = result["correspondence"]
        required = ("triangle_sets_identical", "vertex_sets_identical", "edge_sets_identical")
        failed = [key for key in required if not correspondence[key]]
        if failed:
            raise RuntimeError(
                "Paired diaphragm mesh requirement not met: "
                f"{failed}; correspondence={correspondence}"
            )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    correspondence = result["correspondence"]
    print(
        f"Front/rear diaphragm triangles: "
        f"{result['front']['triangle_count']} / {result['rear']['triangle_count']}"
    )
    print(
        f"Matched triangles: {correspondence['matched_triangles']} "
        f"({correspondence['front_triangle_match_fraction']:.3%} front, "
        f"{correspondence['rear_triangle_match_fraction']:.3%} rear)"
    )
    print(
        f"Matched vertices: {correspondence['matched_vertices']} "
        f"({correspondence['front_vertex_match_fraction']:.3%} front, "
        f"{correspondence['rear_vertex_match_fraction']:.3%} rear)"
    )
    print(f"Identical triangle sets: {correspondence['triangle_sets_identical']}")


if __name__ == "__main__":
    main()
