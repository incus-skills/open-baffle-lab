"""Shape-preserving FT17H mounting-flange component builder.

The geometry and feature sequence are extracted from the integrated reference
macro's MountingFlange body (not the older flange-only Pad experiment).
No FreeCAD imports occur until build() is called.
"""
import math


COMPONENT_ID = "mounting_flange"
BODY_NAME = "MountingFlange"
BODY_LABEL = "Mounting flange — Ø87 full OD with Ø65 cover-mating shoulder"

DEFAULT_PARAMETERS = {
    "flange_od": {"value": 87.0, "unit": "mm", "status": "drawing_specified",
                  "provenance": "Integrated macro; FT17H drawing callout"},
    "outer_pcd": {"value": 76.0, "unit": "mm", "status": "drawing_specified",
                  "provenance": "Integrated macro; FT17H drawing callout"},
    "outer_hole_diameter": {"value": 4.5, "unit": "mm", "status": "drawing_specified",
                            "provenance": "Integrated macro; FT17H drawing callout"},
    "outer_hole_count": {"value": 4, "unit": "count", "status": "drawing_specified",
                         "provenance": "Integrated macro; four-hole drawing pattern"},
    "outer_hole_phase": {"value": 45.0, "unit": "deg", "status": "derived",
                         "provenance": "Diagonal arrangement; four equally spaced holes"},
    "cover_od": {"value": 65.0, "unit": "mm", "status": "drawing_specified",
                 "provenance": "Integrated macro; user-scaled drawing measurement"},
    "cover_id": {"value": 41.5, "unit": "mm", "status": "preliminary",
                 "provenance": "Integrated macro; provisional mating interface derived from cover ID"},
    "bevel_height": {"value": 0.8, "unit": "mm", "status": "user_confirmed",
                     "provenance": "User-confirmed axial height of flange-to-cover bevel"},
    "front_cone_height_reference_estimate": {"value": 7.5, "unit": "mm", "status": "image_derived_estimate",
                                              "provenance": "Independent raster estimate from the calibrated lateral elevation in Library image fostex_FT17H.png (approximately 47 px at 6.2266 px/mm). Retained as evidence for comparison; it is not forced onto the horn/flange junction or promoted to a measured dimension."},
    "front_cone_join_overlap_depth": {"value": 0.3, "unit": "mm", "status": "provisional_placeholder",
                                      "provenance": "Small construction-only overlap that keeps the flange transition root inside the horn passage BRep for a robust one-solid assembly fusion. Not a physical section dimension or tolerance."},
    "front_cone_root_radius": {"value": 20.75, "unit": "mm", "status": "derived",
                               "provenance": "Central overlap-root radius derived from cover_id / 2; this is hidden inside the joined horn passage, not the external horn rim."},
    "front_cone_root_station_z": {"value": -7.500143, "unit": "mm", "status": "derived",
                                  "provenance": "Construction-only root station derived from the resolved horn outer-rim station minus front_cone_join_overlap_depth; not an exposed profile station."},
    "front_cone_rim_radius": {"value": 21.6, "unit": "mm", "status": "derived",
                              "provenance": "Derived from horn_mouth_id / 2 + horn_wall_thickness + horn_mouth_flat_width; the external slope starts at the actual outer edge of the horn-mouth land."},
    "front_cone_rim_station_z": {"value": -7.200143, "unit": "mm", "status": "derived",
                                 "provenance": "Derived from the placed horn passage's outer normal-offset mouth-wall endpoint; shared with the outer edge of the horn-mouth land."},
    "front_cone_height": {"value": 7.200143, "unit": "mm", "status": "derived",
                          "provenance": "Calculated from front_cone_base_station_z minus the resolved front_cone_rim_station_z; the visible external slope height is not the independent 7.5 mm raster estimate."},
    "front_cone_base_station_z": {"value": 0.0, "unit": "mm", "status": "datum",
                                  "provenance": "Named axial station where the external cone meets the Ø65 base/interface, coincident with the established flange-front datum."},
    "flange_thickness": {"value": 3.0, "unit": "mm", "status": "preliminary",
                         "provenance": "Raster-derived placeholder; not dimensioned"},
    "counterbore_standard": {"value": "ISO 7045 M3.5 Phillips pan head", "unit": "standard",
                             "status": "provisional_candidate",
                             "provenance": "User-authorised provisional candidate 2026-12-14; visible hardware has Phillips crosshead. Candidate selected to fit existing Ø7 mm seat; not confirmed original hardware."},
    "counterbore_diameter": {"value": 7.0, "unit": "mm", "status": "provisional_placeholder",
                             "provenance": "Retained existing Ø7 mm counterbore; candidate M3.5 ISO 7045 pan-head nominal envelope, clearance not yet validated."},
    "counterbore_depth": {"value": 0.8, "unit": "mm", "status": "user_confirmed",
                          "provenance": "User-confirmed shallow counterbore depth; confined to the 0.8 mm bevel-height envelope and not through the flange plate"},
}


