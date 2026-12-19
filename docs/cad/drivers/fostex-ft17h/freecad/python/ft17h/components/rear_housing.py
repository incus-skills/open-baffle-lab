"""FT17H rear-housing shell builder extracted from the integrated macro.

The shell is constructed in local coordinates (rear shell front datum Z=0).
The assembly orchestrator supplies its physical placement relative to the
flange datum. The provisional wall and raster-derived cap station remain
explicit parameters.
"""
COMPONENT_ID = "rear_housing"
DEFAULT_PARAMETERS = {
    "outer_radius": {"value": 31.25, "unit": "mm", "status": "drawing_specified",
                     "provenance": "Integrated macro; Ø62.5 mm envelope reference"},
    "cylinder_length": {"value": 17.0, "unit": "mm", "status": "derived",
                        "provenance": "Integrated macro stations: Z=23.5 to Z=40.5"},
    "cap_radius": {"value": 25.5, "unit": "mm", "status": "preliminary",
                   "provenance": "Raster-derived provisional rear cap radius"},
    "cone_length": {"value": 1.0, "unit": "mm", "status": "preliminary",
                    "provenance": "Integrated macro: rear face Z=41.5 minus cone start Z=40.5"},
    "wall_thickness": {"value": 1.0, "unit": "mm", "status": "preliminary",
                       "provenance": "Established modelling seed; not a measured manufactured wall"},
    "rear_concentric_feature_diameter": {
        "value": 51.0, "unit": "mm", "status": "user_confirmed",
        "provenance": "User-confirmed diameter of the concentric circular rear feature visible in the side elevation; circular topology also observed in Library drawing fostex_FT17H.png.",
    },
    "rear_concentric_feature_projection": {
        "value": 2.0, "unit": "mm", "status": "user_confirmed",
        "provenance": "User-confirmed axial projection beyond the rear-case surface; exact internal section remains unresolved.",
    },
}


def _record(parameters, key):
    record = dict(DEFAULT_PARAMETERS[key])
    supplied = parameters.get(key)
    if isinstance(supplied, dict):
        record.update(supplied)
    elif supplied is not None:
        record["value"] = supplied
    return record


def _value(parameters, key):
    return _record(parameters, key)["value"]


def _set_string_property(obj, name, value, group="Evidence"):
    if name not in obj.PropertiesList:
        obj.addProperty("App::PropertyString", name, group)
    setattr(obj, name, str(value))


