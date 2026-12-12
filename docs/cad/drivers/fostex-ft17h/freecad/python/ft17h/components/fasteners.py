"""Reference-only FT17H hidden-fastener location component.

This builder deliberately creates datum vertices, not screw solids or holes.
The three locations are supplied by the motor-owned fixing-pattern parameters;
fastener identity, head form, shank, thread, engagement and host seats remain
unresolved. Host components continue to own their own hole features.
"""
COMPONENT_ID = "fasteners"


def resolve_parameters(parameters=None):
    """Resolve the motor-owned fixing pattern without inventing fastener data."""
    from ft17h.components import motor

    parameters = parameters or {}
    motor_parameters = parameters.get("motor_parameters") or {}
    resolved_motor = motor.resolve_parameters(motor_parameters)
    centres = motor.fixing_pattern_centres(resolved_motor)
    return {
        "motor_parameters": resolved_motor,
        "centres": centres,
        "location_count": len(centres),
        "geometry_state": "reference_locations_only",
        "fastener_identity": None,
        "hole_geometry": None,
    }


def build(doc, parameters=None, context=None):
    """Create/update three zero-dimensional fixing-location references.

    The reference points share the motor component's local XY frame and
    receive the same assembly placement. No screw dimensions are assumed.
    """
    import FreeCAD as App
    import Part

    parameters = parameters or {}
    context = context or {}
    resolved = resolve_parameters(parameters)
    vertices = [
        Part.Vertex(App.Vector(x, y, 0))
        for x, y in resolved["centres"]
    ]
    shape = Part.makeCompound(vertices)

    obj = doc.getObject("MotorHiddenFastenerLocations")
    if obj is None:
        obj = doc.addObject("Part::Feature", "MotorHiddenFastenerLocations")
    elif obj.TypeId != "Part::Feature":
        raise TypeError(
            "MotorHiddenFastenerLocations exists but is not a Part::Feature"
        )
    obj.Shape = shape
    obj.Label = "Three hidden motor-fixing locations — references only"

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
    set_string(
        "GeometryStatus",
        "Three reference vertices only; photographic head/aperture correspondence is a candidate; no screw solids, bores or seats created",
    )
    set_string(
        "LocationProvenance",
        "Motor-owned three-point pattern; approximate image-registration radius "
        "and phase inherited. Bare-drive fastener heads and three larger front-case "
        "apertures show a candidate visual correspondence across separate images; "
        "no common-datum registration or physical confirmation has been made.",
    )
    set_string(
        "FastenerIdentityStatus",
        "Unresolved; no size, family, head type, thread or engagement inferred",
    )
    set_string(
        "HostFeatureOwnership",
        "Mating host components own their own through-holes, counterbores, "
        "threads and seating features",
    )
    set_string(
        "ModelBoundary",
        "Reference-only locations for the three hidden motor-to-case fixing "
        "interfaces; not physical fastener geometry",
    )
    for key, value in resolved["motor_parameters"].items():
        set_string("MotorParameter_" + key, value, "Inherited motor pattern")

    doc.recompute()
    return {
        "component_id": COMPONENT_ID,
        "object": obj,
        "interfaces": ("motor_hidden_fastener_joint",),
        "references": {"centres": resolved["centres"]},
        "geometry_state": resolved["geometry_state"],
        "parameters": resolved["motor_parameters"],
    }
