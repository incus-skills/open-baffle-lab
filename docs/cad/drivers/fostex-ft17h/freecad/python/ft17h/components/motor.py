"""FT17H motor-front and magnetic-gap construction builder.

The motor front plate, central pole-piece envelope and outer gap boundary are
separate features. Annular dimensions are preliminary image-derived seeds
from the 2026-12-11 radial-profile registration record; geometry remains
editable and is not claimed as measured physical section geometry.
"""
COMPONENT_ID = "motor"
DEFAULT_PARAMETERS = {
    "front_plate_radius": {"value": 28.5, "unit": "mm", "status": "derived",
        "provenance": "Case envelope constraint: 30 mm front-case radius less 1 mm wall and 0.5 mm clearance"},
    "front_plate_depth": {"value": 3.0, "unit": "mm", "status": "preliminary",
        "provenance": "Integrated macro visual placeholder"},
    "pole_piece_od": {"value": 13.3, "unit": "mm", "status": "preliminary",
        "provenance": "Image-derived inner annular transition median diameter; edge is not machined-edge metrology"},
    "magnetic_gap_radial_clearance": {"value": 1.45, "unit": "mm", "status": "derived_preliminary",
        "provenance": "Derived from provisional image-profile diameters: (16.2 - 13.3) / 2; this single radial clearance drives pole OD and front-plate bore ID"},
    "gap_axial_start": {"value": -1.0, "unit": "mm", "status": "preliminary",
        "provenance": "Initial local gap station seed"},
    "central_land_outer_diameter": {"value": 22.0, "unit": "mm", "status": "preliminary",
        "provenance": "Visible broader concentric land; editable topology placeholder"},
    "central_land_height": {"value": 0.8, "unit": "mm", "status": "preliminary",
        "provenance": "Visible step represented with provisional axial height"},
    "registration_feature_count": {"value": 3, "unit": "count", "status": "observed",
        "provenance": "Three small central drawing/front-view features, separate from the three larger photographed motor-front fixing screws and the four outer flange holes. Their physical role remains unresolved; retained only as independent reference markers."},
    "registration_feature_radius": {"value": 7.1, "unit": "mm", "status": "image_derived_preliminary",
        "provenance": "Separate small central three-feature datum in the dimension/front view; NOT the three photographed motor-front screw heads and NOT the four outer flange holes. Retained as a datum-marker radius only."},
    "registration_feature_diameter": {"value": 1.0, "unit": "mm", "status": "preliminary",
        "provenance": "Legacy visual marker diameter; retained only for datum display"},
    "hidden_screw_pattern_radius": {"value": 24.7, "unit": "mm", "status": "derived_alias",
        "provenance": "Compatibility alias of the 2026-12-11 image-derived three-screw radius; derived relative to the four drawing-defined Ø4.5 flange holes on Ø76 PCD. This alias must not be edited independently."},
    "hidden_screw_clearance_bore_diameter": {"value": 2.7, "unit": "mm", "status": "provisional_candidate",
        "provenance": "Construction candidate for Phillips motor-front screw; M2.5 envelope seed, not physical measurement"},
    "hidden_screw_counterbore_diameter": {"value": 4.9, "unit": "mm", "status": "provisional_candidate",
        "provenance": "Provisional recessed head seat around candidate 4.7 mm Phillips pan head"},
    "hidden_screw_counterbore_depth": {"value": 1.8, "unit": "mm", "status": "provisional_candidate",
        "provenance": "Provisional head recess depth in front-case cone; pending cover-clearance validation"},
    "hidden_screw_thread_minor_diameter": {"value": 2.05, "unit": "mm", "status": "provisional_candidate",
        "provenance": "M2.5 tap-drill-scale pilot diameter candidate; thread standard remains unconfirmed"},
    "hidden_screw_thread_engagement": {"value": 2.5, "unit": "mm", "status": "provisional_candidate",
        "provenance": "Provisional blind threaded-hole engagement depth within the 3 mm motor front plate"},
    "hidden_screw_head_diameter": {"value": 4.7, "unit": "mm", "status": "provisional_candidate",
        "provenance": "Generic ISO 7045-style M2.5 Phillips pan-head envelope seed; candidate only"},
    "hidden_screw_head_height": {"value": 1.8, "unit": "mm", "status": "provisional_candidate",
        "provenance": "Generic Phillips pan-head envelope seed; candidate only"},
    "hidden_screw_shank_diameter": {"value": 2.5, "unit": "mm", "status": "provisional_candidate",
        "provenance": "Nominal M2.5 candidate shank diameter; thread form not modelled"},
    "hidden_screw_length": {"value": 8.0, "unit": "mm", "status": "provisional_candidate",
        "provenance": "Provisional under-head length; substrate engagement remains unresolved"},
    "terminal_retaining_thread_minor_diameter": {"value": 2.05, "unit": "mm", "status": "provisional_candidate",
        "provenance": "Separate PCB central retaining-screw pilot seed; M2.5 tap-drill-scale candidate only, not an identification or measurement of the photographed screw"},
    "terminal_retaining_thread_engagement": {"value": 2.0, "unit": "mm", "status": "provisional_candidate",
        "provenance": "Separate PCB retaining-screw blind engagement seed within the 3 mm motor front plate; actual screw length and thread remain unresolved"},
    "carrier_recess_inner_radius": {"value": 11.5, "unit": "mm", "status": "preliminary",
        "provenance": "Legacy integrated macro CARRIER_R_OUT; shared locating interface with carrier surround"},
    "carrier_recess_outer_radius": {"value": 12.5, "unit": "mm", "status": "preliminary",
        "provenance": "Legacy integrated macro MOTOR_RECESS_OUTER_RADIUS; visual placeholder"},
    "carrier_recess_depth": {"value": 1.0, "unit": "mm", "status": "user_provisional_placeholder",
        "provenance": "User by-eye placeholder 2026-12-12: concentric dome/voice-coil carrier locating relief B is 1 mm deep"},
    "lead_relief_count": {"value": 2, "unit": "count", "status": "user_observed_placeholder",
        "provenance": "User identifies two distinct wire-relief features C and D at the floor of carrier recess B; positions remain to be registered"},
    "lead_relief_depth": {"value": 0.5, "unit": "mm", "status": "user_provisional_placeholder",
        "provenance": "User by-eye placeholder 2026-12-12: each wire relief C/D is 0.5 mm deep from the floor of B"},
    "lead_relief_width": {"value": 1.0, "unit": "mm", "status": "preliminary",
        "provenance": "Unmeasured construction placeholder only; user has not supplied width"},
    "lead_relief_semicircle_radius": {"value": 0.5, "unit": "mm", "status": "preliminary",
        "provenance": "Derived construction placeholder: half of the 1.0 mm provisional relief width; no physical radius measurement"},
    "lead_relief_angle_c": {"value": 281.0, "unit": "deg", "status": "preliminary",
        "provenance": "Construction-only angle of the farthest radial tangent point of semicircular relief C, measured from A centre; not image-registered"},
    "lead_relief_angle_d": {"value": 101.0, "unit": "deg", "status": "preliminary",
        "provenance": "Construction-only angle of the farthest radial tangent point of semicircular relief D, measured from A centre; independent and not image-registered"},
    "fixing_pattern_count": {"value": 3, "unit": "count", "status": "observed",
        "provenance": "Three concealed motor-front screw heads in the bare-drive photograph, registered to the three larger motor-to-front-case apertures and the four drawing-defined Ø4.5 holes on Ø76 PCD"},
    "fixing_pattern_radius": {"value": 24.7, "unit": "mm", "status": "image_derived_preliminary",
        "provenance": "2026-12-11 registration: ratio of the three larger motor-to-front-case fixing-aperture circumradius (126.8 px) to the four outer flange-hole circumradius (195.1 px), multiplied by the drawing-defined Ø76 PCD radius (38 mm): 126.8/195.1*38 ≈ 24.7 mm. Manual image picks and perspective residual; provisional, not physical metrology."},
    "fixing_pattern_phase": {"value": 0.0, "unit": "deg", "status": "user_constrained_geometric_registration",
        "provenance": "User-defined angular relationship 2026-12-18: preserve the phase-plug radial-arm orientation at 0 + 120k degrees and register the motor screws to those arms. With the four flange holes at 45 + 90k degrees, each screw lies on a bisector between adjacent flange holes. This is a user-constrained geometric registration, not a new image measurement; it supersedes the earlier 84.2-degree image-fit estimate for the active screw pattern."},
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
    return float(_record(parameters, key)["value"])


def resolve_parameters(parameters=None):
    """Resolve motor and carrier-surround interface parameters together."""
    parameters = parameters or {}
    if "gap_axial_end" in parameters:
        supplied_end = parameters["gap_axial_end"]
        if isinstance(supplied_end, dict):
            supplied_end = supplied_end.get("value")
        authoritative_end = _value(parameters, "front_plate_depth")
        if supplied_end is None or abs(float(supplied_end) - authoritative_end) > 1e-9:
            raise ValueError(
                "gap_axial_end is derived from front_plate_depth and cannot be independently overridden"
            )
    values = {key: _value(parameters, key) for key in DEFAULT_PARAMETERS}
    values["registration_feature_count"] = int(values["registration_feature_count"])
    values["lead_relief_count"] = int(values["lead_relief_count"])
    values["fixing_pattern_count"] = int(values["fixing_pattern_count"])
    supplied_hidden_radius = parameters.get("hidden_screw_pattern_radius")
    if isinstance(supplied_hidden_radius, dict):
        supplied_hidden_radius = supplied_hidden_radius.get("value")
    if (supplied_hidden_radius is not None and
            abs(float(supplied_hidden_radius) - values["fixing_pattern_radius"]) > 1e-9):
        raise ValueError(
            "hidden_screw_pattern_radius is a compatibility alias of fixing_pattern_radius; "
            "edit the image-registered fixing_pattern_radius only"
        )
    values["hidden_screw_pattern_radius"] = values["fixing_pattern_radius"]
    # One authoritative radial clearance derives the front-plate bore ID.
    values["gap_outer_id"] = values["pole_piece_od"] + 2.0 * values["magnetic_gap_radial_clearance"]
    # The pole-piece top terminates at the front plate inner-face datum.
    values["gap_axial_end"] = values["front_plate_depth"]
    validate_parameters(values)
    return values


def validate_parameters(v):
    if not (v["pole_piece_od"] > 0 and v["magnetic_gap_radial_clearance"] > 0
            and v["gap_outer_id"] < 2 * v["front_plate_radius"]):
        raise ValueError("Motor pole/gap/plate radial envelopes are not nested")
    if v["central_land_outer_diameter"] >= 2 * v["front_plate_radius"]:
        raise ValueError("Central land exceeds motor front-plate envelope")
    if v["gap_axial_end"] <= v["gap_axial_start"]:
        raise ValueError("Magnetic-gap axial interval is inverted")
    if not (0 < v["carrier_recess_inner_radius"] < v["carrier_recess_outer_radius"] < v["front_plate_radius"]):
        raise ValueError("Carrier-surround recess radii are not nested inside the motor plate")
    if not (0 < v["carrier_recess_depth"] <= v["front_plate_depth"]):
        raise ValueError("Carrier-surround recess depth must fit within the motor front plate")
    if v["lead_relief_count"] != 2 or v["lead_relief_width"] <= 0 or v["lead_relief_depth"] <= 0 or v["lead_relief_semicircle_radius"] <= 0:
        raise ValueError("Two positive-depth semicircular wire reliefs C/D are required")
    if abs(2.0 * v["lead_relief_semicircle_radius"] - v["lead_relief_width"]) > 1e-6:
        raise ValueError("C/D semicircle diameter must equal the provisional relief width")
    recess_width = v["carrier_recess_outer_radius"] - v["carrier_recess_inner_radius"]
    if v["lead_relief_semicircle_radius"] > recess_width:
        raise ValueError("C/D semicircle must fit within B annular width")
    if v["carrier_recess_depth"] + v["lead_relief_depth"] > v["front_plate_depth"]:
        raise ValueError("C/D relief depth extends beyond the motor front plate")
    if v["fixing_pattern_count"] != 3 or v["fixing_pattern_radius"] <= 0:
        raise ValueError("The image-registered motor-front screw pattern requires exactly three positive-radius locations")
    if abs(v["hidden_screw_pattern_radius"] - v["fixing_pattern_radius"]) > 1e-9:
        raise ValueError("Concealed motor screw pattern must use the authoritative flange-registered fixing pattern")
    if (v["fixing_pattern_radius"] +
            v["hidden_screw_counterbore_diameter"] / 2.0 >=
            v["front_plate_radius"]):
        raise ValueError("Concealed motor-front counterbores exceed the front-plate outer envelope")
    if v["registration_feature_count"] != 3 or v["registration_feature_radius"] <= 0:
        raise ValueError("Three concealed motor-front screw locations are required")
    if not (0 < v["terminal_retaining_thread_minor_diameter"] < v["hidden_screw_clearance_bore_diameter"]
            and 0 < v["terminal_retaining_thread_engagement"] <= v["front_plate_depth"]):
        raise ValueError("PCB retaining-screw pilot dimensions must fit within the motor front plate")
    if not (0 < v["hidden_screw_thread_minor_diameter"] < v["hidden_screw_shank_diameter"]
            and v["hidden_screw_shank_diameter"] < v["hidden_screw_clearance_bore_diameter"]
            and v["hidden_screw_head_diameter"] < v["hidden_screw_counterbore_diameter"]
            and v["hidden_screw_pattern_radius"] - v["hidden_screw_counterbore_diameter"] / 2.0 > v["gap_outer_id"] / 2.0
            and 0 < v["hidden_screw_counterbore_depth"] <= v["front_plate_depth"]
            and v["hidden_screw_head_height"] <= v["hidden_screw_counterbore_depth"]
            and 0 < v["hidden_screw_thread_engagement"] <= v["front_plate_depth"]
            and v["hidden_screw_shank_diameter"] > 0
            and v["hidden_screw_length"] > 0):
        raise ValueError("Concealed Phillips screw and motor-face thread candidate envelopes are inconsistent")


def lead_relief_angles(v):
    """Angles of C/D farthest radial tangent points, viewed from A's centre."""
    return (v["lead_relief_angle_c"], v["lead_relief_angle_d"])


def lead_relief_tangent_points(v):
    """Project each farthest tangent direction onto A's outer circumference."""
    import math
    radius = v["gap_outer_id"] / 2.0
    return tuple((radius * math.cos(math.radians(a)),
                  radius * math.sin(math.radians(a)))
                 for a in lead_relief_angles(v))


def _semicircular_relief(radius, outer_radius, angle, z, depth):
    """Outward-facing half-disc; its farthest point is at outer_radius on angle."""
    import FreeCAD as App
    import Part
    centre = App.Vector(outer_radius - radius, 0, z)
    arc = Part.makeCircle(radius, centre, App.Vector(0, 0, 1), -90, 90)
    upper = App.Vector(outer_radius - radius, radius, z)
    lower = App.Vector(outer_radius - radius, -radius, z)
    diameter = Part.makeLine(upper, lower)
    face = Part.Face(Part.Wire([arc, diameter]))
    solid = face.extrude(App.Vector(0, 0, depth))
    solid.rotate(App.Vector(0, 0, z), App.Vector(0, 0, 1), angle)
    return solid


def registration_feature_centres(v):
    """Legacy visual datum centres; not used for the provisional host screw seats."""
    import math
    return tuple((v["registration_feature_radius"] * math.cos(math.radians(90.0 + 120.0 * i)),
                  v["registration_feature_radius"] * math.sin(math.radians(90.0 + 120.0 * i)))
                 for i in range(v["registration_feature_count"]))


def hidden_screw_centres(v):
    """Return the three motor screw seats from the flange-referenced pattern.

    The phase is in the component's +X-right / +Y-up FreeCAD frame. The
    small central Ø7.1 drawing datum and four flange holes are distinct
    feature groups; these are the three photographed outer motor screws.
    """
    return fixing_pattern_centres(v)


def fixing_pattern_centres(v):
    """Return the image-registered three motor screw centres in FreeCAD XY."""
    import math
    return tuple((v["fixing_pattern_radius"] * math.cos(math.radians(
                     v["fixing_pattern_phase"] + 360.0 * i / v["fixing_pattern_count"])),
                  v["fixing_pattern_radius"] * math.sin(math.radians(
                     v["fixing_pattern_phase"] + 360.0 * i / v["fixing_pattern_count"])))
                 for i in range(v["fixing_pattern_count"]))


def _set_string_property(obj, name, value, group="Evidence"):
    if name not in obj.PropertiesList:
        obj.addProperty("App::PropertyString", name, group)
    setattr(obj, name, str(value))


def build(doc, parameters=None, context=None):
    """Create/update motor-front features; assembly owns final placement."""
    import math
    import FreeCAD as App
    import Part

    parameters = parameters or {}
    context = context or {}
    v = resolve_parameters(parameters)

    # Plate is a local envelope; central land and pole piece are separate
    # features so their topology and parameters remain independently editable.
    plate_shape = Part.makeCylinder(v["front_plate_radius"], v["front_plate_depth"])
    # A: central annular magnetic-gap clearance. The pole and outer boundary
    # remain separate component/reference envelopes; the plate owns this void.
    gap_outer_cutter = Part.makeCylinder(v["gap_outer_id"] / 2.0,
        v["front_plate_depth"] + 0.2, App.Vector(0, 0, -0.1))
    gap_inner_plug = Part.makeCylinder(v["pole_piece_od"] / 2.0,
        v["front_plate_depth"] + 0.4, App.Vector(0, 0, -0.2))
    gap_void_shape = gap_outer_cutter.cut(gap_inner_plug)
    # A through-bore belongs to the front plate. Subtracting only the annulus
    # would leave a central island and duplicate separately modelled pole material.
    plate_shape = plate_shape.cut(gap_outer_cutter)
    recess_outer = Part.makeCylinder(v["carrier_recess_outer_radius"],
        v["carrier_recess_depth"], App.Vector(0, 0, 0))
    recess_inner = Part.makeCylinder(v["carrier_recess_inner_radius"],
        v["carrier_recess_depth"], App.Vector(0, 0, 0))
    plate_shape = plate_shape.cut(recess_outer.cut(recess_inner))
    # Blind threaded-hole representations receive the rearward screw shanks.
    # Head counterbores belong to the front-case cone, not this motor plate.
    # Thread helices are intentionally not modelled.
    for x, y in hidden_screw_centres(v):
        threaded_pilot = Part.makeCylinder(
            v["hidden_screw_thread_minor_diameter"] / 2.0,
            v["hidden_screw_thread_engagement"],
            App.Vector(x, y, 0.0)
        )
        plate_shape = plate_shape.cut(threaded_pilot)
    # The PCB has a separate central retaining screw, visible in the terminal
    # close-up. Its XY centre is supplied by the assembled PCB reference after
    # transforming that case-owned point into motor-local coordinates.
    terminal_hole_xy = context.get("terminal_retaining_screw_centre_xy")
    if terminal_hole_xy is not None:
        terminal_x, terminal_y = (float(terminal_hole_xy[0]), float(terminal_hole_xy[1]))
        if math.hypot(terminal_x, terminal_y) + v["terminal_retaining_thread_minor_diameter"] / 2.0 >= v["front_plate_radius"]:
            raise ValueError("PCB retaining-screw pilot lies outside the motor front plate")
        if math.hypot(terminal_x, terminal_y) - v["terminal_retaining_thread_minor_diameter"] / 2.0 <= v["gap_outer_id"] / 2.0:
            raise ValueError("PCB retaining-screw pilot intersects the magnetic-gap opening")
        if any(math.hypot(terminal_x - x, terminal_y - y) <=
               (v["terminal_retaining_thread_minor_diameter"] + v["hidden_screw_thread_minor_diameter"]) / 2.0
               for x, y in hidden_screw_centres(v)):
            raise ValueError("PCB retaining-screw pilot overlaps a concealed motor-fixing receiver")
        terminal_pilot = Part.makeCylinder(
            v["terminal_retaining_thread_minor_diameter"] / 2.0,
            v["terminal_retaining_thread_engagement"],
            App.Vector(terminal_x, terminal_y, 0.0)
        )
        plate_shape = plate_shape.cut(terminal_pilot)
    # C and D are outward-facing semicircular wire reliefs cut from B's floor.
    # Each angle is the ray from A's centre through the relief's farthest
    # radial tangent point, which lies on A's outer circumference.
    for angle in lead_relief_angles(v):
        relief = _semicircular_relief(
            v["lead_relief_semicircle_radius"],
            v["carrier_recess_outer_radius"], angle,
            v["carrier_recess_depth"], v["lead_relief_depth"])
        plate_shape = plate_shape.cut(relief)
    plate = doc.getObject("MotorFrontPlate")
    if plate is None:
        plate = doc.addObject("Part::Feature", "MotorFrontPlate")
    elif plate.TypeId != "Part::Feature":
        raise TypeError("MotorFrontPlate exists but is not a Part::Feature")
    plate.Shape = plate_shape
    plate.Label = "Motor face — front plate, carrier recess and blind threaded receiving holes"

    land_r = v["central_land_outer_diameter"] / 2.0
    land_outer = Part.makeCylinder(land_r, v["central_land_height"],
                                   App.Vector(0, 0, v["front_plate_depth"]))
    land_inner = Part.makeCylinder(v["gap_outer_id"] / 2.0,
                                   v["central_land_height"] + 0.2,
                                   App.Vector(0, 0, v["front_plate_depth"] - 0.1))
    land_shape = land_outer.cut(land_inner)
    land = doc.getObject("MotorCentralAnnularLand")
    if land is None:
        land = doc.addObject("Part::Feature", "MotorCentralAnnularLand")
    elif land.TypeId != "Part::Feature":
        raise TypeError("MotorCentralAnnularLand exists but is not a Part::Feature")
    land.Shape = land_shape
    land.Label = "Motor central concentric land — provisional step"

    pole_shape = Part.makeCylinder(v["pole_piece_od"] / 2.0,
                                   v["front_plate_depth"] - v["gap_axial_start"],
                                   App.Vector(0, 0, v["gap_axial_start"]))
    pole = doc.getObject("MotorPolePieceEnvelope")
    if pole is None:
        pole = doc.addObject("Part::Feature", "MotorPolePieceEnvelope")
    elif pole.TypeId != "Part::Feature":
        raise TypeError("MotorPolePieceEnvelope exists but is not a Part::Feature")
    pole.Shape = pole_shape
    pole.Label = "Central pole piece — separate CAD representation, integral motor member"

    # A explicit magnetic-gap void reference, separate from both material
    # envelopes so it can be inspected as the clearance space.
    gap_void = doc.getObject("MotorMagneticGapVoid")
    if gap_void is None:
        gap_void = doc.addObject("Part::Feature", "MotorMagneticGapVoid")
    elif gap_void.TypeId != "Part::Feature":
        raise TypeError("MotorMagneticGapVoid exists but is not a Part::Feature")
    gap_void.Shape = gap_void_shape
    gap_void.Label = "A — magnetic gap clearance reference"

    # Outer gap boundary represented as a cylindrical reference surface
    # solid. It is not fused with the pole piece or plate.
    gap_outer = doc.getObject("MotorGapOuterBoundary")
    if gap_outer is None:
        gap_outer = doc.addObject("Part::Feature", "MotorGapOuterBoundary")
    elif gap_outer.TypeId != "Part::Feature":
        raise TypeError("MotorGapOuterBoundary exists but is not a Part::Feature")
    gap_outer.Shape = Part.makeCylinder(v["gap_outer_id"] / 2.0,
        v["gap_axial_end"] - v["gap_axial_start"],
        App.Vector(0, 0, v["gap_axial_start"]))
    gap_outer.Label = "Magnetic-gap outer boundary reference"

    # C/D angular datums are visible point references on A's outer circumference.
    tangent_points = lead_relief_tangent_points(v)
    tangent_refs = doc.getObject("MotorCDTangentDatumPoints")
    if tangent_refs is None:
        tangent_refs = doc.addObject("Part::Feature", "MotorCDTangentDatumPoints")
    elif tangent_refs.TypeId != "Part::Feature":
        raise TypeError("MotorCDTangentDatumPoints exists but is not a Part::Feature")
    tangent_refs.Shape = Part.makeCompound([
        Part.Vertex(App.Vector(x, y, 0)) for x, y in tangent_points
    ])
    tangent_refs.Label = "C/D farthest-tangent angular datums on A circumference"
    _set_string_property(tangent_refs, "ModelBoundary",
        "Two point references on A outer circumference; each lies on the A-centred ray through the farthest tangent point of semicircular C or D")

    # Three drawing-visible central features are separate reference markers.
    markers = doc.getObject("MotorCentralRegistrationFeatures")
    if markers is None:
        markers = doc.addObject("Part::Feature", "MotorCentralRegistrationFeatures")
    elif markers.TypeId != "Part::Feature":
        raise TypeError("MotorCentralRegistrationFeatures exists but is not a Part::Feature")
    marker_shapes = []
    for i in range(int(v["registration_feature_count"])):
        a = math.radians(90.0 + 120.0 * i)
        x = v["registration_feature_radius"] * math.cos(a)
        y = v["registration_feature_radius"] * math.sin(a)
        marker_shapes.append(Part.Vertex(App.Vector(x, y, v["front_plate_depth"])))
    markers.Shape = Part.makeCompound(marker_shapes)
    markers.Label = "Three central drawing datum vertices — not the outer motor screws"

    objects = {
        "front_plate": plate, "central_land": land, "pole_piece": pole,
        "gap_void": gap_void, "gap_outer_boundary": gap_outer,
        "lead_relief_tangent_datums": tangent_refs,
        "registration_features": markers,
    }
    parent = context.get("parent")
    for obj in objects.values():
        if parent is not None and obj not in parent.Group:
            parent.addObject(obj)
        _set_string_property(obj, "ComponentID", COMPONENT_ID, "Component")
        _set_string_property(obj, "BuilderSource", "ft17h.components.motor")
        _set_string_property(obj, "EvidenceStatus",
            "Front annular boundaries are image-derived preliminary parameters; axial section is provisional")
        for key in DEFAULT_PARAMETERS:
            rec = _record(parameters, key)
            p = "Parameter_" + key
            _set_string_property(obj, p + "_Value", rec.get("value"))
            _set_string_property(obj, p + "_Unit", rec.get("unit", ""))
            _set_string_property(obj, p + "_Status", rec.get("status", ""))
            _set_string_property(obj, p + "_Provenance", rec.get("provenance", ""))

    if terminal_hole_xy is not None:
        _set_string_property(plate, "TerminalCarrierRetainingPilotStatus",
            "Separate blind threaded pilot for the PCB central retaining screw observed in fostex_ft17h-terminals.jpg; centre is derived from the paired PCB carrier reference transformed into motor-local XY. Screw size and engagement remain provisional.")
        _set_string_property(plate, "TerminalCarrierRetainingPilotCentreXY",
            "(%.4f, %.4f) mm motor-local" % (terminal_x, terminal_y))
    _set_string_property(plate, "HiddenFastenerSeatStatus",
        "Three photographed motor-front Phillips screw seats registered to the three larger front-case apertures and four Ø76 PCD flange holes: provisional image-derived radius %.3f mm, phase %.1f degrees in +X-right/+Y-up. MotorFrontPlate owns blind threaded pilot representations only; head counterbores are owned by the front-case cone. The separate Ø7.1 mm central drawing datum and four flange screws are not this pattern. M2.5 candidate seat/head dimensions remain provisional; substrate thread engagement is unresolved." %
        (v["fixing_pattern_radius"], v["fixing_pattern_phase"]))
    _set_string_property(plate, "HiddenFastenerEntrySide",
        "Front-facing motor plate at local Z=0; blind threaded pilot extends +Z into plate")
    _set_string_property(plate, "HiddenFastenerAxisDirection",
        "Screw shank enters from front/cone side and extends +Z rearward into the blind threaded receiver")
    _set_string_property(plate, "HiddenFastenerPatternRegistration",
        "Three larger photographed motor screw positions: r=%.3f mm, phase=%.1f deg +Y-up, registered relative to four drawing-defined flange holes on Ø76 PCD; image-derived preliminary" %
        (v["fixing_pattern_radius"], v["fixing_pattern_phase"]))
    _set_string_property(plate, "LocatingRecessStatus",
        "B is the concentric carrier locating relief (1 mm provisional depth); C and D are outward-facing semicircular wire reliefs cut from its floor (0.5 mm provisional depth each). Each semicircle's farthest radial tangent point defines its angle from A centre, projected onto A's outer circumference. Plan dimensions and angular positions remain provisional.")
    _set_string_property(plate, "LeadReliefStatus",
        "Two outward-facing semicircular wire-relief cuts C/D begin at the floor of B. Each angle is defined by the farthest radial tangent point from A centre, projected onto A outer circumference. Count and depth are user-supplied provisional placeholders; semicircle radius is half the provisional width. Angles remain independent construction placeholders, not image-registered; no diametric relationship is asserted.")
    _set_string_property(plate, "FixingPatternStatus",
        "Three outer motor-front screw locations are derived from the three larger front-case fixing apertures registered to the four drawing-defined Ø76 PCD flange holes. Radius %.3f mm and phase %.1f degrees in FreeCAD +Y-up are image-derived preliminary values. These are the concealed Phillips screw seat centres; they are not the separate Ø7.1 mm central drawing datum or the four flange fasteners." %
        (v["fixing_pattern_radius"], v["fixing_pattern_phase"]))
    _set_string_property(plate, "ModelBoundary", "Motor-front envelope with carrier locating recess; rear magnet stack and detailed motor internals not inferred")
    _set_string_property(land, "ModelBoundary", "Separate broader concentric step; exact axial section unresolved")
    _set_string_property(pole, "ModelBoundary", "Separate pole-piece material envelope from provisional lower axial station to the front plate inner-face datum; not a full magnetic circuit")
    _set_string_property(pole, "PhysicalAssemblyRole",
        "Integral member of the magnetic motor assembly; represented as a separate CAD component for geometry, parameters and interface control")
    _set_string_property(pole, "Replaceability",
        "Not modelled as an independently replaceable/service part")
    _set_string_property(plate, "PolePieceRelationship",
        "The front plate has a through-bore; the pole piece is a separate CAD component and integral physical member of the motor magnetic assembly. Bore ID is derived from pole-piece OD plus twice the single radial magnetic-gap clearance. Pole-piece top terminates at the front plate inner-face datum (local Z=front_plate_depth). No front-plate/pole-piece material overlap is intended.")
    _set_string_property(gap_void, "ModelBoundary", "A — annular magnetic-gap clearance volume between front-plate through-bore and pole-piece OD; dimensions remain preliminary")
    _set_string_property(gap_outer, "ModelBoundary", "Cylindrical outer gap boundary reference; ID derived from pole-piece OD plus twice radial clearance; not fused to plate or pole")
    _set_string_property(markers, "ModelBoundary", "Separate central drawing-visible three-point datum at provisional 7.1 mm radius; not the three outer motor-front screw heads in the bare-drive photograph and not the four flange holes. Marker vertices are references only, not bores or counterbores.")
    if "placement" in context:
        for obj in objects.values():
            obj.Placement = context["placement"]
    doc.recompute()
    return {
        "component_id": COMPONENT_ID, "objects": objects,
        "interfaces": ("voice_coil_magnetic_gap_fit",),
        "references": {
            "gap_start": v["gap_axial_start"], "gap_end": v["gap_axial_end"],
            "carrier_recess_inner_radius": v["carrier_recess_inner_radius"],
            "carrier_recess_outer_radius": v["carrier_recess_outer_radius"],
            "carrier_recess_depth": v["carrier_recess_depth"],
            "lead_relief_angles": lead_relief_angles(v),
            "lead_relief_tangent_points_on_A": tangent_points,
            "motor_fixing_centres": fixing_pattern_centres(v),
            "terminal_retaining_hole_centre_xy": (terminal_x, terminal_y) if terminal_hole_xy is not None else None,
            "terminal_retaining_hole_diameter": v["terminal_retaining_thread_minor_diameter"] if terminal_hole_xy is not None else None,
            "terminal_retaining_hole_engagement": v["terminal_retaining_thread_engagement"] if terminal_hole_xy is not None else None,
        },
        "parameters": v,
    }