def build(doc, parameters=None, context=None):
    """Create/update rear shell in doc and return its Part::Feature handle."""
    import FreeCAD as App
    import Part

    parameters = parameters or {}
    context = context or {}
    radius = float(_value(parameters, "outer_radius"))
    cylinder_length = float(_value(parameters, "cylinder_length"))
    cap_radius = float(_value(parameters, "cap_radius"))
    cone_length = float(_value(parameters, "cone_length"))
    wall = float(_value(parameters, "wall_thickness"))
    rear_feature_diameter = float(_value(parameters, "rear_concentric_feature_diameter"))
    rear_feature_projection = float(_value(parameters, "rear_concentric_feature_projection"))

    if min(radius, cylinder_length, cap_radius, cone_length, wall,
           rear_feature_diameter, rear_feature_projection) <= 0:
        raise ValueError("Rear-housing dimensions must be positive")
    if cap_radius >= radius or wall >= min(radius, cap_radius):
        raise ValueError("Rear-housing cap radius/wall thickness is invalid")

    # Preserve the integrated macro's outer cylinder + tapered cap and
    # inner cylinder + slightly overrun inner cone boolean construction.
    outer_cylinder = Part.makeCylinder(
        radius, cylinder_length, App.Vector(0, 0, 0), App.Vector(0, 0, 1)
    )
    outer_cone = Part.makeCone(
        radius, cap_radius, cone_length,
        App.Vector(0, 0, cylinder_length), App.Vector(0, 0, 1)
    )
    outer = outer_cylinder.fuse(outer_cone)

    inner_cylinder = Part.makeCylinder(
        radius - wall, cylinder_length + 0.2,
        App.Vector(0, 0, -0.1), App.Vector(0, 0, 1)
    )
    inner_cone = Part.makeCone(
        radius - wall, cap_radius - wall, cone_length + 0.2,
        App.Vector(0, 0, cylinder_length), App.Vector(0, 0, 1)
    )
    inner = inner_cylinder.fuse(inner_cone)
    shell = outer.cut(inner)

    feature = doc.getObject("RearHousingOuterEnvelope")
    if feature is None:
        feature = doc.addObject("Part::Feature", "RearHousingOuterEnvelope")
    elif feature.TypeId != "Part::Feature":
        raise TypeError("RearHousingOuterEnvelope exists but is not a Part::Feature")
    parent = context.get("parent")
    if parent is not None and feature not in parent.Group:
        parent.addObject(feature)

    feature.Label = "Rear motor housing — hollow tapered shell, %.3g mm wall placeholder" % wall
    feature.Shape = shell
    if "placement" in context:
        feature.Placement = context["placement"]

    _set_string_property(feature, "ComponentID", COMPONENT_ID, "Component")
    _set_string_property(feature, "BuilderSource",
                         "build_ft17h_component_assembly.FCMacro / RearHousingOuterEnvelope")
    _set_string_property(feature, "EvidenceStatus",
                         "Ø62.5 mm and 38.5 mm rear depth are drawing references; cap station/radius raster-derived")
    _set_string_property(feature, "WallThicknessStatus",
                         "%.3f mm parameterised placeholder; not a measured manufactured thickness" % wall)
    _set_string_property(feature, "ModelBoundary",
                         "Visible hollow rear housing shell; the concentric rear projection is a separately identified envelope; motor internals and rear closure details remain approximate")
    _set_string_property(feature, "LocalDatum",
                         "Local Z=0 at shell front; assembly places this datum at integrated macro Z=23.5 mm")

    for key in DEFAULT_PARAMETERS:
        record = _record(parameters, key)
        prefix = "Parameter_" + key
        _set_string_property(feature, prefix + "_Value", record.get("value"))
        _set_string_property(feature, prefix + "_Unit", record.get("unit", ""))
        _set_string_property(feature, prefix + "_Status", record.get("status", ""))
        _set_string_property(feature, prefix + "_Provenance", record.get("provenance", ""))

    # The user-identified circular rear feature is kept as its own object.
    # It is a cylindrical envelope only: its internal bore/closure profile is
    # unresolved, so the provisional solid does not assert hidden construction.
    rear_feature = doc.getObject("RearHousingConcentricRearFeature")
    if rear_feature is None:
        rear_feature = doc.addObject("Part::Feature", "RearHousingConcentricRearFeature")
    elif rear_feature.TypeId != "Part::Feature":
        raise TypeError("RearHousingConcentricRearFeature exists but is not a Part::Feature")
    if parent is not None and rear_feature not in parent.Group:
        parent.addObject(rear_feature)
    rear_feature.Label = "Concentric rear-case projection — Ø%.3g × %.3g mm" % (
        rear_feature_diameter, rear_feature_projection
    )
    rear_feature.Shape = Part.makeCylinder(
        rear_feature_diameter / 2.0, rear_feature_projection,
        App.Vector(0, 0, cylinder_length + cone_length),
        App.Vector(0, 0, 1),
    )
    if "placement" in context:
        rear_feature.Placement = context["placement"]
    _set_string_property(rear_feature, "ComponentID", "rear_concentric_feature", "Component")
    _set_string_property(rear_feature, "EvidenceStatus",
                         "User-confirmed Ø51 mm diameter and 2 mm projection; internal section and material continuity unresolved")
    for key in ("rear_concentric_feature_diameter", "rear_concentric_feature_projection"):
        record = _record(parameters, key)
        prefix = "Parameter_" + key
        for suffix, value in (
            ("Value", record.get("value")), ("Unit", record.get("unit", "")),
            ("Status", record.get("status", "")), ("Provenance", record.get("provenance", "")),
        ):
            _set_string_property(rear_feature, prefix + "_" + suffix, value)

    doc.recompute()
    return {
        "component_id": COMPONENT_ID,
        "object": feature,
        "objects": {"rear_housing": feature, "rear_feature": rear_feature},
        "shape": feature,
        "interfaces": ("front_rear_case_joint",),
        "references": {"front_datum": App.Vector(0, 0, 0)},
        "parameters": {key: _value(parameters, key) for key in DEFAULT_PARAMETERS},
        "reference_placement": App.Placement(
            App.Vector(0, 0, 23.5), App.Rotation()
        ),
    }
