"""Boundary-pressure integration for generalised acoustic radiation impedance."""
from __future__ import annotations

import numpy as np


def integrate_generalised_pressure(grid, boundary_pressure, physical_groups, mode, axis=(0.0, 0.0, 1.0)):
    """Integrate P1 boundary pressure against a prescribed-motion shape.

    The pressure is evaluated at each triangle centroid. For a P1 field on a
    planar triangle, centroid evaluation times triangle area integrates the
    field exactly over that triangle.

    mode='normal_translation' uses phi = n dot axis, appropriate to rigid
    translation whose boundary normal velocity is V * phi.
    mode='uniform_normal' uses phi = 1, appropriate to uniform radial motion
    of a closed sphere.

    Returns the complex generalised force per unit velocity (N s/m), plus
    geometry/integration diagnostics. The caller supplies the velocity
    amplitude used by the BEM solve and divides the returned force by it.
    """
    elements = np.asarray(grid.elements, dtype=np.int64)
    vertices = np.asarray(grid.vertices, dtype=float)
    groups = np.asarray(grid.domain_indices, dtype=np.int64)
    bem_normals = np.asarray(grid.normals, dtype=float)
    if bem_normals.shape == (3, elements.shape[1]):
        bem_normals = bem_normals.T
    if bem_normals.shape != (elements.shape[1], 3):
        raise ValueError(f"Unexpected Bempp normal shape: {bem_normals.shape}")

    pressure_centres = np.asarray(boundary_pressure.evaluate_on_element_centers()).reshape(-1)
    if pressure_centres.size != elements.shape[1]:
        raise ValueError(
            f"Boundary pressure has {pressure_centres.size} element values; "
            f"mesh has {elements.shape[1]} triangles"
        )

    axis_vector = np.asarray(axis, dtype=float)
    axis_norm = np.linalg.norm(axis_vector)
    if mode == "normal_translation":
        if not np.isfinite(axis_norm) or axis_norm == 0.0:
            raise ValueError("Translation axis must be finite and non-zero")
        axis_vector = axis_vector / axis_norm
    elif mode != "uniform_normal":
        raise ValueError(f"Unknown motion-shape mode: {mode}")

    selected = np.isin(groups, np.asarray(physical_groups, dtype=np.int64))
    indices = np.flatnonzero(selected)
    if indices.size == 0:
        raise ValueError(f"No triangles found in physical groups {physical_groups}")

    triangle_vertices = vertices[:, elements[:, indices]].transpose(2, 1, 0)
    edge_a = triangle_vertices[:, 1, :] - triangle_vertices[:, 0, :]
    edge_b = triangle_vertices[:, 2, :] - triangle_vertices[:, 0, :]
    cross = np.cross(edge_a, edge_b)
    twice_area = np.linalg.norm(cross, axis=1)
    if np.any(twice_area <= 0.0):
        raise ValueError("Degenerate triangle found in selected integration surface")
    geometric_normals = cross / twice_area[:, None]
    areas = 0.5 * twice_area

    orientation_residual = np.max(
        np.linalg.norm(geometric_normals - bem_normals[indices], axis=1)
    )
    if orientation_residual > 1e-8:
        raise ValueError(
            "Triangle winding and Bempp normal orientation disagree: "
            f"maximum vector residual {orientation_residual:.6g}"
        )

    if mode == "normal_translation":
        motion_shape = bem_normals[indices] @ axis_vector
    else:
        motion_shape = np.ones(indices.size, dtype=float)

    integrand = pressure_centres[indices] * motion_shape * areas
    force_per_unit_boundary_pressure = np.sum(integrand)
    diagnostics = {
        "physical_groups": [int(value) for value in physical_groups],
        "triangle_count": int(indices.size),
        "surface_area_m2": float(np.sum(areas)),
        "pressure_centroid_evaluation": "Bempp P1 evaluate_on_element_centers; exact integration on each planar triangle",
        "normal_orientation_max_vector_residual": float(orientation_residual),
        "normal_projection_min": float(np.min(motion_shape)),
        "normal_projection_max": float(np.max(motion_shape)),
        "normal_projection_area_weighted_mean": float(np.sum(motion_shape * areas) / np.sum(areas)),
        "integrated_generalised_force_per_unit_velocity": {
            "real": float(force_per_unit_boundary_pressure.real),
            "imag": float(force_per_unit_boundary_pressure.imag),
        },
    }
    return complex(force_per_unit_boundary_pressure), diagnostics
