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


def _set_string_property(obj, name, value, group="Assembly"):
    if name not in obj.PropertiesList:
        obj.addProperty("App::PropertyString", name, group)
    setattr(obj, name, str(value))


def _join_front_horn_flange(doc, parent, flange_body, horn_body, App):
    """Create the single physical BRep from the two editable source builders.

    Source Bodies remain in the document as hidden construction inputs. The
    visible assembly member is their regenerated Boolean union; the source
    builders and their parameter/evidence records remain authoritative.
    """
    flange_shape = flange_body.Shape
    horn_shape = horn_body.Shape
    if (flange_shape.isNull() or not flange_shape.isValid() or
            horn_shape.isNull() or not horn_shape.isValid()):
        raise RuntimeError("Horn passage and mounting flange source BReps must be valid")
    common = flange_shape.common(horn_shape)
    if common.isNull() or float(common.Volume) <= 1e-7:
        raise RuntimeError(
            "Horn passage and mounting flange must have a positive-volume "
            "construction overlap before they can be joined"
        )
    joined_shape = flange_shape.fuse(horn_shape)
    if (joined_shape.isNull() or not joined_shape.isValid() or
            len(joined_shape.Solids) != 1):
        raise RuntimeError(
            "Integral horn-passage/mounting-flange BRep must be one valid solid"
        )
    joined = doc.getObject("FrontHornFlangeIntegral")
    if joined is None:
        joined = doc.addObject("Part::Feature", "FrontHornFlangeIntegral")
    if joined not in parent.Group:
        parent.addObject(joined)
    joined.Label = "Integral horn passage and mounting flange"
    joined.Shape = joined_shape
    joined.Placement = App.Placement(App.Vector(0, 0, 0), App.Rotation())
    _set_string_property(joined, "ComponentID", "front_horn_flange", "Component")
    _set_string_property(
        joined, "BuilderSource",
        "ft17h.assembly.driver / Boolean union of mounting_flange and horn_passage"
    )
    _set_string_property(
        joined, "SourceComponents",
        "mounting_flange; horn_passage; source builder Bodies retained hidden"
    )
    _set_string_property(
        joined, "JoinStatus",
        "One valid solid from a positive-volume BRep overlap; source parameters "
        "remain provisional where recorded and this is not physical validation"
    )
    for source in (flange_body, horn_body):
        view = getattr(source, "ViewObject", None)
        if view is not None:
            view.Visibility = False
    joined_view = getattr(joined, "ViewObject", None)
    if joined_view is not None:
        joined_view.Visibility = True
    return joined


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

    # The cover builder owns its profile; its own reference placement is the
    # flange mating datum. Build it first because its rear datum positions the
    # horn passage, which in turn defines the flange cone's actual upper rim.
    cover_context = {
        "parent": parent,
        "motor_parameters": component_parameters("motor"),
    }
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
    acoustic_context.setdefault("terminal_pcb_parameters", component_parameters("terminal_pcb"))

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

    # Resolve the mounting-flange cone from the same horn parameters and
    # placement that will be used by the front-acoustic-stack builder. This
    # prevents a duplicated or independently guessed rim station.
    horn_placement_z = float(front_case_placements["horn_passage"].Base.z)
    flange_handle = flange_builder.build(
        doc, parameters=component_parameters("mounting_flange"),
        context={
            "parent": parent,
            "motor_parameters": component_parameters("motor"),
            "horn_parameters": front_case_parameters,
            "horn_placement_z": horn_placement_z,
        },
    )

    acoustic_handle = acoustic_builder.build(
        doc,
        front_case_parameters=component_parameters("front_case"),
        phase_plug_parameters=component_parameters("phase_plug"),
        stack_parameters=component_parameters("front_acoustic_stack"),
        context=acoustic_context,
    )

    horn_source = acoustic_handle["components"]["front_case"]["objects"]["horn_passage"]
    joined_front = _join_front_horn_flange(
        doc, parent, flange_handle["body"], horn_source, App
    )
    flange_handle["joined_object"] = joined_front
    flange_handle["joined_sources"] = (flange_handle["body"], horn_source)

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
    seat_datum = flange_builder.motor_screw_seat_datum(
        component_parameters("mounting_flange"), motor_values,
        front_case_parameters, horn_placement_z
    )
    cone_surface_z = seat_datum["cone_surface_z_at_centre"]
    seat_top_z = seat_datum["seat_top_z"]
    head_seat_depth = float(motor_values["hidden_screw_counterbore_depth"])
    thread_engagement = float(motor_values["hidden_screw_thread_engagement"])
    under_head_length = float(motor_placement.Base.z) + thread_engagement - (seat_top_z + head_seat_depth)
    if under_head_length <= 0:
        raise ValueError("Motor screw receiving pilot lies forward of the cone head-bearing plane")
    # Reuse the motor builder's resolved phase, which the front acoustic
    # stack derives from phase_plug.support_phase. Do not independently reset
    # the visible screw solids to the motor component's raw input dictionary.
    fastener_motor_parameters = dict(
        acoustic_handle["components"]["motor"]["parameters"]
    )
    fastener_motor_parameters["hidden_screw_length"] = under_head_length
    fastener_handle = fastener_builder.build(
        doc,
        parameters={"motor_parameters": fastener_motor_parameters},
        context={"parent": parent, "placement": App.Placement(App.Vector(0, 0, seat_top_z), App.Rotation())},
    )

    doc.recompute()
    front_horn_flange_handle = {
        "component_id": "front_horn_flange",
        "body": joined_front,
        "source_objects": (flange_handle["body"], horn_source),
        "interfaces": ("integral_horn_passage_mounting_flange_joint",),
        "geometry_state": "derived_assembly_representation",
        "parameters": {
            "front_cone_interface": dict(
                flange_handle["references"]["front_cone_interface"]
            )
        },
    }
    components = {
        "mounting_flange": flange_handle,
        "front_horn_flange": front_horn_flange_handle,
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
        "front_horn_flange": [joined_front],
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
            "integral_horn_passage_mounting_flange_joint",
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
            "terminal_pcb_motor_retaining_screw_joint",
            "flange_mounting_fasteners",
        ),
        "placements": {
            "aluminium_cover": cover_placement,
            "front_horn_flange": joined_front.Placement,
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
            "terminal_pcb_retaining_screw_exact_identity_thread_form_and_engagement",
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
            "The horn passage and mounting flange are represented by one regenerated "
            "assembly-level Boolean-union BRep; their separate builder Bodies remain "
            "hidden source geometry. The motor hidden fasteners are provisional Phillips "
            "candidate solids; catalogue identity, thread and substrate engagement remain "
            "unresolved. No full-driver physical fit or collision validation is implied "
            "by successful composition."
        ),
    }
