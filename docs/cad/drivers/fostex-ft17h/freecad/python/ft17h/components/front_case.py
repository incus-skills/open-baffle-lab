"""FT17H front-case and horn-passage builder.

Preserves the integrated macro's separate hollow front shell and revolved
tractrix horn-wall Body. Both are generated in component-local coordinates;
the assembly orchestrator supplies their physical placements.
"""
import math

COMPONENT_ID = "front_case"
DEFAULT_PARAMETERS = {
    "front_case_radius": {"value": 30.0, "unit": "mm", "status": "preliminary",
                          "provenance": "Integrated macro raster-derived external radius"},
    "front_case_length": {"value": 20.5, "unit": "mm", "status": "derived",
                          "provenance": "Integrated macro stations Z=3.0 to Z=23.5"},
    "case_wall_thickness": {"value": 1.0, "unit": "mm", "status": "preliminary",
                            "provenance": "Established modelling seed; not measured manufactured wall"},
    "terminal_cutout_width": {"value": 29.6, "unit": "mm", "status": "user_confirmed",
                              "provenance": "User-specified terminal-board case opening"},
    "terminal_cutout_height": {"value": 5.3, "unit": "mm", "status": "user_confirmed",
                               "provenance": "User-specified terminal-board case opening"},
    "terminal_cutout_centre_from_rear": {"value": 22.0, "unit": "mm", "status": "user_confirmed",
                                         "provenance": "User-confirmed centreline distance from rear datum"},
    "terminal_cutout_azimuth_deg": {"value": 0.0, "unit": "deg", "status": "user_confirmed",
                                   "provenance": "User photo registration 2026-12-18: fostex_ft17h-bare-drive-with-phase-plug.jpg places the terminal carrier at the lower (-Y) side of the motor front face, and fostex_ft17h-terminals.jpg identifies its central retaining screw. This supersedes the erroneous +X/-X wall placements. The PCB and case opening share this case-owned 0-degree azimuth; phase-plug and three concealed motor-fixing screw positions remain unchanged."},
    "rear_depth_from_flange_rear": {"value": 38.5, "unit": "mm", "status": "drawing_specified",
                                    "provenance": "Integrated macro drawing-stated rear depth"},
    "overall_depth_drawing": {"value": 49.5, "unit": "mm", "status": "drawing_specified",
                              "provenance": "Integrated macro drawing-stated overall depth from horn-top datum"},
    "flange_thickness": {"value": 3.0, "unit": "mm", "status": "preliminary",
                         "provenance": "Integrated macro raster-derived placeholder"},
    "horn_mouth_id": {"value": 40.0, "unit": "mm", "status": "preliminary",
                      "provenance": "Raster-derived from the innermost horn-mouth boundary in fostex_FT17H.png top elevation; 43 mm outer ring is not the tractrix internal diameter. Approximate pending calibrated registration."},
    "horn_throat_id": {"value": 16.9, "unit": "mm", "status": "preliminary",
                       "provenance": "User-identified concentric boundary; approximate/raster-derived"},
    "horn_wall_thickness": {"value": 0.8, "unit": "mm", "status": "user_confirmed",
                            "provenance": "User-specified first-pass normal-offset wall assumption"},
    "horn_mouth_flat_width": {
        "value": 0.8, "unit": "mm", "status": "user_confirmed",
        "provenance": "User-confirmed 0.8 mm radial extension beyond the nominal wall envelope, shown in the top elevation; the present 0.8 mm wall plus 0.8 mm extension yields a 1.6 mm total inner-ID-to-OD annular width.",
    },
    "horn_protrusion_from_cover": {
        "value": 0.1, "unit": "mm", "status": "calculated",
        "provenance": "Calculated from the drawing-defined 49.5 mm horn-mouth-to-rear-case distance and the established cover/rear-case datums. The former 1.0 mm user-confirmed value is superseded as an active constraint; its 0.9 mm discrepancy is retained in the continuation history.",
    },
    "horn_sample_count": {"value": 41, "unit": "count", "status": "preliminary",
                          "provenance": "Integrated macro numerical meridian sampling choice"},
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

def terminal_cutout_interface(parameters=None):
    """Return the case-owned terminal opening in front-case local coordinates."""
    parameters = parameters or {}
    radius = float(_value(parameters, "front_case_radius"))
    width = float(_value(parameters, "terminal_cutout_width"))
    height = float(_value(parameters, "terminal_cutout_height"))
    rear_depth = float(_value(parameters, "rear_depth_from_flange_rear"))
    from_rear = float(_value(parameters, "terminal_cutout_centre_from_rear"))
    azimuth = float(_value(parameters, "terminal_cutout_azimuth_deg"))
    if min(radius, width, height) <= 0:
        raise ValueError("Terminal cutout dimensions and case radius must be positive")
    if width >= 2.0 * radius or height >= float(_value(parameters, "front_case_length")):
        raise ValueError("Terminal cutout exceeds the front-case envelope")
    return {
        "case_radius": radius,
        "opening_width": width,
        "opening_height": height,
        "centre_x": radius * math.sin(math.radians(azimuth)),
        "centre_y": -radius * math.cos(math.radians(azimuth)),
        "centre_z": rear_depth - from_rear,
        "centre_from_rear": from_rear,
        "azimuth_deg": azimuth,
    }


def _set_string_property(obj, name, value, group="Evidence"):
    if name not in obj.PropertiesList:
        obj.addProperty("App::PropertyString", name, group)
    setattr(obj, name, str(value))


def _tractrix_axial_from_mouth(mouth_radius, radius):
    if radius <= 0.0 or radius > mouth_radius:
        raise ValueError("Tractrix radius must be in (0, mouth radius]")
    q = math.sqrt(max(0.0, mouth_radius * mouth_radius - radius * radius))
    return mouth_radius * math.log((mouth_radius + q) / radius) - q


def _build_horn_meridian(mouth_radius, throat_radius, wall, sample_count,
                         mouth_flat_width=0.8):
    if sample_count < 3:
        raise ValueError("Tractrix sample_count must be at least 3")
    throat_depth = _tractrix_axial_from_mouth(mouth_radius, throat_radius)
    theta_throat = math.asin(throat_radius / mouth_radius)
    inner = []
    for index in range(sample_count):
        theta = math.pi / 2.0 + (theta_throat - math.pi / 2.0) * index / (sample_count - 1)
        radius = mouth_radius * math.sin(theta)
        axial = _tractrix_axial_from_mouth(mouth_radius, radius)
        inner.append((radius, axial))

    # Preserve the integrated macro's throat-to-mouth expansion, convexity
    # and constant-tangent-length checks.
    throat_to_mouth = list(reversed(inner))
    axial_from_throat = [throat_depth - z for radius, z in throat_to_mouth]
    radii = [radius for radius, z in throat_to_mouth]
    areas = [math.pi * radius * radius for radius in radii]
    slopes = []
    for index in range(len(throat_to_mouth) - 1):
        ds = axial_from_throat[index + 1] - axial_from_throat[index]
        dr = radii[index + 1] - radii[index]
        darea = areas[index + 1] - areas[index]
        if ds <= 0.0 or dr <= 0.0 or darea <= 0.0:
            raise RuntimeError("Tractrix passage must expand monotonically throat-to-mouth")
        slopes.append(dr / ds)
    for index in range(len(slopes) - 1):
        if slopes[index + 1] <= slopes[index] + 1e-9:
            raise RuntimeError("Tractrix meridian is not convex throat-to-mouth")

    tangent_lengths = []
    for index in range(1, len(inner) - 1):
        x0, x1 = inner[index - 1][1], inner[index + 1][1]
        r0, r1 = inner[index - 1][0], inner[index + 1][0]
        dr_dx = (r1 - r0) / (x1 - x0)
        if dr_dx >= 0.0:
            raise RuntimeError("Tractrix tangent orientation is reversed")
        tangent_run = -inner[index][0] / dr_dx
        tangent_lengths.append(math.hypot(tangent_run, inner[index][0]))
    max_error = max(abs(value - mouth_radius) for value in tangent_lengths)
    tolerance = max(0.05, mouth_radius * 0.005)
    if max_error > tolerance:
        raise RuntimeError(
            "Tractrix tangent-length error %.4f mm exceeds %.4f mm" %
            (max_error, tolerance)
        )

    if mouth_flat_width <= 0.0:
        raise ValueError("Horn-mouth flat annular edge width must be positive")
    outer = []
    for index, (radius, axial) in enumerate(inner):
        p0 = inner[max(0, index - 1)]
        p1 = inner[min(len(inner) - 1, index + 1)]
        dr = p1[0] - p0[0]
        dz = p1[1] - p0[1]
        length = math.hypot(dr, dz)
        if length <= 1e-9:
            raise RuntimeError("Degenerate tractrix sample tangent")
        nr, nz = dz / length, -dr / length
        outer.append((radius + wall * nr, axial + wall * nz))
    # Keep the natural normal-offset endpoint. At the tractrix mouth this
    # lies above the inner mouth plane (the wall thickness is axial here).
    # The revolution profile adds a RADIAL top land from this point to the
    # outer diameter, then a constant-radius VERTICAL OD wall to z=0.
    # Do not force this point radially outward: that creates the visible
    # diagonal bevel between the final offset-tractrix sample and the rim.
    return inner, outer, throat_depth, max_error, tolerance, areas[-1] / areas[0]



def _build_horn_revolution_profile(inner_profile, outer_profile, mouth_radius,
                                   wall, mouth_flat_width):
    """Return a closed meridian with a flat mouth land and square OD corner."""
    if not inner_profile or not outer_profile:
        raise ValueError("Horn meridian profiles must not be empty")
    outer_diameter_radius = mouth_radius + wall + mouth_flat_width
    mouth_outer_wall = outer_profile[0]
    return (
        list(inner_profile) + list(reversed(outer_profile)) +
        [(outer_diameter_radius, mouth_outer_wall[1]),
         (outer_diameter_radius, 0.0)]
    )


def build(doc, parameters=None, context=None):
    """Build front shell and horn passage; assembly placements are external."""
    import FreeCAD as App
    import Part
    import Sketcher  # noqa: F401 - native FreeCAD sketch support

    parameters = parameters or {}
    context = context or {}
    radius = float(_value(parameters, "front_case_radius"))
    length = float(_value(parameters, "front_case_length"))
    case_wall = float(_value(parameters, "case_wall_thickness"))
    slot_width = float(_value(parameters, "terminal_cutout_width"))
    slot_height = float(_value(parameters, "terminal_cutout_height"))
    slot_from_rear = float(_value(parameters, "terminal_cutout_centre_from_rear"))
    rear_depth = float(_value(parameters, "rear_depth_from_flange_rear"))
    overall_depth = float(_value(parameters, "overall_depth_drawing"))
    flange_thickness = float(_value(parameters, "flange_thickness"))
    mouth_radius = float(_value(parameters, "horn_mouth_id")) / 2.0
    throat_radius = float(_value(parameters, "horn_throat_id")) / 2.0
    horn_wall = float(_value(parameters, "horn_wall_thickness"))
    mouth_flat_width = float(_value(parameters, "horn_mouth_flat_width"))
    horn_protrusion = float(_value(parameters, "horn_protrusion_from_cover"))
    sample_count = int(_value(parameters, "horn_sample_count"))

    if min(radius, length, case_wall, slot_width, slot_height, mouth_radius,
           throat_radius, horn_wall, mouth_flat_width, horn_protrusion) <= 0:
        raise ValueError("Front-case and horn dimensions must be positive")
    if case_wall >= radius or throat_radius >= mouth_radius:
        raise ValueError("Invalid front-case wall or horn radii")
    if slot_width <= 0 or slot_height >= length:
        raise ValueError("Invalid terminal cutout dimensions")

    # Front shell local Z=0 corresponds to the integrated macro's global Z=3.
    outer = Part.makeCylinder(radius, length, App.Vector(0, 0, 0), App.Vector(0, 0, 1))
    inner = Part.makeCylinder(
        radius - case_wall, length + 0.2,
        App.Vector(0, 0, -0.1), App.Vector(0, 0, 1)
    )
    shell = outer.cut(inner)
    # Terminal opening is centred horizontally and on the lower (-Y) wall.
    # The shell is cylindrical: a constant case_wall+2 cutter depth does not
    # reach the inner wall at the lateral edges of this wide opening. Extend
    # the cut just beyond the inner-wall chord at half opening width. This
    # preserves the user-confirmed X/Z opening dimensions and rear datum.
    slot_centre_local_z = rear_depth - slot_from_rear
    inner_wall_radius = radius - case_wall
    inner_half_chord_squared = inner_wall_radius ** 2 - (slot_width / 2.0) ** 2
    if inner_half_chord_squared <= 0.0:
        raise ValueError("Terminal opening is too wide to pass through the inner case wall")
    slot_start_y = -radius - 1.0
    slot_end_y = -math.sqrt(inner_half_chord_squared) + 1.0
    slot_depth = slot_end_y - slot_start_y
    slot = Part.makeBox(
        slot_width, slot_depth, slot_height,
        App.Vector(-slot_width / 2.0, slot_start_y,
                   slot_centre_local_z - slot_height / 2.0)
    )
    slot.rotate(
        App.Vector(0, 0, 0), App.Vector(0, 0, 1),
        float(_value(parameters, "terminal_cutout_azimuth_deg"))
    )
    shell = shell.cut(slot)

    case = doc.getObject("FrontCaseOuterEnvelope")
    if case is None:
        case = doc.addObject("Part::Feature", "FrontCaseOuterEnvelope")
    elif case.TypeId != "Part::Feature":
        raise TypeError("FrontCaseOuterEnvelope exists but is not a Part::Feature")
    parent = context.get("parent")
    if parent is not None and case not in parent.Group:
        parent.addObject(case)
    case.Label = "Horn-incorporating front case — hollow %.3g mm wall placeholder" % case_wall
    case.Shape = shell

    # Horn mouth local Z=0; the assembly later places it at the derived
    # mouth-top station. Preserve the integrated tractrix sampling and checks.
    inner_profile, outer_profile, throat_depth, tangent_error, tangent_tol, area_ratio = (
        _build_horn_meridian(mouth_radius, throat_radius, horn_wall, sample_count,
                             mouth_flat_width)
    )
    horn = doc.getObject("TractrixHorn")
    if horn is None:
        horn = doc.addObject("PartDesign::Body", "TractrixHorn")
    elif horn.TypeId != "PartDesign::Body":
        raise TypeError("TractrixHorn exists but is not a PartDesign::Body")
    if parent is not None and horn not in parent.Group:
        parent.addObject(horn)
    for child in reversed(list(horn.Group)):
        doc.removeObject(child.Name)
    horn.Label = "Horn passage — tractrix first approximation, %.3g mm wall" % horn_wall
    sketch = horn.newObject("Sketcher::SketchObject", "TractrixHornSection")
    sketch.Label = "Horn meridian — tractrix ID and normal-offset wall"
    sketch.Placement = App.Placement(
        App.Vector(0, 0, 0), App.Rotation(App.Vector(1, 0, 0), 90)
    )
    # Revolve the tractrix through the inner mouth diameter. Preserve the
    # natural normal-offset outer-wall mouth station; continue radially from
    # that station to the OD, then descend at constant radius to the mouth
    # plane. The exposed OD is a vertical cylindrical face, not a bevel.
    profile = _build_horn_revolution_profile(
        inner_profile, outer_profile, mouth_radius, horn_wall, mouth_flat_width
    )
    for index, point in enumerate(profile):
        following = profile[(index + 1) % len(profile)]
        sketch.addGeometry(
            Part.LineSegment(
                App.Vector(point[0], point[1], 0),
                App.Vector(following[0], following[1], 0)
            ), False
        )
    doc.recompute()
    revolution = horn.newObject("PartDesign::Revolution", "TractrixHornRevolution")
    revolution.Profile = sketch
    revolution.ReferenceAxis = (sketch, ["V_Axis"])
    revolution.Angle = 360.0
    # Keep the collinear meridian boundary between the wall-top annulus and
    # the separate flat land. FreeCAD's default refinement merges these
    # adjacent coplanar faces and removes the circular boundary edge.
    if "Refine" not in revolution.PropertiesList:
        raise RuntimeError(
            "Pinned FreeCAD PartDesign Revolution lacks the Refine property "
            "required to preserve the separate horn-mouth annular land face"
        )
    revolution.Refine = False
    doc.recompute()
    sketch.Visibility = False
    # The mouth annulus is a real planar face in the BRep. Give
    # that face a contrasting display colour so the narrow flat is legible
    # in the assembled GUI view; this is presentation only, not extra geometry.
    try:
        land_inner_radius = mouth_radius
        land_outer_radius = mouth_radius + horn_wall + mouth_flat_width
        expected_mouth_land_area = math.pi * (
            land_outer_radius ** 2 - land_inner_radius ** 2
        )
        face_colours = [
            tuple(revolution.ViewObject.ShapeColor)
            for _face in revolution.Shape.Faces
        ]
        highlighted = False
        for face_index, face in enumerate(revolution.Shape.Faces):
            if (abs(float(face.Area) - expected_mouth_land_area) <=
                    max(1e-5, expected_mouth_land_area * 1e-7) and
                    abs(float(face.CenterOfMass.z)) <= 1e-7):
                face_colours[face_index] = (0.95, 0.68, 0.24)
                highlighted = True
        if highlighted:
            revolution.ViewObject.DiffuseColor = face_colours
    except Exception:
        pass

    # Apply only explicitly supplied assembly placements; default geometry is
    # local. Standalone entrypoint applies reference placements for inspection.
    placements = context.get("placements", {})
    if "front_case" in placements:
        case.Placement = placements["front_case"]
    if "horn_passage" in placements:
        horn.Placement = placements["horn_passage"]

    case_metadata = {
        "ComponentID": COMPONENT_ID,
        "BuilderSource": "build_ft17h_component_assembly.FCMacro / FrontCaseOuterEnvelope",
        "EvidenceStatus": "Outer radius and axial stations raster-derived; wall thickness preliminary",
        "WallThicknessStatus": "%.3f mm parameterised placeholder; not measured" % case_wall,
        "TerminalCutoutStatus": "%.1f × %.1f mm; centreline %.1f mm from rear datum; azimuth %.1f° is photo-registered at the lower (-Y) motor-front side; PCB and opening share the 0° case azimuth" % (slot_width, slot_height, slot_from_rear, float(_value(parameters, "terminal_cutout_azimuth_deg"))),
        "TerminalCutoutRadialDepthStatus": "%.3f mm calculated through-cut depth to clear the curved inner wall at the opening's lateral edge; opening width, height and centre unchanged" % slot_depth,
        "ModelBoundary": "Visible hollow shell with terminal opening; inner features remain visual approximations",
        "LocalDatum": "Local Z=0 at front shell start; reference assembly placement Z=3.0 mm",
    }
    for key, value in case_metadata.items():
        _set_string_property(case, key, value, "Component" if key == "ComponentID" else "Evidence")

    horn_metadata = {
        "ComponentID": "horn_passage",
        "BuilderSource": "build_ft17h_component_assembly.FCMacro / TractrixHorn",
        "MouthIDStatus": "Ø%.3f mm: raster-derived plan-view concentric boundary; provisional" % (2 * mouth_radius),
        "ThroatIDStatus": "Ø%.3f mm: user-identified concentric boundary; approximate/raster-derived" % (2 * throat_radius),
        "WallThicknessStatus": "%.3f mm: user-specified first-pass normal-offset assumption" % horn_wall,
        "MouthFlatEdgeStatus": "%.3f mm radial extension beyond the nominal wall envelope; the flat inner-ID-to-OD annulus is %.3f mm wide under the current wall parameter; no external bevel" % (mouth_flat_width, horn_wall + mouth_flat_width),
        "MouthLandVisualStatus": "The planar annular land is a real horn BRep face; its contrasting display colour is a presentation cue only and does not add or alter geometry.",
        "CoverProtrusionStatus": "%.3f mm calculated from the drawing-defined 49.5 mm horn-mouth-to-rear-case distance and established axial datums. The former 1.000 mm user-confirmed value is superseded and retained only as historical evidence." % horn_protrusion,
        "ExpansionStatus": "Circular tractrix expansion; idealised first approximation, not confirmed manufacturer geometry",
        "ThroatToMouthAreaCheck": "PASS: sampled radius and circular area increase throat-to-mouth",
        "MeridianConvexityCheck": "PASS: sampled dr/ds secant slopes increase throat-to-mouth",
        "ConstantTangentLengthCheck": "PASS: max tangent-length error %.4f mm (tolerance %.4f mm)" % (tangent_error, tangent_tol),
        "AreaExpansionRatio": "%.3f:1 mouth-to-throat cross-sectional area ratio" % area_ratio,
        "CalculatedHornDepth": "%.3f mm from mouth plane to throat plane" % throat_depth,
        "ModelBoundary": "Separate revolved horn-wall solid; phase-plug support ring is a distinct structure below/behind throat",
        "LocalDatum": "Local Z=0 at horn mouth plane; reference assembly placement derived from axial drawing dimensions",
    }
    for key, value in horn_metadata.items():
        _set_string_property(horn, key, value, "Component" if key == "ComponentID" else "Evidence")

    for obj in (case, horn):
        for key in DEFAULT_PARAMETERS:
            record = _record(parameters, key)
            prefix = "Parameter_" + key
            _set_string_property(obj, prefix + "_Value", record.get("value"))
            _set_string_property(obj, prefix + "_Unit", record.get("unit", ""))
            _set_string_property(obj, prefix + "_Status", record.get("status", ""))
            _set_string_property(obj, prefix + "_Provenance", record.get("provenance", ""))

    doc.recompute()
    mouth_global_z = flange_thickness + rear_depth - overall_depth
    return {
        "component_id": COMPONENT_ID,
        "objects": {"front_case": case, "horn_passage": horn},
        "interfaces": ("cover_horn_case_relationship", "coil_lead_terminal_route",
                       "motor_hidden_fastener_joint", "front_rear_case_joint"),
        "references": {
            "horn_throat_depth": throat_depth,
            "horn_throat_local_z": throat_depth,
            "terminal_cutout_local_z": slot_centre_local_z,
            "terminal_cutout_radial_depth": slot_depth,
        },
        "reference_placements": {
            "front_case": App.Placement(App.Vector(0, 0, flange_thickness), App.Rotation()),
            "horn_passage": App.Placement(App.Vector(0, 0, mouth_global_z), App.Rotation()),
        },
        "parameters": {key: _value(parameters, key) for key in DEFAULT_PARAMETERS},
    }
