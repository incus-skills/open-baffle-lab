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
        "head_entry_face": "horn-facing motor-front plane, local Z=0",
        "shank_axis_direction": "+Z rearwards into motor",
        "drive": "Phillips crosshead",
        "candidate_standard": "ISO 7045-style pan head, M2.5 candidate",
        "geometry_state": "provisional_parametric_screw_solids",
    }


def _candidate_screw(Part, App, x, y, v):
    """Build a front-entry Phillips head with its shank running rearwards (+Z).

    MotorFrontPlate's horn-facing face is local Z=0. The head is seated from
    that face into the front counterbore; the under-head shank starts at the
    rear of the head and extends in +Z into the motor substrate.
    """
    head_front = 0.0
    head_back = v["head_height"]
    # The parameter is explicitly an under-head length, not total screw length.
    shank_length = v["length"]
    shank = Part.makeCylinder(
        v["shank_diameter"] / 2.0, shank_length,
        App.Vector(x, y, head_back),
    )
    head = Part.makeCylinder(
        v["head_diameter"] / 2.0, v["head_height"],
        App.Vector(x, y, head_front),
    )
    # Simplified Phillips cross is open to the horn-facing Z=0 head surface.
    # This remains a visual candidate, not a standards-accurate drive profile.
    slot_depth = min(0.55, v["head_height"] * 0.35)
    slot_width = v["head_diameter"] * 0.13
    slot_length = v["head_diameter"] * 0.66
    slot_a = Part.makeBox(
        slot_length, slot_width, slot_depth + 0.02,
        App.Vector(x - slot_length / 2.0, y - slot_width / 2.0, head_front - 0.02),
    )
    slot_b = Part.makeBox(
        slot_width, slot_length, slot_depth + 0.02,
        App.Vector(x - slot_width / 2.0, y - slot_length / 2.0, head_front - 0.02),
    )
    return shank.fuse(head).cut(slot_a.fuse(slot_b))


def build(doc, parameters=None, context=None):
    """Create three independently visible provisional Phillips screw solids."""
    import FreeCAD as App
    import Part
    parameters = parameters or {}
    context = context or {}
    v = resolve_parameters(parameters)
    screws = [_candidate_screw(Part, App, x, y, v) for x, y in v["centres"]]
    obj = doc.getObject("MotorHiddenPhillipsScrews")
    if obj is None:
        obj = doc.addObject("Part::Feature", "MotorHiddenPhillipsScrews")
    elif obj.TypeId != "Part::Feature":
        raise TypeError("MotorHiddenPhillipsScrews exists but is not a Part::Feature")
    obj.Shape = Part.makeCompound(screws)
    obj.Label = "Three motor-front Phillips screws — heads face horn, shanks run rearwards (provisional)"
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
    set_string("HostFeatureOwnership", "MotorFrontPlate owns horn-facing Z=0 entry bores and counterbored head seats; screw solids remain separate")
    set_string("EngagementStatus", "Head bears at horn-facing local Z=0; shank runs +Z rearwards into the motor. Under-head length is provisional; motor substrate thread and engagement are not modelled")
    set_string("ModelBoundary", "Candidate fastener solids only; Phillips head at local Z=0 with shank +Z rearwards; no thread helix, standards-accurate recess, or verified catalogue geometry")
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
