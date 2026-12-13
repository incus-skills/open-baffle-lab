"""Front acoustic stack composition: case, horn, phase plug, motor and surround.

Component builders own geometry. This module owns assembly placement and
throat-relative relationships. The motor-front plane is registered to the
case-owned terminal-opening centre so it shares the PCB plane; the phase-plug
carrier/dome axial separation is checked as a provisional assembly relationship.
"""
from ft17h.components import front_case as front_case_builder
from ft17h.components import phase_plug as phase_plug_builder
from ft17h.components import motor as motor_builder
from ft17h.components import carrier_surround as surround_builder
from ft17h.components import voice_coil as voice_coil_builder


DEFAULT_STACK_PARAMETERS = {
    "bullet_behind_throat": {
        "value": 0.8, "unit": "mm", "status": "preliminary",
        "provenance": "Legacy integrated macro BULLET_BEHIND_THROAT; scaffold axial offset",
    },
    "supports_behind_throat": {
        "value": 4.8, "unit": "mm", "status": "preliminary",
        "provenance": "Derived from bullet offset plus provisional bullet length; places support terminal face at the bullet end / carrier-ring plane",
    },
    "carrier_behind_throat": {
        "value": 4.8, "unit": "mm", "status": "preliminary",
        "provenance": "Aligned with bullet end plane; support terminal face and carrier start share this provisional joint plane",
    },
}