def _record(parameters, key):
    default = dict(DEFAULT_PARAMETERS[key])
    supplied = parameters.get(key)
    if isinstance(supplied, dict):
        default.update(supplied)
        return default
    if supplied is not None:
        default["value"] = supplied
    return default


def _value(parameters, key):
    return _record(parameters, key)["value"]


def resolve_conical_interface(parameters=None, horn_parameters=None,
                              horn_placement_z=-8.0):
    """Resolve the flange slope from the actual placed horn-mouth outer rim.

    The 7.5 mm image estimate is retained as independent evidence. The visible
    slope instead begins at the horn passage's outer land endpoint. A small
    provisional root overlap remains hidden inside the horn BRep so the two
    source builders can be fused into one valid solid.
    """
    from ft17h.components import front_case as front_case_builder

    parameters = parameters or {}
    horn_parameters = horn_parameters or {}
    base_z = float(_value(parameters, "front_cone_base_station_z"))
    cover_id = float(_value(parameters, "cover_id"))
    cover_od = float(_value(parameters, "cover_od"))
    mouth_radius = float(front_case_builder._value(
        horn_parameters, "horn_mouth_id"
    )) / 2.0
    throat_radius = float(front_case_builder._value(
        horn_parameters, "horn_throat_id"
    )) / 2.0
    wall = float(front_case_builder._value(
        horn_parameters, "horn_wall_thickness"
    ))
    flat_width = float(front_case_builder._value(
        horn_parameters, "horn_mouth_flat_width"
    ))
    sample_count = int(front_case_builder._value(
        horn_parameters, "horn_sample_count"
    ))
    _, outer_profile, *_ = front_case_builder._build_horn_meridian(
        mouth_radius, throat_radius, wall, sample_count, flat_width
    )
    rim_radius = mouth_radius + wall + flat_width
    rim_station_z = float(horn_placement_z) + float(outer_profile[0][1])
    root_radius = cover_id / 2.0
    overlap_depth = float(_value(parameters, "front_cone_join_overlap_depth"))
    root_station_z = rim_station_z - overlap_depth
    base_radius = cover_od / 2.0
    cone_height = base_z - rim_station_z

    if min(cover_id, cover_od, wall, flat_width, overlap_depth,
           base_radius, rim_radius, cone_height) <= 0.0:
        raise ValueError("Horn/flange interface dimensions must be positive")
    if not (mouth_radius < root_radius < rim_radius < base_radius):
        raise ValueError(
            "Horn/flange interface requires mouth ID radius < overlap root "
            "< horn outer rim < Ø65 cone base radius"
        )
    if overlap_depth >= float(outer_profile[0][1]) - 1e-9:
        raise ValueError(
            "Horn/flange construction overlap must remain inside the horn "
            "outer-rim axial land"
        )
    if not (float(horn_placement_z) < root_station_z < rim_station_z < base_z):
        raise ValueError("Horn/flange axial stations are not ordered")

    resolved = {
        "front_cone_root_radius": root_radius,
        "front_cone_root_station_z": root_station_z,
        "front_cone_rim_radius": rim_radius,
        "front_cone_rim_station_z": rim_station_z,
        "front_cone_height": cone_height,
        "front_cone_base_station_z": base_z,
        "front_cone_base_radius": base_radius,
        "horn_mouth_outer_rim_radius": rim_radius,
        "horn_mouth_outer_rim_station_z": rim_station_z,
        "horn_mouth_outer_rim_local_z": float(outer_profile[0][1]),
        "horn_mouth_inner_radius": mouth_radius,
        "horn_placement_z": float(horn_placement_z),
        "join_overlap_depth": overlap_depth,
        "image_derived_height_reference": float(_value(
            parameters, "front_cone_height_reference_estimate"
        )),
    }
    # These are dependent outputs. Reject independent overrides that would
    # recreate the mismatch this interface contract is intended to prevent.
    for key in ("front_cone_root_radius", "front_cone_root_station_z",
                "front_cone_rim_radius", "front_cone_rim_station_z",
                "front_cone_height"):
        supplied = parameters.get(key)
        if supplied is None:
            continue
        supplied_value = supplied.get("value") if isinstance(supplied, dict) else supplied
        if abs(float(supplied_value) - float(resolved[key])) > 1e-7:
            raise ValueError(
                "%s is derived from the horn/flange interface and cannot be "
                "overridden independently" % key
            )
    return resolved


