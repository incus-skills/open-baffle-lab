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
        "pattern_radius": v["hidden_screw_pattern_radius"],
        "head_diameter": v["hidden_screw_head_diameter"],
        "head_height": v["hidden_screw_head_height"],
        "shank_diameter": v["hidden_screw_shank_diameter"],
        "length": v["hidden_screw_length"],
        "counterbore_depth": v["hidden_screw_counterbore_depth"],
        "drive": "Phillips crosshead",
        "candidate_standard": "ISO 7045-style pan head, M2.5 candidate",
        "geometry_state": "provisional_parametric_screw_solids",
    }


def _candidate_screw(Part, App, x, y, v):
    """Build a pan-head/shank envelope with a simplified recessed Phillips cross."""
    head_bottom = v["motor_parameters"]["front_plate_depth"] - v["counterbore_depth"]
    head_top = head_bottom + v["head_height"]
    shank_length = v["length"] - v["head_height"]
    shank = Part.makeCylinder(
        v["shank_diameter"] / 2.0, shank_length,
        App.Vector(x, y, head_bottom - shank_length),
    )
    head = Part.makeCylinder(
        v["head_diameter"] / 2.0, v["head_height"],
        App.Vector(x, y, head_bottom),
    )
    # Visual cross recess only; not a standards-accurate Phillips bit profile.
    slot_depth = min(0.55, v["head_height"] * 0.35)
    slot_width = v["head_diameter"] * 0.13
    slot_length = v["head_diameter"] * 0.66
    slot_a = Part.makeBox(
        slot_length, slot_width, slot_depth + 0.02,
        App.Vector(x - slot_length / 2.0, y - slot_width / 2.0, head_top - slot_depth),
    )
    slot_b = Part.makeBox(
        slot_width, slot_length, slot_depth + 0.02,
        App.Vector(x - slot_width / 2.0, y - slot_length / 2.0, head_top - slot_depth),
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
    obj.Label = "Three concealed motor screws — Phillips crosshead, provisional M2.5 candidates"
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
    set_string("HostFeatureOwnership", "MotorFrontPlate owns the matching through-bores and counterbored seats; screw solids remain separate")
    set_string("EngagementStatus", "Under-head length is provisional; motor substrate thread and engagement are not modelled")
    set_string("ModelBoundary", "Candidate fastener solids only; no thread helix, standards-accurate recess, or verified catalogue geometry")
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
