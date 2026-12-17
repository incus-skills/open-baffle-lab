"""Three concealed Phillips crosshead motor-front screw candidates.

MotorFrontPlate owns the matching through-bores and recessed head seats.
These are separate parametric screw solids for assembly/exploded presentation.
Dimensions are provisional candidate envelopes, not physical measurements or
verified Fasteners Workbench catalogue geometry. ISO 7045-style Phillips
pan-head M2.5 is a candidate identity only; exact standard, thread, drive
dimensions and engagement remain open. Four flange screws are separate.
"""
COMPONENT_ID = "fasteners"


def resolve_parameters(parameters=None):
    from ft17h.components import motor
    parameters = parameters or {}
    v = motor.resolve_parameters(parameters.get("motor_parameters") or {})
    return {
        "motor_parameters": v,
        "location_count": len(motor.hidden_screw_centres(v)),
        "centres": motor.hidden_screw_centres(v),
        "pattern_radius": v["fixing_pattern_radius"],
        "pattern_phase": v["fixing_pattern_phase"],
        "head_diameter": v["hidden_screw_head_diameter"],
        "head_height": v["hidden_screw_head_height"],
        "shank_diameter": v["hidden_screw_shank_diameter"],
        "length": v["hidden_screw_length"],
        "counterbore_depth": v["hidden_screw_counterbore_depth"],
        "counterbore_z_interval": (
            v["front_plate_depth"] - v["hidden_screw_counterbore_depth"],
            v["front_plate_depth"],
        ),
        "head_entry_face": "rear-facing motor-plate plane, local Z=front_plate_depth",
        "shank_axis_direction": "-Z forward through motor face toward horn/front-case stack",
        "head_z_interval": (
            v["front_plate_depth"] - v["hidden_screw_head_height"],
            v["front_plate_depth"],
        ),
        "shank_z_interval": (
            v["front_plate_depth"] - v["hidden_screw_head_height"] - v["hidden_screw_length"],
            v["front_plate_depth"] - v["hidden_screw_head_height"],
        ),
        "drive": "Phillips crosshead",
        "candidate_standard": "ISO 7045-style pan head, M2.5 candidate",
        "geometry_state": "provisional_parametric_screw_solids",
    }


def _candidate_screw(Part, App, x, y, v):
    """Build a rear-entry Phillips screw with its shank running forward (-Z).

    The screw head bears against the rear-facing motor-plate plane at
    local Z=front_plate_depth. Its under-head shank extends in -Z through
    the motor face toward the cardboard carrier / phase-plug / horn stack.
    """
    head_front = v["front_plate_depth"] - v["hidden_screw_head_height"]
    head_back = v["front_plate_depth"]
    shank_tip = head_front - v["hidden_screw_length"]

    # The parameter is explicitly an under-head length, not total screw length.
    # Part.makeCylinder extends in +Z from its base, so its base is the
    # forward tip and its top meets the underside of the rear-facing head.
    shank = Part.makeCylinder(
        v["hidden_screw_shank_diameter"] / 2.0,
        v["hidden_screw_length"],
        App.Vector(x, y, shank_tip),
    )
    head = Part.makeCylinder(
        v["hidden_screw_head_diameter"] / 2.0,
        v["hidden_screw_head_height"],
        App.Vector(x, y, head_front),
    )

    # Simplified Phillips cross opens on the rear-facing (+Z) head surface.
    # This remains a visual candidate, not a standards-accurate drive profile.
    slot_depth = min(0.55, v["hidden_screw_head_height"] * 0.35)
    slot_width = v["hidden_screw_head_diameter"] * 0.13
    slot_length = v["hidden_screw_head_diameter"] * 0.66
    slot_a = Part.makeBox(
        slot_length, slot_width, slot_depth + 0.02,
        App.Vector(
            x - slot_length / 2.0, y - slot_width / 2.0,
            head_back - slot_depth,
        ),
    )
    slot_b = Part.makeBox(
        slot_width, slot_length, slot_depth + 0.02,
        App.Vector(
            x - slot_width / 2.0, y - slot_length / 2.0,
            head_back - slot_depth,
        ),
    )
    return shank.fuse(head).cut(slot_a.fuse(slot_b))


def build(doc, parameters=None, context=None):
    """Create three independently visible provisional Phillips screw solids."""
    import FreeCAD as App
    import Part
    parameters = parameters or {}
    context = context or {}
    v = resolve_parameters(parameters)
    screw_parameters = v["motor_parameters"]
    screws = [
        _candidate_screw(Part, App, x, y, screw_parameters)
        for x, y in v["centres"]
    ]
    obj = doc.getObject("MotorHiddenPhillipsScrews")
    if obj is None:
        obj = doc.addObject("Part::Feature", "MotorHiddenPhillipsScrews")
    elif obj.TypeId != "Part::Feature":
        raise TypeError("MotorHiddenPhillipsScrews exists but is not a Part::Feature")
    obj.Shape = Part.makeCompound(screws)
    obj.Label = "Three motor-fixing Phillips screws — heads face motor rear, shanks point forward toward horn (provisional)"
    parent = context.get("parent")
    if parent is not None and obj not in parent.Group:
        parent.addObject(obj)
    if "placement" in context:
        obj.Placement = context["placement"]

    def set_string(name, value, group="Evidence"):
        if name not in obj.PropertiesList:
            obj.addProperty("App::PropertyString", name, group)
        setattr(obj, name, str(value))

    set_string("ComponentID", COMPONENT_ID, "Component")
    set_string("BuilderSource", "ft17h.components.fasteners")
    set_string("GeometryStatus", "Three separate parametric screw solids with simplified Phillips cross recesses; provisional candidate envelopes")
    set_string("FastenerIdentityStatus", "ISO 7045-style Phillips pan-head M2.5 candidate only; Fasteners Workbench catalogue substitution and exact physical identity remain pending")
    set_string("DriveType", "Phillips crosshead — confirmed user requirement")
    set_string("HostFeatureOwnership", "MotorFrontPlate owns rear-facing Z=front_plate_depth counterbores and through-bores; separate screw solids seat from the motor-rear side")
    set_string("EngagementStatus", "Head bears on the rear-facing motor-plate plane; shank runs -Z forward through the motor face toward the horn/front-case stack. Under-head length is provisional; receiving thread and engagement remain unresolved")
    set_string("HeadSeatEntryFace", "rear-facing MotorFrontPlate side, local Z=front_plate_depth")
    set_string("ScrewAxisDirection", "-Z forward from motor rear toward horn/front-case")
    set_string("PatternRegistrationSource", "Three larger photographed motor fixing points registered relative to four drawing-defined Ø76 PCD flange holes; radius 24.7 mm / phase 84.2 deg +Y-up, image-derived preliminary")
    set_string("ModelBoundary", "Candidate fastener solids only; rear-facing Phillips head at local Z=front_plate_depth with shank extending -Z toward horn/front-case; no thread helix, standards-accurate recess, or verified catalogue geometry")
    for key in ("hidden_screw_clearance_bore_diameter", "hidden_screw_counterbore_diameter",
                "hidden_screw_counterbore_depth", "hidden_screw_head_diameter",
                "hidden_screw_head_height", "hidden_screw_shank_diameter", "hidden_screw_length"):
        set_string("Parameter_" + key, v["motor_parameters"][key])
    doc.recompute()
    return {
        "component_id": COMPONENT_ID, "object": obj,
        "interfaces": ("motor_hidden_fastener_joint",),
        "references": {"centres": v["centres"]},
        "geometry_state": v["geometry_state"], "parameters": v,
    }