def _set_string_property(obj, name, value, group="Evidence"):
    if name not in obj.PropertiesList:
        obj.addProperty("App::PropertyString", name, group)
    setattr(obj, name, str(value))


def _clear_owned_features(doc, body):
    """Remove only the existing child features of this builder's Body."""
    children = list(body.Group)
    for child in reversed(children):
        doc.removeObject(child.Name)


def _xz_sketch(body, name, label, App):
    sketch = body.newObject("Sketcher::SketchObject", name)
    sketch.Label = label
    sketch.Placement = App.Placement(
        App.Vector(0, 0, 0),
        App.Rotation(App.Vector(1, 0, 0), 90)
    )
    return sketch


def _profile(sketch, points, App, Part):
    for index, point in enumerate(points):
        following = points[(index + 1) % len(points)]
        sketch.addGeometry(
            Part.LineSegment(
                App.Vector(point[0], point[1], 0),
                App.Vector(following[0], following[1], 0)
            ),
            False
        )


def section_profile(parameters=None):
    """Return the original flange plate and shoulder meridian in local XZ."""
    parameters = parameters or {}
    inner_radius = float(_value(parameters, "cover_id")) / 2.0
    cover_radius = float(_value(parameters, "cover_od")) / 2.0
    outer_radius = float(_value(parameters, "flange_od")) / 2.0
    thickness = float(_value(parameters, "flange_thickness"))
    bevel_height = float(_value(parameters, "bevel_height"))
    if min(inner_radius, cover_radius, outer_radius, thickness, bevel_height) <= 0:
        raise ValueError("Flange dimensions must be positive")
    if not inner_radius < cover_radius < outer_radius:
        raise ValueError("Expected central land radius < cone base radius < flange radius")
    return [
        (inner_radius, 0.0),
        (cover_radius, 0.0),
        (cover_radius, -bevel_height),
        (outer_radius, 0.0),
        (outer_radius, thickness),
        (inner_radius, thickness),
    ]


def conical_transition_profile(parameters=None, horn_parameters=None,
                                horn_placement_z=-8.0):
    """Return the closed flange meridian with a hidden horn-joint overlap.

    The visible external slope begins at the placed horn passage's actual outer
    rim. The first segment is a construction-only overlap buried in the horn
    passage; it must not appear as a projecting lip in the joined BRep.
    """
    parameters = parameters or {}
    interface = resolve_conical_interface(
        parameters, horn_parameters, horn_placement_z
    )
    thickness = float(_value(parameters, "flange_thickness"))
    if thickness <= 0.0:
        raise ValueError("Flange thickness must be positive")
    return [
        (interface["front_cone_root_radius"],
         interface["front_cone_root_station_z"]),
        (interface["front_cone_rim_radius"],
         interface["front_cone_rim_station_z"]),
        (interface["front_cone_base_radius"],
         interface["front_cone_base_station_z"]),
        (interface["front_cone_base_radius"], thickness),
        (interface["front_cone_root_radius"], thickness),
    ]