def _stack_values(parameters, phase_plug_parameters=None):
    parameters = parameters or {}
    phase_plug_parameters = phase_plug_parameters or {}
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
    bullet_length = float(phase_plug_builder._value(
        phase_plug_parameters, "bullet_length"
    ))
    if "supports_behind_throat" not in parameters:
        values["supports_behind_throat"]["value"] = (
            values["bullet_behind_throat"]["value"] + bullet_length
        )
        values["supports_behind_throat"]["provenance"] = (
            "Derived from bullet_behind_throat %.4f mm plus bullet_length "
            "%.4f mm; support terminal face meets the bullet end / carrier-ring plane" % (
                values["bullet_behind_throat"]["value"], bullet_length
            )
        )
    if "carrier_behind_throat" not in parameters:
        values["carrier_behind_throat"]["value"] = values["supports_behind_throat"]["value"]
        values["carrier_behind_throat"]["provenance"] = (
            "Derived from supports_behind_throat; keeps the support and carrier "
            "on a shared provisional axial joint plane"
        )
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

    stack = _stack_values(stack_parameters, phase_plug_parameters)
    horn_placement = case_placements["horn_passage"]
    throat_depth = float(case_handle["references"]["horn_throat_depth"])
    throat_z = float(horn_placement.Base.z) + throat_depth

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
    explicit_phase_placements = context.get("phase_plug_placements") or {}
    phase_placements.update(explicit_phase_placements)

    # These are physical assembly interfaces, not independent display offsets.
    # Reject caller placements that would disconnect the observed subassembly.
    bullet_z = float(phase_placements["phase_plug_bullet"].Base.z)
    supports_z = float(phase_placements["phase_plug_supports"].Base.z)
    carrier_z = float(phase_placements["phase_plug_carrier"].Base.z)
    bullet_length = float(phase_plug_builder._value(
        phase_plug_parameters or {}, "bullet_length"
    ))
    if abs((supports_z - bullet_z) - bullet_length) > 1e-7:
        raise ValueError("Phase-plug support terminal plane must meet the bullet end / carrier-ring plane")
    if abs(supports_z - carrier_z) > 1e-7:
        raise ValueError("Phase-plug supports and carrier must share an axial joint plane")

    phase_handle = phase_plug_builder.build(
        doc,
        parameters=phase_plug_parameters or {},
        context={"parent": parent, "placements": phase_placements},
    )

    # The PCB face is parallel to the motor front plate and centred on the
    # case-owned terminal opening. Register the motor-front XY plane to that
    # same rear-datum-derived axial station. This replaces the former,
    # unsupported assumption that the motor front face seats on the phase-plug
    # carrier top.
    phase_values = phase_handle["parameters"]
    carrier_z = float(phase_placements["phase_plug_carrier"].Base.z)
    carrier_top_z = carrier_z + float(phase_values["carrier_height"])
    front_case_placement = case_placements["front_case"]
    terminal_cutout_local_z = float(
        case_handle["references"]["terminal_cutout_local_z"]
    )
    motor_front_datum_z = (
        float(front_case_placement.Base.z) + terminal_cutout_local_z
    )
    motor_placement = context.get("motor_placement")
    if motor_placement is None:
        motor_placement = App.Placement(
            App.Vector(0, 0, motor_front_datum_z), App.Rotation()
        )
    motor_front_z = float(motor_placement.Base.z)

    motor_parameters = context.get("motor_parameters") or {}
    surround_parameters = context.get("surround_parameters") or {}
    motor_handle = motor_builder.build(
        doc, parameters=motor_parameters,
        context={"parent": parent, "placement": motor_placement},
    )
    surround_handle = surround_builder.build(
        doc, parameters=surround_parameters,
        motor_parameters=motor_parameters,
        context={"parent": parent, "placement": motor_placement},
    )
    # The voice-coil builder consumes the same motor-owned A-gap envelope.
    # Former, winding and dome share the motor placement datum; the paired
    # radial/axial fit is checked against the resolved motor parameters.
    voice_coil_handle = voice_coil_builder.build(
        doc,
        parameters=context.get("voice_coil_parameters") or {},
        context={
            "parent": parent,
            "placement": motor_placement,
            "pole_piece_od": motor_handle["parameters"]["pole_piece_od"],
            "gap_outer_id": motor_handle["parameters"]["gap_outer_id"],
            "gap_axial_start": motor_handle["parameters"]["gap_axial_start"],
            "gap_axial_end": motor_handle["parameters"]["gap_axial_end"],
        },
    )
    # The phase-plug assembly must remain forward of the dome's horn-facing
    # apex. This axial envelope check uses the actual component parameters;
    # it does not infer a physical carrier-retention joint.
    bullet_length = float(phase_plug_builder._value(
        phase_plug_parameters or {}, "bullet_length"
    ))
    support_carrier_overlap = float(phase_plug_builder._value(
        phase_plug_parameters or {}, "support_carrier_overlap"
    ))
    dome_cap_height = float(voice_coil_handle["parameters"]["dome_cap_height"])
    phase_plug_backmost_global_z = max(
        bullet_z + bullet_length,
        supports_z + support_carrier_overlap,
        carrier_z + float(phase_values["carrier_height"]),
    )
    dome_apex_global_z = motor_front_z - dome_cap_height
    phase_plug_dome_axial_clearance = (
        dome_apex_global_z - phase_plug_backmost_global_z
    )
    if phase_plug_dome_axial_clearance <= 0.0:
        raise ValueError(
            "Phase-plug assembly overlaps or extends behind the dome's horn-facing apex"
        )

    doc.recompute()

    return {
        "component_id": "front_acoustic_stack",
        "parent": parent,
        "components": {
            "front_case": case_handle, "phase_plug": phase_handle,
            "motor": motor_handle, "carrier_surround": surround_handle, "voice_coil": voice_coil_handle,
        },
        "interfaces": (
            "horn_throat_phase_plug_relationship",
            "phase_plug_support_carrier_stack",
            "phase_plug_dome_axial_clearance",
            "motor_carrier_surround_locating_recess",
            "voice_coil_former_magnetic_gap_fit",
        ),
        "reference_placements": dict(case_placements),
        "throat_global_z": throat_z,
        "carrier_top_global_z": carrier_top_z,
        "motor_front_global_z": motor_front_z,
        "motor_front_datum_z": motor_front_datum_z,
        "dome_apex_global_z": dome_apex_global_z,
        "phase_plug_backmost_global_z": phase_plug_backmost_global_z,
        "phase_plug_dome_axial_clearance": phase_plug_dome_axial_clearance,
        "motor_placement": motor_placement,
        "phase_plug_placements": dict(phase_placements),
        "stack_parameters": stack,
        "placement_status": (
            "explicit_caller_placements" if explicit_phase_placements
            else "derived_connected_joint_placements"
        ),
        "evidence_boundary": (
            "Voice-coil former and winding envelopes are fitted against the motor-owned A-gap parameters. The motor-front plane is derived from the case-owned terminal-opening centre so it is coplanar with the PCB plane; this photo-observed relationship remains provisional. Phase-plug offsets and the positive axial gap to the dome apex are derived from preliminary construction values. The phase-plug carrier's physical retention to the case or another support remains unresolved. The motor recess and carrier surround share one parameter set."
        ),
    }
