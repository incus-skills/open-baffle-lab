"""Top-level FT17H driver assembly composition.

This module is the single composition boundary for the currently extracted
component builders. Component modules own their geometry; this module owns
only assembly grouping, placements, shared interface inputs and an explicit
record of interfaces that remain unresolved.

The front case is built exactly once by front_acoustic_stack. The terminal PCB
is then built from that same case parameter set and placement; do not call
front_case_terminal.build here because that helper independently builds a
second front-case instance.
"""

from ft17h.components import mounting_flange as flange_builder
from ft17h.components import aluminium_cover as cover_builder
from ft17h.components import rear_housing as rear_builder
from ft17h.components import terminal_pcb as pcb_builder
from ft17h.components import front_case as front_case_builder
from ft17h.components import fasteners as fastener_builder
from ft17h.components import motor as motor_builder
from ft17h.assembly import front_acoustic_stack as acoustic_builder


def build(doc, parameters=None, context=None):
    """Build the modular FT17H driver into one assembly parent.

    Parameters are grouped by component builder name. Context may supply a
    pre-existing parent, explicit placements, and the nested context accepted
    by the front acoustic stack. Unspecified dimensions remain the builders'
    labelled defaults; this function does not infer missing dimensions.
    """
    parameters = parameters or {}
    context = context or {}
    parent = context.get("parent")
    if parent is None:
        parent = doc.getObject("FT17H_DriverAssembly")
        if parent is None:
            parent = doc.addObject("App::Part", "FT17H_DriverAssembly")
        parent.Label = "Fostex FT17H — modular driver assembly"

    def component_parameters(name):
        return parameters.get(name) or {}

    # The flange establishes the assembly's front-face axial datum (Z=0).
    flange_handle = flange_builder.build(
        doc, parameters=component_parameters("mounting_flange"),
        context={"parent": parent, "motor_parameters": component_parameters("motor")},
    )

    # The cover builder owns its profile; its own reference placement is the
    # flange mating datum. An explicit caller placement takes precedence.
    cover_context = {"parent": parent}
    if "aluminium_cover" in (context.get("placements") or {}):
        cover_context["placement"] = context["placements"]["aluminium_cover"]
    cover_handle = cover_builder.build(
        doc, parameters=component_parameters("aluminium_cover"),
        context=cover_context,
    )
    cover_placement = (
        context.get("placements", {}).get("aluminium_cover")
        if context.get("placements") else None
    ) or cover_handle["reference_placement"]
    cover_handle["body"].Placement = cover_placement

    # This helper builds the front case/horn, phase-plug stack, motor,
    # carrier surround and voice-coil envelopes in one shared assembly.
    acoustic_context = dict(context.get("front_acoustic_context") or {})
    acoustic_context["parent"] = parent
    acoustic_context.setdefault("motor_parameters", component_parameters("motor"))
    acoustic_context.setdefault("surround_parameters", component_parameters("carrier_surround"))
    acoustic_context.setdefault("voice_coil_parameters", component_parameters("voice_coil"))

    # The drawing-defined 49.5 mm horn-mouth-to-rear-case distance governs.
    # The horn-mouth station is derived from the established rear-case datum;
    # its approximately 0.1 mm projection beyond the cover is calculated.
    # The former 1.0 mm user-confirmed projection is superseded and retained
    # only as historical evidence, not as an active placement constraint.
    import FreeCAD as App
    front_case_parameters = component_parameters("front_case")
    front_case_placements = dict(acoustic_context.get("front_case_placements") or {})
    flange_thickness = float(front_case_builder._value(
        front_case_parameters, "flange_thickness"
    ))
    horn_protrusion = float(front_case_builder._value(
        front_case_parameters, "horn_protrusion_from_cover"
    ))
    cover_height = float(cover_handle["parameters"]["cover_height"])
    cover_rear_face = cover_placement.multVec(App.Vector(0, 0, -cover_height))
    front_case_placements.setdefault(
        "front_case",
        App.Placement(App.Vector(0, 0, flange_thickness), App.Rotation())
    )
    front_case_placements.setdefault(
        "horn_passage",
        App.Placement(
            App.Vector(0, 0, cover_rear_face.z - horn_protrusion),
            App.Rotation(),
        )
    )
    acoustic_context["front_case_placements"] = front_case_placements

    acoustic_handle = acoustic_builder.build(
        doc,
        front_case_parameters=component_parameters("front_case"),
        phase_plug_parameters=component_parameters("phase_plug"),
        stack_parameters=component_parameters("front_acoustic_stack"),
        context=acoustic_context,
    )

    # Rear housing local Z=0 is registered to the established Z=23.5 mm
    # front/rear shell joint unless the caller supplies an explicit placement.
    rear_handle = rear_builder.build(
        doc, parameters=component_parameters("rear_housing"),
        context={"parent": parent},
    )
    rear_placement = (
        context.get("placements", {}).get("rear_housing")
        if context.get("placements") else None
    ) or rear_handle["reference_placement"]
    rear_object = rear_handle["object"]
    rear_object.Placement = rear_placement
    rear_feature_object = rear_handle.get("objects", {}).get("rear_feature")
    if rear_feature_object is not None:
        rear_feature_object.Placement = rear_placement

    # Pair the PCB with the exact front-case instance above. Do not rebuild
    # the case through front_case_terminal.build (which is a standalone pair).
    case_handle = acoustic_handle["components"]["front_case"]
    case_object = case_handle["objects"]["front_case"]
    case_placement = case_object.Placement
    pcb_handle = pcb_builder.build(
        doc,
        parameters=component_parameters("terminal_pcb"),
        case_parameters=component_parameters("front_case"),
        context={"parent": parent, "placement": case_placement},
    )

    # Three concealed screws start at the outer face of their cone-recessed
    # heads and run rearward into blind threaded pilots in the motor front plate.
    # Derive under-head length from the assembled cone and motor datums.
    motor_placement = acoustic_handle["motor_placement"]
    motor_values = motor_builder.resolve_parameters(component_parameters("motor"))
    flange_values = flange_handle["parameters"]
    cone_inner_radius = float(flange_values["cover_id"]) / 2.0
    cone_outer_radius = float(flange_values["cover_od"]) / 2.0
    screw_radius = float(motor_values["fixing_pattern_radius"])
    cone_height = float(flange_values["front_cone_height"])
    cone_surface_z = -cone_height + ((screw_radius - cone_inner_radius) / (cone_outer_radius - cone_inner_radius)) * cone_height
    head_radius = float(motor_values["hidden_screw_head_diameter"]) / 2.0
    seat_inner_radius = screw_radius - head_radius
    if seat_inner_radius <= cone_inner_radius:
        raise ValueError("Motor screw head seat overlaps the cone's central land")
    # Match the flange builder: locate the flat head face below the lowest
    # cone-surface station across the full head radius. The head is then
    # recessed behind the cover-mating envelope despite the sloped entry face.
    seat_top_z = -cone_height + ((seat_inner_radius - cone_inner_radius) / (cone_outer_radius - cone_inner_radius)) * cone_height
    head_seat_depth = float(motor_values["hidden_screw_counterbore_depth"])
    thread_engagement = float(motor_values["hidden_screw_thread_engagement"])
    under_head_length = float(motor_placement.Base.z) + thread_engagement - (seat_top_z + head_seat_depth)
    if under_head_length <= 0:
        raise ValueError("Motor screw receiving pilot lies forward of the cone head-bearing plane")
    fastener_motor_parameters = dict(component_parameters("motor"))
    fastener_motor_parameters["hidden_screw_length"] = under_head_length
    fastener_handle = fastener_builder.build(
        doc,
        parameters={"motor_parameters": fastener_motor_parameters},
        context={"parent": parent, "placement": App.Placement(App.Vector(0, 0, seat_top_z), App.Rotation())},
    )

    doc.recompute()
    components = {
        "mounting_flange": flange_handle,
        "aluminium_cover": cover_handle,
        "front_acoustic_stack": acoustic_handle,
        "rear_housing": rear_handle,
        "terminal_pcb": pcb_handle,
        "fasteners": fastener_handle,
    }
    # Stable presentation identities map to existing builder-owned objects.
    # This is an instance map only: it creates no geometry and does not alter
    # component ownership or assembled placements.
    front_case_objects = acoustic_handle["components"]["front_case"]["objects"]
    phase_objects = acoustic_handle["components"]["phase_plug"]["objects"]
    motor_objects = acoustic_handle["components"]["motor"]["objects"]
    surround_objects = acoustic_handle["components"]["carrier_surround"]["objects"]
    voice_objects = acoustic_handle["components"]["voice_coil"]["objects"]
    terminal_presentation_objects = [
        pcb_handle["objects"]["terminal_pcb"],
        pcb_handle["objects"]["terminal_contacts"],
    ] + [
        obj for obj in (
            pcb_handle["objects"].get("terminal_rivets"),
            pcb_handle["objects"].get("retaining_screw_reference"),
        ) if obj is not None
    ]
    presentation_objects = {
        "mounting_flange": [flange_handle["body"]],
        "aluminium_cover": [cover_handle["body"]],
        "front_case": [front_case_objects["front_case"]],
        "horn_passage": [front_case_objects["horn_passage"]],
        "rear_housing": [rear_handle["object"]] + (
            [rear_feature_object] if rear_feature_object is not None else []
        ),
        "phase_plug": [phase_objects["phase_plug_assembly"]],
        # Legacy subcomponent selectors resolve to the same unified part;
        # exploded presentations must move it only once via "phase_plug".
        "phase_plug_bullet": [phase_objects["phase_plug_assembly"]],
        "phase_plug_supports": [phase_objects["phase_plug_assembly"]],
        "phase_plug_carrier": [phase_objects["phase_plug_assembly"]],
        "motor": list(motor_objects.values()),
        # The detailed exploded view means the actual front plate, not the
        # whole motor component (which would obscure the carrier/former order).
        "motor_front": [motor_objects["front_plate"]],
        "carrier_surround": list(surround_objects.values()),
        "voice_coil": list(voice_objects.values()),
        "dome_voice_coil_former": [
            voice_objects["former"], voice_objects["dome"],
            voice_objects["winding_envelope"],
        ],
        "voice_coil_dome": [voice_objects["dome"]],
        # The winding envelope is a non-physical clearance representation;
        # keep it with the former rather than presenting it as another part.
        "voice_coil_former": [
            voice_objects["former"], voice_objects["winding_envelope"],
        ],
        "terminal_pcb": list(terminal_presentation_objects),
        "terminal_carrier_pcb": list(terminal_presentation_objects),
        "fasteners": [fastener_handle["object"]],
        "hidden_screws": [fastener_handle["object"]],
    }
    return {
        "component_id": "ft17h_driver_assembly",
        "parent": parent,
        "components": components,
        "presentation_objects": presentation_objects,
        "interfaces": (
            "flange_cover_mating",
            "cover_horn_case_relationship",
            "front_rear_case_joint",
            "horn_throat_phase_plug_relationship",
            "phase_plug_carrier_motor_surround_joint",
            "motor_carrier_surround_locating_recess",
            "voice_coil_former_magnetic_gap_fit",
            "front_case_terminal_cutout",
            "voice_coil_lead_terminal_route",
            "motor_hidden_fastener_joint",
            "flange_mounting_fasteners",
        ),
        "placements": {
            "aluminium_cover": cover_placement,
            "front_case": case_placement,
            "rear_housing": rear_placement,
            "rear_concentric_feature": (
                rear_feature_object.Placement if rear_feature_object is not None
                else rear_placement
            ),
            "motor": motor_placement,
            "terminal_pcb": pcb_handle["objects"]["terminal_pcb"].Placement,
            "terminal_cutout_azimuth_deg": pcb_handle["references"]["opening"]["azimuth_deg"],
            "terminal_contacts": pcb_handle["objects"]["terminal_contacts"].Placement,
            "terminal_rivets": pcb_handle["objects"].get(
                "terminal_rivets", pcb_handle["objects"]["terminal_contacts"]
            ).Placement,
            "terminal_retaining_screw_reference": pcb_handle["objects"].get(
                "retaining_screw_reference", pcb_handle["objects"]["terminal_pcb"]
            ).Placement,
        },
        "unresolved_interfaces": (
            "rear_motor_magnet_backplate_and_magnetic_circuit",
            "terminal_exact_stamped_profile_gauge_pads_solder_joints_and_lead_routing",
            "motor_hidden_fastener_exact_catalogue_identity_thread_form_and_material_engagement",
            "flange_counterbore_head_clearance_and_fastener_identity",
            "physical_seating_and_clearance_of_front_acoustic_clamp_stack",
        ),
        "evidence_boundary": (
            "Composition only: builders retain their own parameter records, "
            "evidence status and geometry. Provisional values remain valid "
            "construction inputs and are not claims of dimensional precision. "
            "The PCB is a preliminary carrier with separate riveted bent/splayed "
            "spade terminals and a retaining-screw centre reference; rivet diameter, "
            "metal gauge, stamped radii and electrical joints remain unresolved. "
            "The motor hidden fasteners are provisional Phillips candidate solids; catalogue identity, thread and substrate engagement remain unresolved. No "
            "full-driver physical fit or collision validation "
            "is implied by successful composition."
        ),
    }
