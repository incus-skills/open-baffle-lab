"""Front acoustic stack composition: horn, phase ring, cardboard carrier,
dome, voice coil and motor face.

Component builders own geometry. This module owns assembly placement and the
user-confirmed front-to-rear retention/interface sequence. Some parts nest or
share datum planes: the cardboard annulus is the dome/voice-coil carrier at the
motor-front recess; the dome cap projects hornward from its skirt datum; the
voice coil extends rearward into the motor gap. The order recorded here is a
physical interface/retention chain, not a claim that all bounding boxes are
disjoint axial slabs or that the provisional radial carrier/dome seat is proven.
"""
from ft17h.components import front_case as front_case_builder
from ft17h.components import phase_plug as phase_plug_builder
from ft17h.components import motor as motor_builder
from ft17h.components import carrier_surround as surround_builder
from ft17h.components import voice_coil as voice_coil_builder
from ft17h.components import terminal_pcb as terminal_pcb_builder
from ft17h.acoustics import phase_plug_model as phase_plug_acoustic_model


PHYSICAL_STACK_ORDER = (
    "horn",
    "phase_plug_ring",
    "cardboard_dome_voice_coil_carrier",
    "dome",
    "voice_coil",
    "motor_face",
)

PHYSICAL_STACK_RELATIONS = (
    ("horn", "phase_plug_ring",
     "Phase-plug ring/support assembly is forward of the cardboard dome/voice-coil carrier in the retention chain; the dome cap occupies the intervening central acoustic volume. This is not a claim of direct ring-to-cardboard contact."),
    ("phase_plug_ring", "cardboard_dome_voice_coil_carrier",
     "The forward phase-plug ring retains the cardboard carrier toward the motor face. The three concealed Phillips screws are entered from the front-case cone side (-Z); their shanks project rearward (+Z) into blind threaded receiving pilots in the motor face. Their three XY centres retain the original flange-hole-registered bare-drive pattern."),
    ("cardboard_dome_voice_coil_carrier", "dome",
     "The cardboard annular part is the dome/voice-coil carrier at the motor-front recess; the convex dome cap projects hornward from its rear carrier datum. Exact radial edge/adhesive seating remains provisional."),
    ("dome", "voice_coil",
     "The voice-coil former/winding is attached at the dome skirt and extends rearward into the magnetic gap."),
    ("voice_coil", "motor_face",
     "The winding occupies the motor magnetic gap; the motor front face provides the rear locating/support datum."),
)


def _set_stack_metadata(obj, order, role, relationship):
    """Annotate existing builder-owned objects; create no display or geometry objects."""
    if obj is None:
        return
    if hasattr(obj, "PropertiesList"):
        if "AssemblyStackOrder" not in obj.PropertiesList:
            obj.addProperty("App::PropertyInteger", "AssemblyStackOrder", "Assembly")
        if "AssemblyStackRole" not in obj.PropertiesList:
            obj.addProperty("App::PropertyString", "AssemblyStackRole", "Assembly")
        if "AssemblyStackRelationship" not in obj.PropertiesList:
            obj.addProperty("App::PropertyString", "AssemblyStackRelationship", "Assembly")
    obj.AssemblyStackOrder = int(order)
    obj.AssemblyStackRole = str(role)
    obj.AssemblyStackRelationship = str(relationship)


def _set_parent_stack_order(parent):
    if hasattr(parent, "PropertiesList") and "FT17H_PhysicalStackOrder" not in parent.PropertiesList:
        parent.addProperty("App::PropertyString", "FT17H_PhysicalStackOrder", "Assembly")
    parent.FT17H_PhysicalStackOrder = " -> ".join(PHYSICAL_STACK_ORDER)


