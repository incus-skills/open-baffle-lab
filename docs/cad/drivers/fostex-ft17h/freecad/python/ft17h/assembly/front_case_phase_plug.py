"""Composition-only front-case / phase-plug stack.

The component builders remain the sole owners of geometry. This module
coordinates their invocation and assembly-frame placements. It deliberately
does not infer the unresolved phase-plug axial seating or carrier-surround
placement from the current scaffold dimensions.
"""
from ft17h.components import front_case as front_case_builder
from ft17h.components import phase_plug as phase_plug_builder


_PHASE_OUTPUTS = (
    "phase_plug_bullet",
    "phase_plug_supports",
    "phase_plug_carrier",
)


def placement_plan(front_case_handle, supplied=None):
    """Return assembly-owned placements and report unresolved phase-plug pose.

    The front-case builder provides reference placements derived from the
    existing drawing datums. Phase-plug placements must be supplied explicitly
    until its axial/radial seating against the carrier-surround stack is
    reconciled. No guessed placement is substituted.
    """
    supplied = supplied or {}
    placements = dict(front_case_handle.get("reference_placements", {}))
    placements.update(supplied)
    missing = tuple(name for name in _PHASE_OUTPUTS if name not in placements)
    return {
        "placements": placements,
        "phase_plug_positioned": not missing,
        "unresolved_phase_plug_outputs": missing,
    }


def build(doc, front_case_parameters=None, phase_plug_parameters=None,
          context=None):
    """Build the front case/horn and phase-plug outputs without new geometry."""
    context = context or {}
    front_context = dict(context.get("front_case_context", {}))
    phase_context = dict(context.get("phase_plug_context", {}))

    front_handle = front_case_builder.build(
        doc,
        parameters=front_case_parameters or {},
        context=front_context,
    )
    plan = placement_plan(front_handle, context.get("placements"))

    # Assembly layer owns placement. Builders create local geometry, then
    # these explicit instance transforms are applied to their returned objects.
    for output_id, obj in front_handle["objects"].items():
        placement = plan["placements"].get(output_id)
        if placement is not None:
            obj.Placement = placement

    phase_context["placements"] = {
        key: value for key, value in plan["placements"].items()
        if key in _PHASE_OUTPUTS
    }
    phase_handle = phase_plug_builder.build(
        doc,
        parameters=phase_plug_parameters or {},
        context=phase_context,
    )
    doc.recompute()

    return {
        "component_id": "front_case_phase_plug_subassembly",
        "components": {
            "front_case": front_handle,
            "phase_plug": phase_handle,
        },
        "interfaces": (
            "cover_horn_case_relationship",
            "phase_plug_support_stack",
        ),
        "placement_plan": plan,
        "interface_status": {
            "horn_throat_to_bullet": (
                "placement_supplied" if "phase_plug_bullet" in plan["placements"]
                else "unresolved"
            ),
            "supports_to_carrier_surround": "unresolved_carrier_surround_builder_and_seating",
            "carrier_to_motor_front": "unresolved_axial_stack_and_contact_geometry",
        },
    }
