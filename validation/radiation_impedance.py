"""Boundary-pressure integration for generalised acoustic radiation impedance."""
from __future__ import annotations
import numpy as np

def integrate_generalised_pressure(grid, boundary_pressure, physical_groups, mode, axis=(0.0, 0.0, 1.0)):
    """Integrate P1 boundary pressure against a prescribed-motion shape.

    Centroid evaluation integrates a linear P1 field exactly on each planar
    triangle. normal_translation uses phi = n dot axis; uniform_normal uses
    phi = 1 for uniform radial motion of a closed surface.
    """
    elements=np.asarray(grid.elements,dtype=np.int64)
    vertices=np.asarray(grid.vertices,dtype=float)
    groups=np.asarray(grid.domain_indices,dtype=np.int64)
    normals=np.asarray(grid.normals,dtype=float)
    if normals.shape==(3,elements.shape[1]): normals=normals.T
    if normals.shape!=(elements.shape[1],3): raise ValueError(f"Unexpected Bempp normal shape: {normals.shape}")
    pressure=np.asarray(boundary_pressure.evaluate_on_element_centers()).reshape(-1)
    if pressure.size!=elements.shape[1]: raise ValueError(f"Pressure has {pressure.size} values; mesh has {elements.shape[1]} triangles")
    axis_vector=np.asarray(axis,dtype=float); axis_norm=np.linalg.norm(axis_vector)
    if mode=="normal_translation":
        if not np.isfinite(axis_norm) or axis_norm==0: raise ValueError("Translation axis must be finite and non-zero")
        axis_vector=axis_vector/axis_norm
    elif mode!="uniform_normal": raise ValueError(f"Unknown motion-shape mode: {mode}")
    indices=np.flatnonzero(np.isin(groups,np.asarray(physical_groups,dtype=np.int64)))
    if indices.size==0: raise ValueError(f"No triangles found in physical groups {physical_groups}")
    tri=vertices[:,elements[:,indices]].transpose(2,1,0)
    cross=np.cross(tri[:,1,:]-tri[:,0,:],tri[:,2,:]-tri[:,0,:])
    twice=np.linalg.norm(cross,axis=1)
    if np.any(twice<=0): raise ValueError("Degenerate triangle found")
    geometric=cross/twice[:,None]; areas=0.5*twice
    residual=float(np.max(np.linalg.norm(geometric-normals[indices],axis=1)))
    if residual>1e-8: raise ValueError(f"Triangle winding and Bempp normals disagree: {residual:.6g}")
    shape=normals[indices]@axis_vector if mode=="normal_translation" else np.ones(indices.size)
    force=complex(np.sum(pressure[indices]*shape*areas))
    return force, {"physical_groups":[int(x) for x in physical_groups],"triangle_count":int(indices.size),
        "surface_area_m2":float(np.sum(areas)),"normal_orientation_max_vector_residual":residual,
        "normal_projection_min":float(np.min(shape)),"normal_projection_max":float(np.max(shape)),
        "normal_projection_area_weighted_mean":float(np.sum(shape*areas)/np.sum(areas)),
        "integrated_generalised_force_n":{"real":force.real,"imag":force.imag},
        "pressure_centroid_evaluation":"Bempp P1 element-centre evaluation; exact on each planar triangle"}
