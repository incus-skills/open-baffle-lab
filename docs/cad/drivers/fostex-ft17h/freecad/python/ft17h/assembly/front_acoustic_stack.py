"""Front acoustic stack composition: front case, horn and phase plug.

This layer composes existing component builders only. It preserves the
front-case builder's reference placements and does not invent axial offsets
for the phase-plug parts; those remain explicit assembly inputs until their
throat-relative positions are reconciled against the source drawings/photos.
"""
from ft17h.components import front_case as front_case_builder
from ft17h.components import phase_plug as phase_plug_builder


def build(doc, front_case_parameters=None, phase_plug_parameters=None,
          context=None):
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

    phase_context = {"parent": parent}
    phase_placements = context.get("phase_plug_placements")
    if phase_placements is not None:
        phase_context["placements"] = phase_placements
    phase_handle = phase_plug_builder.build(
        doc, parameters=phase_plug_parameters or {}, context=phase_context
    )

    # Apply the case builder's own drawing-datum placements unless the caller
    # supplied explicit alternatives. These affect only case/horn instances.
    case_placements = context.get("front_case_placements",
                                  case_handle["reference_placements"])
    for component_id, placement in case_placements.items():
        obj = case_handle["objects"].get(component_id)
        if obj is not None:
            obj.Placement = placement

    # Do not infer phase-plug offsets from scaffold profile dimensions.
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
        "phase_plug_placements_applied": phase_placements is not None,
        "placement_status": (
            "explicit_assembly_placements_applied" if phase_placements is not None
            else "phase_plug_offsets_unresolved"
        ),
    }
