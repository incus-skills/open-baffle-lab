"""Front acoustic stack composition: front case, horn and phase plug.

Component builders own geometry. This module owns assembly placement and
throat-relative relationships. The phase-plug offsets are extracted from the
legacy integrated macro and remain explicitly preliminary scaffold values.
"""
from ft17h.components import front_case as front_case_builder
from ft17h.components import phase_plug as phase_plug_builder


DEFAULT_STACK_PARAMETERS = {
    "bullet_behind_throat": {
        "value": 0.8, "unit": "mm", "status": "preliminary",
        "provenance": "Legacy integrated macro BULLET_BEHIND_THROAT; scaffold axial offset",
    },
    "supports_behind_throat": {
        "value": 0.8, "unit": "mm", "status": "preliminary",
        "provenance": "Legacy integrated macro SUPPORT_BEHIND_THROAT; scaffold axial offset",
    },
    "carrier_behind_throat": {
        "value": 0.4, "unit": "mm", "status": "preliminary",
        "provenance": "Legacy integrated macro CARRIER_BEHIND_THROAT; scaffold axial offset",
    },
}


def _stack_values(parameters):
    parameters = parameters or {}
    values = {}
    for key, record in DEFAULT_STACK_PARAMETERS.items():
        supplied = parameters.get(key, record)
        if isinstance(supplied, dict):
            merged = dict(record)
            merged.update(supplied)
        else:
            merged = dict(record)
            merged["value"] = supplied
        merged["value"] = float(merged["value"])
        values[key] = merged
    return values


def build(doc, front_case_parameters=None, phase_plug_parameters=None,
          stack_parameters=None, context=None):
    """Build and position the front acoustic stack in the assembly datum."""
    import FreeCAD as App

    context = context or {}
    parent = context.get("parent")
    if parent is None:
        parent = doc.getObject("FT17H_FrontAcousticStack")
        if parent is None:
            parent = doc.addObject("App::Part", "FT17H_FrontAcousticStack")
        parent.Label = "FT17H front acoustic stack"

    case_context = {"parent": parent}
    if "front_case_placements" in context:
        case_context["placements"] = context["front_case_placements"]
    case_handle = front_case_builder.build(
        doc, parameters=front_case_parameters or {}, context=case_context
    )

    # Front-case reference placements are derived from the established axial
    # drawing datums. Explicit caller placements take precedence.
    case_placements = context.get(
        "front_case_placements", case_handle["reference_placements"]
    )
    for component_id, placement in case_placements.items():
        obj = case_handle["objects"].get(component_id)
        if obj is not None:
            obj.Placement = placement

    stack = _stack_values(stack_parameters)
    horn_placement = case_placements["horn_passage"]
    throat_depth = float(case_handle["references"]["horn_throat_depth"])
    throat_z = float(horn_placement.Base.z) + throat_depth

    phase_placements = context.get("phase_plug_placements")
    if phase_placements is None:
        phase_placements = {
            "phase_plug_bullet": App.Placement(
                App.Vector(0, 0, throat_z + stack["bullet_behind_throat"]["value"]),
                App.Rotation(),
            ),
            "phase_plug_supports": App.Placement(
                App.Vector(0, 0, throat_z + stack["supports_behind_throat"]["value"]),
                App.Rotation(),
            ),
            "phase_plug_carrier": App.Placement(
                App.Vector(0, 0, throat_z + stack["carrier_behind_throat"]["value"]),
                App.Rotation(),
            ),
        }

    phase_handle = phase_plug_builder.build(
        doc,
        parameters=phase_plug_parameters or {},
        context={"parent": parent, "placements": phase_placements},
    )
    doc.recompute()

    return {
        "component_id": "front_acoustic_stack",
        "parent": parent,
        "components": {"front_case": case_handle, "phase_plug": phase_handle},
        "interfaces": (
            "horn_throat_phase_plug_relationship",
            "phase_plug_support_carrier_stack",
            "phase_plug_carrier_motor_surround_joint",
        ),
        "reference_placements": dict(case_placements),
        "throat_global_z": throat_z,
        "phase_plug_placements": dict(phase_placements),
        "stack_parameters": stack,
        "placement_status": (
            "explicit_caller_placements" if "phase_plug_placements" in context
            else "legacy_scaffold_offsets_applied"
        ),
        "evidence_boundary": (
            "Phase-plug offsets are preliminary legacy scaffold values, not "
            "measured seating dimensions or confirmed clearances."
        ),
    }