def motor_screw_seat_datum(parameters=None, motor_parameters=None,
                            horn_parameters=None, horn_placement_z=-8.0):
    """Return screw-head seat datums against the horn-coupled external slope."""
    from ft17h.components import motor as motor_builder
    parameters = parameters or {}
    motor_values = motor_builder.resolve_parameters(motor_parameters or {})
    interface = resolve_conical_interface(
        parameters, horn_parameters, horn_placement_z
    )
    inner_radius = float(interface["front_cone_rim_radius"])
    base_radius = float(interface["front_cone_base_radius"])
    base_z = float(interface["front_cone_base_station_z"])
    rim_z = float(interface["front_cone_rim_station_z"])
    cone_height = float(interface["front_cone_height"])
    screw_radius = float(motor_values["fixing_pattern_radius"])
    seat_radius = float(motor_values["hidden_screw_counterbore_diameter"]) / 2.0
    seat_outer_radius = screw_radius + seat_radius
    if not inner_radius < seat_outer_radius < base_radius:
        raise ValueError("Motor screw head seat must remain on the conical transition")
    slope = cone_height / (base_radius - inner_radius)
    centre_z = rim_z + (screw_radius - inner_radius) * slope
    seat_top_z = rim_z + (seat_outer_radius - inner_radius) * slope
    seat_inner_radius = screw_radius - seat_radius
    if seat_inner_radius <= inner_radius:
        raise ValueError("Motor screw head seat extends inside the conical transition")
    seat_opening_surface_z = rim_z + (seat_inner_radius - inner_radius) * slope
    opening_z = seat_opening_surface_z - 0.1
    return {
        "cone_surface_z_at_centre": centre_z,
        "seat_top_z": seat_top_z,
        "seat_floor_z": seat_top_z + float(motor_values["hidden_screw_counterbore_depth"]),
        "seat_inner_radius": seat_inner_radius,
        "seat_outer_radius": seat_outer_radius,
        "seat_opening_surface_z": seat_opening_surface_z,
        "seat_opening_z": opening_z,
        "cone_radial_slope": slope,
        "counterbore_radius": seat_radius,
        "cone_rim_radius": inner_radius,
        "cone_rim_station_z": rim_z,
        "cone_base_radius": base_radius,
        "cone_base_station_z": base_z,
    }