DEFAULT_STACK_PARAMETERS = {
    "bullet_behind_throat": {
        "value": -2.5, "unit": "mm", "status": "preliminary",
        "provenance": "Derived from motor-front datum, provisional dome cap height, dome clearance, support rear overlap and bullet length; positions bullet hornward of dome",
    },
    "supports_behind_throat": {
        "value": 1.5, "unit": "mm", "status": "preliminary",
        "provenance": "Derived from dome apex minus provisional positive dome clearance and support carrier-overlap extension",
    },
    "carrier_behind_throat": {
        "value": -0.5, "unit": "mm", "status": "preliminary",
        "provenance": "Derived so carrier annulus top face meets the support compound's actual upper BRep face, including its 0.3 mm carrier overlap; carrier pad extends hornward, away from dome",
    },
    "motor_front_behind_throat": {
        "value": 6.8, "unit": "mm", "status": "preliminary",
        "provenance": "Retains the current motor-front datum relative to horn throat independently of the phase-plug carrier; scaffold value, not measured",
    },
    "phase_plug_dome_clearance": {
        "value": 0.5, "unit": "mm", "status": "provisional_placeholder",
        "provenance": "Positive axial clearance seed between the rearmost phase-plug support extent and dome apex; selected to prevent contact while topology is reconstructed, not image-scaled or measured",
    },
}


def resolve_angular_registration(phase_plug_parameters=None,
                                motor_parameters=None):
    """Use the phase-plug support phase as the sole three-screw phase datum."""
    phase_plug_parameters = phase_plug_parameters or {}
    motor_parameters = dict(motor_parameters or {})
    phase = float(phase_plug_builder._value(
        phase_plug_parameters, "support_phase"
    ))
    supplied = motor_parameters.get("fixing_pattern_phase")
    if isinstance(supplied, dict):
        supplied = supplied.get("value")
    if supplied is not None and abs(float(supplied) - phase) > 1e-9:
        raise ValueError(
            "Motor fixing_pattern_phase is derived from phase_plug.support_phase; "
            "rotate the phase-plug arms and motor screws together"
        )
    motor_parameters["fixing_pattern_phase"] = {
        "value": phase,
        "unit": "deg",
        "status": "derived_from_phase_plug_support_phase",
        "provenance": (
            "Derived from the phase-plug builder's authoritative support_phase; "
            "three motor screw centres are coaxial with the three radial arms"
        ),
    }
    return phase, motor_parameters


def _stack_values(parameters, phase_plug_parameters=None,
                  voice_coil_parameters=None):
    parameters = parameters or {}
    phase_plug_parameters = phase_plug_parameters or {}
    voice_coil_parameters = voice_coil_parameters or {}
    values = {}
    for key, record in DEFAULT_STACK_PARAMETERS.items():
        supplied = parameters.get(key, record)
        merged = dict(record)
        if isinstance(supplied, dict):
            merged.update(supplied)
        elif supplied is not None:
            merged["value"] = supplied
        merged["value"] = float(merged["value"])
        values[key] = merged

    bullet_length = float(phase_plug_builder._value(
        phase_plug_parameters, "bullet_length"
    ))
    carrier_height = float(phase_plug_builder._value(
        phase_plug_parameters, "carrier_height"
    ))
    support_overlap = float(phase_plug_builder._value(
        phase_plug_parameters, "support_carrier_overlap"
    ))
    dome_height = float(voice_coil_builder._value(
        voice_coil_parameters, "dome_cap_height"
    ))
    motor_front = values["motor_front_behind_throat"]["value"]
    dome_apex = motor_front - dome_height
    support_plane = dome_apex - values["phase_plug_dome_clearance"]["value"] - support_overlap
    if "supports_behind_throat" not in parameters:
        if "bullet_behind_throat" in parameters:
            support_plane = (
                values["bullet_behind_throat"]["value"] + bullet_length
            )
            support_basis = (
                "Derived from explicit bullet_behind_throat plus bullet_length"
            )
        else:
            support_basis = (
                "Derived: motor_front_behind_throat %.4f - dome_cap_height %.4f "
                "- phase_plug_dome_clearance %.4f - support_carrier_overlap %.4f mm" %
                (motor_front, dome_height,
                 values["phase_plug_dome_clearance"]["value"], support_overlap)
            )
        values["supports_behind_throat"]["value"] = support_plane
        values["supports_behind_throat"]["provenance"] = support_basis
    if "bullet_behind_throat" not in parameters:
        values["bullet_behind_throat"]["value"] = (
            values["supports_behind_throat"]["value"] - bullet_length
        )
        values["bullet_behind_throat"]["provenance"] = (
            "Derived from supports_behind_throat %.4f mm minus bullet_length %.4f mm; "
            "bullet base meets radial-support datum" %
            (values["supports_behind_throat"]["value"], bullet_length)
        )
    if "carrier_behind_throat" not in parameters:
        values["carrier_behind_throat"]["value"] = (
            values["supports_behind_throat"]["value"] + support_overlap
            - carrier_height
        )
        values["carrier_behind_throat"]["provenance"] = (
            "Derived from support origin %.4f mm plus support_carrier_overlap %.4f mm "
            "minus carrier_height %.4f mm; carrier top face meets the actual support "
            "compound upper BRep face" %
            (values["supports_behind_throat"]["value"], support_overlap,
             carrier_height)
        )
    return values


