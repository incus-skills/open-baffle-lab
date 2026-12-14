"""FT17H aluminium-cover component builder.

Builds the separate annular cover from the lateral drawing's outward-falling
upper profile and its normal-offset underside. The flange-to-cover 0.8 mm
transition bevel belongs to the mounting flange, not this component.
"""
COMPONENT_ID = "aluminium_cover"
DEFAULT_PARAMETERS = {
    "cover_od": {"value": 65.0, "unit": "mm", "status": "drawing_specified",
                 "provenance": "Integrated macro; user-scaled orthogonal drawing measurement"},
    "cover_id": {"value": 41.5, "unit": "mm", "status": "preliminary",
                 "provenance": "Integrated macro; provisional mating interface derived from cover ID"},
    "cover_height": {"value": 7.1, "unit": "mm", "status": "drawing_specified",
                     "provenance": "Integrated macro; user-scaled drawing measurement"},
    "top_land_radial_width": {"value": 1.3, "unit": "mm", "status": "preliminary",
                              "provenance": "Raster-derived provisional top-land width"},
    "cover_wall_thickness": {"value": 0.5, "unit": "mm", "status": "provisional_placeholder",
                             "provenance": "User-requested provisional aluminium sheet thickness; no physical measurement supplied."},
    "cover_seat_offset": {"value": -0.8, "unit": "mm", "status": "derived",
                          "provenance": "Integrated macro cover placement; negative of user-confirmed 0.8 mm flange transition height"},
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
    """Create/update the cover Body in doc; assembly placement is external."""
    import FreeCAD as App
    import Part
    import Sketcher  # noqa: F401 - native FreeCAD sketch support

    parameters = parameters or {}
    context = context or {}
    outer_diameter = float(_value(parameters, "cover_od"))
    inner_diameter = float(_value(parameters, "cover_id"))
    height = float(_value(parameters, "cover_height"))
    top_land = float(_value(parameters, "top_land_radial_width"))
    wall = float(_value(parameters, "cover_wall_thickness"))

    if min(outer_diameter, inner_diameter, height, top_land, wall) <= 0:
        raise ValueError("Cover dimensions must be positive")
    if inner_diameter >= outer_diameter:
        raise ValueError("Cover ID must be smaller than OD")
    if inner_diameter / 2.0 + top_land >= outer_diameter / 2.0:
        raise ValueError("Top land must remain inside the cover outer radius")

    body = doc.getObject("AluminiumCover")
    if body is None:
        body = doc.addObject("PartDesign::Body", "AluminiumCover")
    elif body.TypeId != "PartDesign::Body":
        raise TypeError("AluminiumCover exists but is not a PartDesign::Body")
    parent = context.get("parent")
    if parent is not None and body not in parent.Group:
        parent.addObject(body)

    # Remove only this builder's prior feature history, retaining Body identity
    # and any assembly-level placement already assigned to it.
    for child in reversed(list(body.Group)):
        doc.removeObject(child.Name)

    body.Label = "Aluminium cover — Ø%.3g / Ø%.3g, %.3g mm axial section" % (
        outer_diameter, inner_diameter, height
    )
    sketch = body.newObject("Sketcher::SketchObject", "CoverSection")
    sketch.Label = "Cover section — outward-falling profile and 0.5 mm provisional normal offset"
    sketch.Placement = App.Placement(
        App.Vector(0, 0, 0), App.Rotation(App.Vector(1, 0, 0), 90)
    )
    inner_radius = inner_diameter / 2.0
    outer_radius = outer_diameter / 2.0
    top_radius = inner_radius + top_land
    # The lateral drawing shows the cover's upper surface falling outward
    # from the inner horn-mouth boundary to the Ø65 outer edge. The previous
    # profile put that full-length slope on the underside and left the upper
    # face flat across the whole radial span: its meridian was reversed.
    #
    # Keep the existing drawing-derived 7.1 mm station, provisional 1.3 mm
    # inner return land and provisional 0.5 mm normal wall thickness. The
    # underside is a parallel normal offset of the outward-falling upper
    # slope; the short inner return remains a distinct profile station.
    slope_dr = outer_radius - top_radius
    slope_dz = -height
    slope_length = (slope_dr * slope_dr + slope_dz * slope_dz) ** 0.5
    normal_r = -slope_dz / slope_length
    normal_z = -slope_dr / slope_length
    offset_outer = (
        outer_radius + wall * normal_r,
        -height + wall * normal_z,
    )
    offset_inner = (
        top_radius + wall * normal_r,
        wall * normal_z,
    )
    points = [
        (inner_radius, 0.0),
        (outer_radius, -height),
        offset_outer,
        offset_inner,
        (inner_radius, -wall),
    ]
    for index, point in enumerate(points):
        following = points[(index + 1) % len(points)]
        sketch.addGeometry(
            Part.LineSegment(
                App.Vector(point[0], point[1], 0),
                App.Vector(following[0], following[1], 0)
            ), False
        )
    doc.recompute()

    revolution = body.newObject("PartDesign::Revolution", "CoverRevolution")
    revolution.Profile = sketch
    revolution.ReferenceAxis = (sketch, ["V_Axis"])
    revolution.Angle = 360.0
    doc.recompute()
    sketch.Visibility = False
    revolution.Visibility = True

    if "placement" in context:
        body.Placement = context["placement"]

    _set_string_property(body, "ComponentID", COMPONENT_ID, "Component")
    _set_string_property(body, "BuilderSource",
                         "build_ft17h_component_assembly.FCMacro / AluminiumCover")
    _set_string_property(body, "DimensionStatus",
                         "Ø%.3f OD, Ø%.3f ID, %.3f mm axial height: user-scaled drawing measurements"
                         % (outer_diameter, inner_diameter, height))
    _set_string_property(body, "ExternalBevelStatus",
                         "Main cover contour retained as separate raster-derived profile; detailed radial station provisional")
    _set_string_property(body, "TopLandStatus",
                         "%.3f mm radial width is raster-derived provisional" % top_land)
    _set_string_property(body, "ModelBoundary",
                         "Separate annular sloping cover; outward-falling upper meridian and parallel normal-offset underside; no cup wall or independent base")
    _set_string_property(body, "MatingPositionStatus",
                         "Underside bond face mates to the mounting-flange/bevel surface belonging to the separately built horn; assembly placement is external")

    for key in DEFAULT_PARAMETERS:
        record = _record(parameters, key)
        prefix = "Parameter_" + key
        _set_string_property(body, prefix + "_Value", record.get("value"))
        _set_string_property(body, prefix + "_Unit", record.get("unit", ""))
        _set_string_property(body, prefix + "_Status", record.get("status", ""))
        _set_string_property(body, prefix + "_Provenance", record.get("provenance", ""))

    try:
        revolution.ViewObject.ShapeColor = (0.78, 0.80, 0.82)
        revolution.ViewObject.LineColor = (0.12, 0.12, 0.12)
    except Exception:
        pass
    doc.recompute()
    reference_placement = context.get(
        "reference_placement",
        App.Placement(App.Vector(0, 0, float(_value(parameters, "cover_seat_offset"))), App.Rotation())
    )
    return {
        "component_id": COMPONENT_ID,
        "body": body,
        "shape": revolution,
        "interfaces": ("flange_cover_mating", "cover_horn_case_relationship"),
        "references": {"section_sketch": sketch},
        "reference_placement": reference_placement,
        "parameters": {key: _value(parameters, key) for key in DEFAULT_PARAMETERS},
        "section_profile": tuple(points),
        "wall_thickness_mm": wall,
    }