def build(doc, parameters=None, context=None):
    """Create/update the flange in doc and return its component handle.

    context may contain an optional "parent" App::Part to own the Body.
    This function never creates/closes a document and never removes objects
    outside MountingFlange.
    """
    import FreeCAD as App
    import Part
    import Sketcher  # noqa: F401 - required by FreeCAD's native sketch objects

    parameters = parameters or {}
    context = context or {}

    flange_od = float(_value(parameters, "flange_od"))
    outer_pcd = float(_value(parameters, "outer_pcd"))
    hole_diameter = float(_value(parameters, "outer_hole_diameter"))
    hole_count = int(_value(parameters, "outer_hole_count"))
    hole_phase = float(_value(parameters, "outer_hole_phase"))
    cover_od = float(_value(parameters, "cover_od"))
    cover_id = float(_value(parameters, "cover_id"))
    bevel_height = float(_value(parameters, "bevel_height"))
    horn_parameters = context.get("horn_parameters") or {}
    horn_placement_z = float(context.get("horn_placement_z", -8.0))
    cone_interface = resolve_conical_interface(
        parameters, horn_parameters, horn_placement_z
    )
    cone_height = float(cone_interface["front_cone_height"])
    cone_rim_radius = float(cone_interface["front_cone_rim_radius"])
    cone_rim_station_z = float(cone_interface["front_cone_rim_station_z"])
    cone_root_radius = float(cone_interface["front_cone_root_radius"])
    cone_root_station_z = float(cone_interface["front_cone_root_station_z"])
    cone_base_z = float(cone_interface["front_cone_base_station_z"])
    thickness = float(_value(parameters, "flange_thickness"))

    if min(flange_od, outer_pcd, hole_diameter, cover_od, cover_id,
           bevel_height, cone_height, thickness, cone_rim_radius) <= 0:
        raise ValueError("Flange dimensions must be positive")
    if hole_count < 1 or outer_pcd >= flange_od:
        raise ValueError("Invalid flange mounting-hole pattern")
    if cover_id >= cover_od or cover_od >= flange_od:
        raise ValueError("Expected cover ID < cover OD < flange OD")
    if abs(cone_root_radius - cover_id / 2.0) > 1e-7:
        raise ValueError("Cone overlap-root radius must coincide with the central cover-ID interface")
    if cone_base_z < -1e-9 or cone_base_z > thickness + 1e-9:
        raise ValueError("Cone-base station must meet the flange-front datum envelope")

    body = doc.getObject(BODY_NAME)
    if body is None:
        body = doc.addObject("PartDesign::Body", BODY_NAME)
    elif body.TypeId != "PartDesign::Body":
        raise TypeError("%s exists but is not a PartDesign::Body" % BODY_NAME)

    parent = context.get("parent")
    if parent is not None and body not in parent.Group:
        parent.addObject(body)

    _clear_owned_features(doc, body)
    body.Label = BODY_LABEL

    inner_radius = cover_id / 2.0
    outer_radius = flange_od / 2.0
    cover_radius = cover_od / 2.0
    pcd_radius = outer_pcd / 2.0
    hole_radius = hole_diameter / 2.0

    # Preserve the integrated macro's section, revolution and Hole feature.
    section = _xz_sketch(
        body, "FlangeSection",
        "Flange section — full OD plate and front-face bevel", App
    )
    section_points = section_profile(parameters)
    _profile(section, section_points, App, Part)
    doc.recompute()

    revolution = body.newObject("PartDesign::Revolution", "FlangeRevolution")
    revolution.Profile = section
    revolution.ReferenceAxis = (section, ["V_Axis"])
    revolution.Angle = 360.0
    doc.recompute()
    section.Visibility = False

    cone_section = _xz_sketch(
        body, "FrontConicalTransitionSection",
        "Horn-coupled external slope with hidden construction overlap", App
    )
    cone_points = conical_transition_profile(
        parameters, horn_parameters, horn_placement_z
    )
    _profile(cone_section, cone_points, App, Part)
    doc.recompute()

    cone_revolution = body.newObject(
        "PartDesign::Revolution", "FrontConicalTransition"
    )
    cone_revolution.Label = "Integral front conical transition — Ø%.3g / Ø%.3g" % (
        cover_od, cover_id
    )
    cone_revolution.Profile = cone_section
    cone_revolution.ReferenceAxis = (cone_section, ["V_Axis"])
    cone_revolution.Angle = 360.0
    doc.recompute()
    if (cone_revolution.Shape.isNull() or
            not cone_revolution.Shape.isValid() or
            len(cone_revolution.Shape.Solids) != 1):
        raise RuntimeError(
            "Integral front conical transition must fuse into one valid flange solid"
        )
    cone_section.Visibility = False
    revolution.Visibility = False

    holes_sketch = body.newObject("Sketcher::SketchObject", "FlangeMountingHoles")
    holes_sketch.Label = (
        "%d × Ø%.3g mounting-hole centres on Ø%.3g PCD — bevel-side entry"
        % (hole_count, hole_diameter, outer_pcd)
    )
    # Start the through-hole below the lowest point of the bevel. A sketch
    # plane at the PCD's local bevel height would leave part of the cylindrical
    # opening capped where the conical bevel falls below that plane.
    bevel_entry_z = -bevel_height
    holes_sketch.Placement.Base = App.Vector(0, 0, bevel_entry_z)
    centres = []
    for index in range(hole_count):
        angle_deg = hole_phase + index * 360.0 / hole_count
        angle = math.radians(angle_deg)
        x = pcd_radius * math.cos(angle)
        y = pcd_radius * math.sin(angle)
        centres.append((angle_deg, x, y))
        holes_sketch.addGeometry(
            Part.Circle(App.Vector(x, y, 0), App.Vector(0, 0, 1), hole_radius),
            False
        )
    doc.recompute()

    counterbore_standard = str(_value(parameters, "counterbore_standard"))
    counterbore_diameter = float(_value(parameters, "counterbore_diameter"))
    counterbore_depth = float(_value(parameters, "counterbore_depth"))
    if counterbore_diameter <= hole_diameter:
        raise ValueError("Counterbore diameter must exceed the through-hole diameter")
    if counterbore_depth <= 0 or counterbore_depth > bevel_height + 1e-9:
        raise ValueError(
            "Counterbore depth must be positive and remain within the flange bevel height"
        )
    holes = body.newObject("PartDesign::Hole", "FlangeMountingHole")
    holes.Label = (
        "%d × Ø%.3g through — provisional %s counterbore from bevel side"
        % (hole_count, hole_diameter, counterbore_standard)
    )
    holes.Profile = holes_sketch
    # These are unthreaded clearance holes. Do not assign ThreadSize: FreeCAD's
    # ThreadSize enumeration is a thread catalogue, not the socket-head
    # counterbore definition, and its available entries vary by installation.
    holes.Threaded = False
    holes.Diameter = hole_diameter
    # Keep the drawing-defined through-hole independent of the counterbore.
    # FreeCAD 1.1.3 does not expose CounterboreDiameter/CounterboreDepth on
    # PartDesign::Hole, so construct the recess as a separate native Pocket.
    holes.DepthType = "ThroughAll"
    holes.Reversed = True
    doc.recompute()

    counterbore_sketch = body.newObject(
        "Sketcher::SketchObject", "FlangeCounterbores"
    )
    counterbore_sketch.Label = (
        "%d × Ø%.3g provisional counterbore profiles — bevel/front side"
        % (hole_count, counterbore_diameter)
    )
    # The recess begins at the bevel's lowest axial datum. Its 0.8 mm depth
    # reaches the z=0 front-face datum but does not continue into the flange
    # plate. The smaller through-hole above remains continuous through all
    # flange material.
    counterbore_sketch.Placement.Base = App.Vector(0, 0, bevel_entry_z)
    for angle_deg, x, y in centres:
        counterbore_sketch.addGeometry(
            Part.Circle(
                App.Vector(x, y, 0), App.Vector(0, 0, 1),
                counterbore_diameter / 2.0
            ),
            False
        )
    doc.recompute()

    counterbores = body.newObject(
        "PartDesign::Pocket", "FlangeCounterborePocket"
    )
    counterbores.Label = (
        "%d × Ø%.3g × %.3g deep — provisional counterbores"
        % (hole_count, counterbore_diameter, counterbore_depth)
    )
    counterbores.Profile = counterbore_sketch
    counterbores.Length = counterbore_depth
    counterbores.Reversed = True
    doc.recompute()
    holes_sketch.Visibility = False
    counterbore_sketch.Visibility = False
    revolution.Visibility = False
    cone_revolution.Visibility = False
    holes.Visibility = False

    # Three motor-fixing head recesses belong to the integral front cone.
    # Cylindrical cutters stay parallel to the motor axis; the openings are
    # consequently oblique to the sloped conical surface.
    from ft17h.components import motor as motor_builder
    motor_values = motor_builder.resolve_parameters(context.get("motor_parameters") or {})
    motor_centres = motor_builder.hidden_screw_centres(motor_values)
    head_diameter = motor_values["hidden_screw_counterbore_diameter"]
    head_depth = motor_values["hidden_screw_counterbore_depth"]
    inner_cone_radius = cone_rim_radius
    outer_cone_radius = cover_od / 2.0
    screw_radius = motor_values["fixing_pattern_radius"]
    if not inner_cone_radius < screw_radius < outer_cone_radius:
        raise ValueError("Motor screw centres must intersect the front conical transition")
    seat_datum = motor_screw_seat_datum(
        parameters, motor_values, horn_parameters, horn_placement_z
    )
    cone_surface_z = seat_datum["cone_surface_z_at_centre"]
    seat_top_z = seat_datum["seat_top_z"]
    seat_outer_radius = seat_datum["seat_outer_radius"]
    motor_seat_sketch = body.newObject("Sketcher::SketchObject", "MotorScrewHeadSeats")
    motor_seat_sketch.Label = "3 × Ø%.3g axial head-seat profiles on motor fixing pattern" % head_diameter
    # The head occupies [seat_top_z, seat_top_z + head_depth]. Extend the
    # cylindrical counterbore out through the sloped cone surface across its
    # full diameter; the previous head-height-only pocket remained buried
    # beneath the cone and therefore produced no visible opening.
    seat_opening_z = seat_datum["seat_opening_z"]
    seat_floor_z = seat_datum["seat_floor_z"]
    motor_seat_sketch.Placement.Base = App.Vector(0, 0, seat_floor_z)
    for x, y in motor_centres:
        motor_seat_sketch.addGeometry(
            Part.Circle(App.Vector(x, y, 0), App.Vector(0, 0, 1), head_diameter / 2.0),
            False
        )
    doc.recompute()
    motor_seats = body.newObject("PartDesign::Pocket", "MotorScrewHeadSeatPocket")
    motor_seats.Label = "3 × Ø%.3g × %.3g axial cylindrical recesses — front cone" % (head_diameter, head_depth)
    motor_seats.Profile = motor_seat_sketch
    motor_seats.Length = seat_floor_z - seat_opening_z
    motor_seats.Reversed = False
    doc.recompute()
    if motor_seats.Shape.isNull() or not motor_seats.Shape.isValid() or len(motor_seats.Shape.Solids) != 1:
        raise RuntimeError("Motor screw head recesses must preserve one valid flange/cone solid")
    motor_seat_sketch.Visibility = False

    # The rearward shanks also need an axial clearance passage through the
    # integral cone to the motor-front receiving plate. The motor owns the
    # blind threaded pilots; this flange-owned pocket is only the clearance
    # path through the front-case structural material.
    shank_clearance_diameter = float(motor_values["hidden_screw_clearance_bore_diameter"])
    shank_sketch = body.newObject(
        "Sketcher::SketchObject", "MotorScrewShankClearance"
    )
    shank_sketch.Label = "3 × Ø%.3g axial shank-clearance profiles through front cone" % shank_clearance_diameter
    shank_sketch.Placement.Base = App.Vector(0, 0, thickness)
    for x, y in motor_centres:
        shank_sketch.addGeometry(
            Part.Circle(
                App.Vector(x, y, 0), App.Vector(0, 0, 1),
                shank_clearance_diameter / 2.0
            ), False
        )
    doc.recompute()
    shank_clearance = body.newObject(
        "PartDesign::Pocket", "MotorScrewShankClearancePocket"
    )
    shank_clearance.Label = "3 × Ø%.3g axial shank-clearance passages through cone" % shank_clearance_diameter
    shank_clearance.Profile = shank_sketch
    shank_clearance.Length = thickness - (seat_top_z + head_depth)
    shank_clearance.Reversed = False
    doc.recompute()
    # Explicitly promote the final clearance pocket to the Body tip so the
    # assembled Body.Shape contains the new passages, not the preceding head
    # seat feature. This is especially important after repeated builder runs.
    body.Tip = shank_clearance
    doc.recompute()
    if (shank_clearance.Shape.isNull() or
            not shank_clearance.Shape.isValid() or
            len(shank_clearance.Shape.Solids) != 1):
        raise RuntimeError("Motor screw shank clearances must preserve one valid flange/cone solid")
    if float(shank_clearance.Shape.Volume) >= float(motor_seats.Shape.Volume) - 1e-7:
        raise RuntimeError("Motor screw shank-clearance pocket did not remove material from the cone/flange")
    for x, y in motor_centres:
        if shank_clearance.Shape.isInside(
            App.Vector(x, y, thickness / 2.0), 1e-7, True
        ):
            raise RuntimeError("Motor screw shank-clearance passage is obstructed within the flange plate")
    if body.Tip != shank_clearance or abs(
        float(body.Shape.Volume) - float(shank_clearance.Shape.Volume)
    ) > max(1e-7, float(shank_clearance.Shape.Volume) * 1e-9):
        raise RuntimeError("MountingFlange Body.Shape does not expose the final screw-clearance pocket")
    shank_sketch.Visibility = False
    motor_seats.Visibility = False
    counterbores.Visibility = False

    metadata = {
        "PlanEvidence": "Ø%.3f OD; %d × Ø%.3f through-holes on Ø%.3f PCD: drawing-stated"
            % (flange_od, hole_count, hole_diameter, outer_pcd),
        "FastenerDefinitionStatus": "Provisional %s Phillips pan-head envelope; not confirmed original FT17H hardware" % counterbore_standard,
        "HoleDefinitionPolicy": "Unthreaded PartDesign Hole retains drawing-defined through-hole diameter through the full flange and bevel; a separate shallow PartDesign Pocket creates the user-confirmed 0.8 mm bevel-zone counterbore",
        "CounterboreEntrySide": "Flange mounting counterbores remain on bevel side. Motor screw head seats are axial cylindrical pockets parallel to the motor axis. Their seat-top datum is offset to clear the sloped cone across the full head diameter; the exposed opening is consequently oblique to the cone surface.",
        "MotorScrewHeadSeatStatus": "Three axial cylindrical counterbores and coaxial shank-clearance passages in the integral front cone. The flat head-bearing plane is set at the highest conical surface station at the outer edge of the full provisional counterbore radius; the cylindrical recess opens through the sloped cone and the head clears the cover-mating envelope. Head dimensions remain provisional; verify assembled BRep clearance in pinned CI.",
        "CounterboreSeatStatus": "User-confirmed %.3f mm counterbore pocket depth, limited to the %.3f mm bevel-height envelope and ending at or below the z=0 front-face datum; it does not pass through the %.3f mm flange plate. Counterbore diameter and fastener head clearance remain provisional."
            % (counterbore_depth, bevel_height, thickness),
        "ThicknessStatus": "%.3f mm raster-derived placeholder; base plate retains full OD" % thickness,
        "CentralApertureStatus": "Ø%.3f derived from cover ID as provisional mating interface; not separately dimensioned" % cover_id,
        "CoverMatingBevelStatus": "%.3f mm axial height: user-confirmed; shoulder runs from flange OD to cover OD" % bevel_height,
        "FrontConicalTransitionStatus": "Additive PartDesign Revolution within the flange Body. Its visible external slope begins at the placed horn passage outer-rim edge (radius %.3f mm, z=%.3f mm) and reaches the Ø%.3f base at z=%.3f mm. A %.3f mm construction-only overlap root at radius %.3f mm is buried inside the horn passage for the one-solid assembly fusion; it is not an exposed ledge or a physical dimension. The independent %.3f mm image-derived estimate is retained for comparison; the visible slope height %.3f mm is calculated from the shared interface stations." % (cone_rim_radius, cone_rim_station_z, cover_od, cone_base_z, cone_interface["join_overlap_depth"], cone_root_radius, cone_interface["image_derived_height_reference"], cone_height),
        "CoverMatingBevelRadialRun": "%.3f mm derived from (OD - cover OD) / 2" % ((flange_od-cover_od)/2.0),
        "ModelBoundary": "Full-OD mounting flange plus a horn-coupled external cone. The assembly-level joined BRep combines this Body with the tractrix horn passage; the removable aluminium cover remains separate. Ø%.3f outside edge is retained" % flange_od,
        "BuilderSource": "Extracted from build_ft17h_component_assembly.FCMacro / MountingFlange",
        "BuilderContract": "Owns this Body and its child features only; repeat execution replaces owned child feature history",
    }
    for key, value in metadata.items():
        _set_string_property(body, key, value)

    # Persist each input's value, unit, evidence status and provenance on the
    # component Body. Spreadsheet annotations are not a second parameter source.
    for key in DEFAULT_PARAMETERS:
        record = _record(parameters, key)
        if key in cone_interface:
            record["value"] = cone_interface[key]
            if key != "front_cone_base_station_z":
                record["status"] = "derived"
                record["provenance"] = (
                    "Resolved from the shared horn-passage outer-rim / mounting-flange "
                    "interface; source dimensions retain their own evidence status."
                )
        prefix = "Parameter_" + key
        _set_string_property(body, prefix + "_Value", record.get("value"))
        _set_string_property(body, prefix + "_Unit", record.get("unit", ""))
        _set_string_property(body, prefix + "_Status", record.get("status", ""))
        _set_string_property(body, prefix + "_Provenance", record.get("provenance", ""))

    _set_string_property(body, "ComponentID", COMPONENT_ID, "Component")
    _set_string_property(body, "ParameterStatus",
                         "Parameters retain evidence metadata in DEFAULT_PARAMETERS; values passed at build override defaults",
                         "Component")

    try:
        holes.ViewObject.ShapeColor = (0.28, 0.30, 0.33)
        holes.ViewObject.LineColor = (0.12, 0.12, 0.12)
    except Exception:
        pass

    doc.recompute()
    return {
        "component_id": COMPONENT_ID,
        "body": body,
        "shape": shank_clearance,
        "interfaces": ("flange_cover_mating", "flange_mounting_fasteners",
                       "integral_horn_passage_mounting_flange_joint"),
        "references": {
            "section_sketch": section,
            "conical_transition_sketch": cone_section,
            "conical_transition_feature": cone_revolution,
            "mounting_hole_sketch": holes_sketch,
            "counterbore_sketch": counterbore_sketch,
            "motor_screw_head_seat_sketch": motor_seat_sketch,
            "motor_screw_head_seat_feature": motor_seats,
            "motor_screw_shank_clearance_sketch": shank_sketch,
            "motor_screw_shank_clearance_feature": shank_clearance,
            "motor_screw_centres": tuple(motor_centres),
            "motor_screw_cone_surface_z": cone_surface_z,
            "motor_screw_head_seat_plane_z": seat_top_z,
            "motor_screw_cone_surface_z_at_centre": cone_surface_z,
            "motor_screw_head_seat_top_z": seat_top_z,
            "motor_screw_head_seat_outer_radius": seat_outer_radius,
            "motor_screw_shank_clearance_diameter": shank_clearance_diameter,
            "mounting_hole_centres": tuple(centres),
            "front_cone_interface": dict(cone_interface),
        },
        "parameters": dict(
            (key, cone_interface[key] if key in cone_interface else _value(parameters, key))
            for key in DEFAULT_PARAMETERS
        ),
    }
