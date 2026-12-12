"""Composition-only motor / voice-coil subassembly.

Component builders own geometry. This module owns shared interface inputs
and instance placements; it does not define or duplicate component shapes.
"""
from ft17h.components import motor as motor_builder
from ft17h.components import voice_coil as voice_coil_builder


def _values(defaults, supplied):
    supplied = supplied or {}
    result = {}
    for key, record in defaults.items():
        value = supplied.get(key, record)
        if isinstance(value, dict):
            value = value.get("value", record["value"])
        result[key] = value
    return result


def interface_context(motor_parameters=None):
    """Derive voice-coil fit inputs from the resolved authoritative motor parameters."""
    values = motor_builder.resolve_parameters(motor_parameters or {})
    return {
        "pole_piece_od": float(values["pole_piece_od"]),
        "gap_outer_id": float(values["gap_outer_id"]),
        "gap_axial_start": float(values["gap_axial_start"]),
        "gap_axial_end": float(values["gap_axial_end"]),
        "magnetic_gap_radial_clearance": float(values["magnetic_gap_radial_clearance"]),
        "pole_piece_top_z": float(values["front_plate_depth"]),
    }


def build(doc, motor_parameters=None, voice_coil_parameters=None, context=None):
    """Build both components and evaluate their coupled gap fit."""
    context = context or {}
    placement = context.get("placement")
    motor_handle = motor_builder.build(doc, parameters=motor_parameters or {}, context={})
    fit_context = interface_context(motor_parameters)
    voice_handle = voice_coil_builder.build(
        doc, parameters=voice_coil_parameters or {}, context=fit_context
    )
    if placement is not None:
        for handle in (motor_handle, voice_handle):
            for obj in handle["objects"].values():
                obj.Placement = placement
        doc.recompute()
    return {
        "component_id": "motor_voice_coil_subassembly",
        "components": {"motor": motor_handle, "voice_coil": voice_handle},
        "interfaces": ("voice_coil_magnetic_gap_fit",),
        "fit": dict(voice_handle["fit"]),
        "shared_interface_parameters": fit_context,
        "placement": placement,
    }