def build(doc, front_case_parameters=None, phase_plug_parameters=None,
          stack_parameters=None, context=None):
    """Build and position the front acoustic stack in the assembly datum."""
    import FreeCAD as App

    context = context or {}
    phase_plug_parameters = dict(phase_plug_parameters or {})
    phase_support_phase, motor_parameters = resolve_angular_registration(
        phase_plug_parameters, context.get("motor_parameters") or {}
    )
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

    stack = _stack_values(
        stack_parameters, phase_plug_parameters,
        context.get("voice_coil_parameters") or {},
    )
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
    carrier_height = float(phase_plug_builder._value(
        phase_plug_parameters or {}, "carrier_height"
    ))
    support_overlap = float(phase_plug_builder._value(
        phase_plug_parameters or {}, "support_carrier_overlap"
    ))
    if abs((carrier_z + carrier_height) - (supports_z + support_overlap)) > 1e-7:
        raise ValueError("Phase-plug carrier top face must meet the support compound upper BRep face")

    # Preserve the phase plug's own established support_phase datum.
    # The motor fixing pattern is registered to these arms; it must not rotate
    # the phase plug to accommodate the screw pattern.
    phase_parameters_for_build = dict(phase_plug_parameters or {})

    phase_handle = phase_plug_builder.build(
        doc,
        parameters=phase_parameters_for_build,
        context={"parent": parent, "placements": phase_placements},
    )

    # Keep the user-defined stack roles explicit: the phase-plug ring is the
    # forward ring in the horn-to-motor retention chain; the cardboard
    # dome/voice-coil carrier remains seated in motor-front recess B. The
    # dome cap projects hornward from its skirt datum; the coil extends
    # rearwards from that same datum into the motor magnetic gap. These
    # nested/shared-plane relationships are not exploded-view offsets.
    carrier_z = float(phase_placements["phase_plug_carrier"].Base.z)
    carrier_top_z = carrier_z + float(phase_plug_builder._value(
        phase_plug_parameters or {}, "carrier_height"
    ))
    motor_placement = context.get("motor_placement")
    if motor_placement is None:
        motor_placement = App.Placement(
            App.Vector(0, 0, throat_z + stack["motor_front_behind_throat"]["value"]),
            App.Rotation(),
        )
    motor_front_z = float(motor_placement.Base.z)

    surround_parameters = context.get("surround_parameters") or {}
    # The PCB retaining screw is a distinct fourth receiver, not one of the
    # three phase-plug/motor-fixing screws. Derive its centre from the paired
    # PCB builder and transform it through the actual case and motor placements.
    terminal_layout = terminal_pcb_builder.resolve_parameters(
        context.get("terminal_pcb_parameters") or {},
        front_case_parameters or {},
    )
    terminal_board_centre = App.Vector(*terminal_layout["board_centre"])
    terminal_screw_global = case_placements["front_case"].multVec(terminal_board_centre)
    terminal_screw_motor_local = motor_placement.inverse().multVec(terminal_screw_global)
    terminal_screw_xy = (terminal_screw_motor_local.x, terminal_screw_motor_local.y)
    motor_handle = motor_builder.build(
        doc, parameters=motor_parameters,
        context={
            "parent": parent, "placement": motor_placement,
            "terminal_retaining_screw_centre_xy": terminal_screw_xy,
        },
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
    # Record the user's physical retention/interface order on the existing
    # component objects. This is semantic assembly metadata, not additional
    # display offsets or a claim that nested parts occupy disjoint Z intervals.
    horn_object = case_handle["objects"].get("horn_passage")
    phase_ring_body = phase_handle["objects"].get("phase_plug_carrier")
    phase_assembly_object = phase_handle["objects"].get("phase_plug_assembly")
    cardboard_carrier_object = surround_handle["objects"].get("carrier_surround")
    dome_object = voice_coil_handle["objects"].get("dome")
    former_object = voice_coil_handle["objects"].get("former")
    winding_object = voice_coil_handle["objects"].get("winding_envelope")
    motor_face_object = motor_handle["objects"].get("front_plate")

    _set_stack_metadata(
        horn_object, 1, "Horn / waveguide",
        "First acoustic component; receives the phase-plug ring at the throat."
    )
    for phase_object in (phase_ring_body, phase_assembly_object):
        _set_stack_metadata(
            phase_object, 2, "Phase-plug ring / support assembly",
            "Forward ring/support group between horn and cardboard dome/voice-coil carrier."
        )
    _set_stack_metadata(
        cardboard_carrier_object, 3, "Cardboard dome / voice-coil carrier",
        "Annular cardboard carrier seats in the motor-front recess around the dome skirt; it is clamped by the three rear-entry motor screws whose heads bear on the rear-facing motor-plate side and whose shanks project forward (-Z) through the motor face. The phase-plug ring retains the stack from the horn-facing side."
    )
    _set_stack_metadata(
        dome_object, 4, "Dome",
        "Dome skirt seats to the cardboard carrier; convex cap projects hornward (-Z)."
    )
    for coil_object in (former_object, winding_object):
        _set_stack_metadata(
            coil_object, 5, "Voice coil",
            "Former and winding extend rearwards (+Z) from the dome skirt into the motor magnetic gap."
        )
    _set_stack_metadata(
        motor_face_object, 6, "Motor face",
        "Rear support datum for the voice-coil magnetic gap; owns the carrier recess, three rear-facing counterbored motor-fixing screw seats, and the separate central blind threaded receiver for the terminal PCB retaining screw. The three motor-fixing screw shanks project forward (-Z) toward the horn/front case."
    )
    _set_parent_stack_order(parent)

    acoustic_model = phase_plug_acoustic_model.resolve_model(
        case_handle.get("parameters") or front_case_parameters or front_case_builder.DEFAULT_PARAMETERS,
        phase_plug_parameters=phase_plug_parameters,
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
            "phase_plug_carrier_support_joint",
            "motor_carrier_surround_locating_recess",
            "voice_coil_former_magnetic_gap_fit",
        ),
        "reference_placements": dict(case_placements),
        "throat_global_z": throat_z,
        "carrier_top_global_z": carrier_top_z,
        "motor_front_global_z": motor_front_z,
        "motor_placement": motor_placement,
        "phase_plug_placements": dict(phase_placements),
        "angular_registration": {
            "authoritative_parameter": "phase_plug.support_phase",
            "phase_deg": phase_support_phase,
            "motor_fixing_pattern_phase_deg": motor_handle["parameters"].get(
                "fixing_pattern_phase", phase_support_phase
            ),
            "relationship": "motor screws coaxial with phase-plug radial arms",
        },
        "stack_parameters": stack,
        "acoustic_model": acoustic_model,
        "placement_status": (
            "explicit_caller_placements" if explicit_phase_placements
            else "derived_connected_joint_placements"
        ),
        "physical_stack_order": PHYSICAL_STACK_ORDER,
        "physical_stack_relations": PHYSICAL_STACK_RELATIONS,
        "evidence_boundary": (
            "The phase-plug bullet, radial supports and carrier ring form a forward assembly located from the dome apex with a positive provisional axial clearance. The phase-plug carrier is separate from the cardboard carrier-surround/motor clamp datum. Motor-front and dome dimensions remain preliminary; the calculated clearance is a construction placeholder, not measured physical fit."
        ),
    }
