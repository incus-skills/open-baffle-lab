"""FT17H aluminium-cover component builder.

Reconstructs the annular cover from a drawing-derived two-bevel section and
mitered normal-offset return; assembly placement remains external. The flange-to-cover 0.8 mm transition
bevel belongs to the mounting flange, not this component.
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
    "main_bevel_transition_radius": {"value": 23.35, "unit": "mm", "status": "preliminary",
                                     "provenance": "Image-derived radius at the main-bevel / upper-bevel junction; provisional lateral drawing registration."},
    "upper_bevel_height": {"value": 0.8, "unit": "mm", "status": "user_confirmed",
                           "provenance": "User clarification: axial height of the upper bevel, not its radial run."},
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



def _right_normal_offset(stations, distance):
    """Mitered right-hand normal offset of an ordered outer-to-inner meridian."""
    import math
    points = [(float(r), float(z)) for r, z in stations]
    directions, normals = [], []
    for first, second in zip(points, points[1:]):
        dr, dz = second[0] - first[0], second[1] - first[1]
        length = math.hypot(dr, dz)
        if length <= 1e-12:
            raise ValueError("Cover profile contains duplicate stations")
        directions.append((dr / length, dz / length))
        normals.append((dz / length, -dr / length))
    result = [(points[0][0] + distance * normals[0][0],
               points[0][1] + distance * normals[0][1])]
    for index in range(1, len(points) - 1):
        point = points[index]
        n0, n1 = normals[index - 1], normals[index]
        d0, d1 = directions[index - 1], directions[index]
        a = (point[0] + distance * n0[0], point[1] + distance * n0[1])
        b = (point[0] + distance * n1[0], point[1] + distance * n1[1])
        cross = d0[0] * d1[1] - d0[1] * d1[0]
        if abs(cross) <= 1e-10:
            result.append(((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0))
            continue
        delta = (b[0] - a[0], b[1] - a[1])
        parameter = (delta[0] * d1[1] - delta[1] * d1[0]) / cross
        result.append((a[0] + parameter * d0[0], a[1] + parameter * d0[1]))
    last, normal = points[-1], normals[-1]
    result.append((last[0] + distance * normal[0],
                   last[1] + distance * normal[1]))
    return result


def _set_string_property(obj, name, value, group="Evidence"):
    if name not in obj.PropertiesList:
        obj.addProperty("App::PropertyString", name, group)
    setattr(obj, name, str(value))


def build(doc, parameters=None, context=None):
    """Create/update the cover Body in doc; assembly placement is external."""
    import FreeCAD as App
    import Part
    import Sketcher  # noqa: F401 - native FreeCAD sketch support
    import math
    from ft17h.components import motor as motor_builder

    parameters = parameters or {}
    context = context or {}
    outer_diameter = float(_value(parameters, "cover_od"))
    inner_diameter = float(_value(parameters, "cover_id"))
    height = float(_value(parameters, "cover_height"))
    top_land = float(_value(parameters, "top_land_radial_width"))
    transition_radius = float(_value(parameters, "main_bevel_transition_radius"))
    upper_bevel_height = float(_value(parameters, "upper_bevel_height"))
    wall = float(_value(parameters, "cover_wall_thickness"))

    if min(outer_diameter, inner_diameter, height, top_land, wall) <= 0:
        raise ValueError("Cover dimensions must be positive")
    if inner_diameter >= outer_diameter:
        raise ValueError("Cover ID must be smaller than OD")
    inner_radius = inner_diameter / 2.0
    outer_radius = outer_diameter / 2.0
    top_radius = inner_radius + top_land
    if top_radius >= outer_radius:
        raise ValueError("Top land must remain inside the cover outer radius")
    if not (top_radius < transition_radius < outer_radius):
        raise ValueError("Main-bevel transition radius must lie between top-land and outer radii")
    if not (0.0 < upper_bevel_height < height):
        raise ValueError("Upper bevel height must lie inside the overall cover height")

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

    body.Label = "One-piece aluminium cover — Ø%.3g / Ø%.3g, %.3g mm axial section" % (
        outer_diameter, inner_diameter, height
    )
    sketch = body.newObject("Sketcher::SketchObject", "CoverSection")
    sketch.Label = "Section sketch (construction only) — not a separate cover part"
    sketch.Placement = App.Placement(
        App.Vector(0, 0, 0), App.Rotation(App.Vector(1, 0, 0), 90)
    )
    inner_radius = inner_diameter / 2.0
    outer_radius = outer_diameter / 2.0
    top_radius = inner_radius + top_land
    outer_profile_stations = [
        (outer_radius, 0.0),
        (transition_radius, -(height - upper_bevel_height)),
        (top_radius, -height),
        (inner_radius, -height),
    ]
    offset_profile_stations = _right_normal_offset(outer_profile_stations, wall)
    # Miter the outer corner against the top annular face. The previous
    # bevel-only offset point lay above Z=0 and crossed the top-face segment.
    previous_direction = (1.0, 0.0)  # inner radius -> outer radius along top face
    first, second = outer_profile_stations[0], outer_profile_stations[1]
    dr, dz = second[0] - first[0], second[1] - first[1]
    length = math.hypot(dr, dz)
    next_direction = (dr / length, dz / length)
    previous_normal = (0.0, -1.0)
    next_normal = (next_direction[1], -next_direction[0])
    a = (first[0] + wall * previous_normal[0],
         first[1] + wall * previous_normal[1])
    c = (first[0] + wall * next_normal[0],
         first[1] + wall * next_normal[1])
    cross = (previous_direction[0] * next_direction[1]
             - previous_direction[1] * next_direction[0])
    delta = (c[0] - a[0], c[1] - a[1])
    parameter = (delta[0] * next_direction[1]
                 - delta[1] * next_direction[0]) / cross
    offset_profile_stations[0] = (
        a[0] + parameter * previous_direction[0],
        a[1] + parameter * previous_direction[1],
    )
    # Shallow annular-cap architecture: top annular face, two-bevel outer
    # contour, mitered normal-offset return, and short inner-edge closure.
    # No deep cup wall or independent base. Assembly placement remains external.
    points = (
        [(inner_radius, 0.0), (outer_radius, 0.0)]
        + outer_profile_stations[1:]
        + list(reversed(offset_profile_stations))
        + [(inner_radius, -wall)]
    )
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
    revolution.Label = "One-piece aluminium cover — revolved section"
    revolution.Profile = sketch
    revolution.ReferenceAxis = (sketch, ["V_Axis"])
    revolution.Angle = 360.0
    doc.recompute()
    sketch.Visibility = False
    revolution.Visibility = False

    # The screw heads are recessed in the structural cone; their rearward
    # shanks pass through the cover's thin annular top land on the way to the
    # motor. Provide three coaxial clearance holes in this separate cover.
    # These are not head counterbores and do not alter the flange-owned seats.
    motor_values = motor_builder.resolve_parameters(context.get("motor_parameters"))
    screw_centres = motor_builder.fixing_pattern_centres(motor_values)
    shank_clearance_diameter = float(
        motor_values["hidden_screw_clearance_bore_diameter"]
    )
    shank_sketch = body.newObject(
        "Sketcher::SketchObject", "MotorScrewShankClearance"
    )
    shank_sketch.Label = "3 × Ø%.3g shank-clearance holes in cover top land" % shank_clearance_diameter
    shank_sketch.Placement.Base = App.Vector(0, 0, 0)
    for x, y in screw_centres:
        shank_sketch.addGeometry(
            Part.Circle(
                App.Vector(x, y, 0), App.Vector(0, 0, 1),
                shank_clearance_diameter / 2.0
            ), False
        )
    doc.recompute()
    shank_pocket = body.newObject(
        "PartDesign::Pocket", "MotorScrewShankClearancePocket"
    )
    shank_pocket.Label = "3 × Ø%.3g through-holes for rearward motor screw shanks" % shank_clearance_diameter
    shank_pocket.Profile = shank_sketch
    shank_pocket.Length = wall
    shank_pocket.Reversed = False
    doc.recompute()
    if (shank_pocket.Shape.isNull() or
            not shank_pocket.Shape.isValid() or
            len(shank_pocket.Shape.Solids) != 1):
        raise RuntimeError("Aluminium cover screw-clearance holes must preserve one valid solid")
    shank_sketch.Visibility = False
    shank_pocket.Visibility = True

    if "placement" in context:
        body.Placement = context["placement"]

    _set_string_property(body, "ComponentID", COMPONENT_ID, "Component")
    _set_string_property(body, "BuilderSource",
                         "build_ft17h_component_assembly.FCMacro / AluminiumCover")
    _set_string_property(body, "DimensionStatus",
                         "Ø%.3f OD, Ø%.3f ID, %.3f mm axial height: user-scaled drawing measurements"
                         % (outer_diameter, inner_diameter, height))
    _set_string_property(body, "ExternalBevelStatus",
                         "Two-bevel drawing-derived outer meridian; main/upper junction radius is raster-derived provisional; upper bevel axial height is user-confirmed")
    _set_string_property(body, "TopLandStatus",
                         "%.3f mm radial width is raster-derived provisional" % top_land)
    _set_string_property(body, "ModelBoundary",
                         "Thin annular cap; underside is the bonded flange/horn mating interface; no cup wall or independent base; three axial shank-clearance holes pass through the top land")
    _set_string_property(body, "MatingPositionStatus",
                         "Underside bond face mates to the mounting-flange/bevel surface belonging to the separately built horn; three motor-pattern holes clear the rearward screw shanks; assembly placement is external")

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
        "shape": shank_pocket,
        "interfaces": ("flange_cover_mating", "cover_horn_case_relationship"),
        "references": {"section_sketch": sketch,
                       "screw_clearance_sketch": shank_sketch,
                       "screw_clearance_feature": shank_pocket,
                       "screw_centres": tuple(screw_centres),
                       "screw_clearance_diameter": shank_clearance_diameter},
        "reference_placement": reference_placement,
        "parameters": {key: _value(parameters, key) for key in DEFAULT_PARAMETERS},
        "section_profile": tuple(points),
        "outer_profile_stations": tuple(outer_profile_stations),
        "offset_profile_stations": tuple(offset_profile_stations),
        "wall_thickness_mm": wall,
    }
