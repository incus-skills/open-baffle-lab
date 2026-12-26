"""FT17H phase-plug component builder.

The current revolved bullet meridian remains a construction scaffold, not a
reconstruction of the stock profile. Library image
`fostex_ft17h-ldsound.ru-9_002.jpg` provides a useful high-contrast projected
silhouette of the exposed bullet tip inside the horn and four flange-hole
registration landmarks. The view is oblique and the bullet is recessed behind
the flange plane, so its projected outline is profile evidence but not yet a
calibrated axial meridian. The three-support / annular-carrier topology and
component-local coordinate frame are retained while the silhouette is
registered and interpreted.

Preserves the integrated reference macro's three outputs: a revolved bullet,
a three-solid support compound and a separate annular carrier. Geometry is
built in component-local coordinates; assembly placements are returned as
recommendations and remain the assembly orchestrator's responsibility.
"""
import math


COMPONENT_ID = "phase_plug"
DEFAULT_PARAMETERS = {
    "bullet_tip_length": {"value": 3.0, "unit": "mm", "status": "scaffold_only",
                          "provenance": "Temporary construction length for the unsupported straight taper; not extracted from a stock meridian. The projected bullet silhouette in `fostex_ft17h-ldsound.ru-9_002.jpg` is a candidate source for profile reconstruction, but its oblique view and depth behind the flange plane have not been calibrated."},
    "bullet_barrel_height": {"value": 4.0, "unit": "mm", "status": "preliminary",
                             "provenance": "User-requested provisional cylindrical barrel height; not a measured physical dimension"},
    "bullet_length": {"value": 7.0, "unit": "mm", "status": "scaffold_only",
                      "provenance": "Derived construction envelope from the unsupported 3.0 mm straight pointed taper plus 4.0 mm cylindrical barrel; not a stock dimension"},
    "bullet_max_radius": {"value": 4.2, "unit": "mm", "status": "scaffold_only",
                          "provenance": "Generic scaffold maximum radius; not a physical estimate or registered image measurement"},
    "bullet_alpha": {"value": 2.0, "unit": "dimensionless", "status": "provisional_model_choice",
                     "provenance": "User-approved initial visual scaffold on 2026-12-26. Power-law nose profile parameter; not measured from the stock driver and not selected as acoustically optimal."},
    "bullet_profile_samples": {"value": 32, "unit": "count", "status": "construction_parameter",
                               "provenance": "Numerical meridian sampling density for the interpolated FreeCAD sketch edge."},
    "bullet_stations": {"value": (), "unit": "mm (radius, axial station)", "status": "derived_from_candidate_profile",
                        "provenance": "Generated from bullet_max_radius, bullet_tip_length and bullet_alpha; candidate visual scaffold only, not a stock profile extraction."},
    "support_count": {"value": 3, "unit": "count", "status": "observed",
                      "provenance": "Three supports visible in isolated phase-plug photograph"},
    "support_phase": {"value": 90.0, "unit": "deg", "status": "user_confirmed_geometric_registration",
                      "provenance": "User direction 2026-12-18 from fostex_ft17h_angled-left_1.jpg: rotate the three radial arms anticlockwise so one arm lies on the +Y / 12-o'clock centreline. The same phase is the authoritative datum for the three motor fixing screws; 90 + 120k degrees. This is an angular registration, not a dimensional measurement."},
    "support_inner_radius": {"value": 3.2, "unit": "mm", "status": "preliminary",
                             "provenance": "Generic scaffold only"},
    "support_outer_radius": {"value": 9.3, "unit": "mm", "status": "preliminary",
                             "provenance": "Provisional 0.3 mm positive overlap into the carrier annulus"},
    "support_contact_station": {"value": 6.0, "unit": "mm", "status": "preliminary",
                                "provenance": "Provisional contact datum in the constant-radius 4.0 mm barrel section, one millimetre before its rear plane; not a measured dimension"},
    "support_width": {"value": 1.0, "unit": "mm", "status": "preliminary",
                      "provenance": "Generic scaffold only"},
    "support_thickness": {"value": 1.0, "unit": "mm", "status": "preliminary",
                          "provenance": "Provisional axial support span from bullet station 6.0 to its rear plane at 7.0 mm; retained within the cylindrical barrel region"},
    "support_carrier_overlap": {"value": 0.3, "unit": "mm", "status": "preliminary",
                                "provenance": "Provisional positive axial engagement into carrier annulus; not measured"},
    "carrier_inner_radius": {"value": 9.0, "unit": "mm", "status": "preliminary",
                              "provenance": "Generic scaffold only"},
    "carrier_outer_radius": {"value": 11.5, "unit": "mm", "status": "preliminary",
                              "provenance": "Generic scaffold only"},
    "carrier_height": {"value": 2.0, "unit": "mm", "status": "preliminary",
                       "provenance": "Generic scaffold only"},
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


def progressive_bullet_stations(max_radius, tip_length, alpha, sample_count=32):
    """Sample a power-law nose from pointed tip to cylindrical barrel shoulder."""
    radius, length, exponent = float(max_radius), float(tip_length), float(alpha)
    count = int(sample_count)
    if radius <= 0 or length <= 0 or exponent <= 0 or count < 4:
        raise ValueError("Progressive bullet profile requires positive dimensions/exponent and at least four samples")
    return tuple(
        (radius * (1.0 - (1.0 - index / count) ** exponent),
         length * index / count)
        for index in range(count + 1)
    )


def profile_radius_at_station(stations, axial_station):
    """Linearly interpolate a sampled candidate meridian radius."""
    points = sorted((float(z), float(radius)) for radius, z in stations)
    z = float(axial_station)
    if not points or z < points[0][0] or z > points[-1][0]:
        raise ValueError("Support contact station lies outside the bullet profile")
    for (z0, r0), (z1, r1) in zip(points, points[1:]):
        if z0 <= z <= z1:
            if z1 == z0:
                return max(r0, r1)
            ratio = (z - z0) / (z1 - z0)
            return r0 + ratio * (r1 - r0)
    return points[-1][1]


def support_centres(parameters=None):
    """Return radial-arm centres in the component-local +X-right / +Y-up frame."""
    parameters = parameters or {}
    count = int(_value(parameters, "support_count"))
    phase = float(_value(parameters, "support_phase"))
    radius = (float(_value(parameters, "support_inner_radius")) +
              float(_value(parameters, "support_outer_radius"))) / 2.0
    return tuple(
        (radius * math.cos(math.radians(phase + 360.0 * index / count)),
         radius * math.sin(math.radians(phase + 360.0 * index / count)))
        for index in range(count)
    )


def _set_string_property(obj, name, value, group="Evidence"):
    if name not in obj.PropertiesList:
        obj.addProperty("App::PropertyString", name, group)
    setattr(obj, name, str(value))


def _clear_body(doc, body):
    for child in reversed(list(body.Group)):
        doc.removeObject(child.Name)


def _get_body(doc, name, label):
    body = doc.getObject(name)
    if body is None:
        body = doc.addObject("PartDesign::Body", name)
    elif body.TypeId != "PartDesign::Body":
        raise TypeError("%s exists but is not a PartDesign::Body" % name)
    body.Label = label
    return body


def build(doc, parameters=None, context=None):
    """Build/update the phase-plug outputs in the supplied document.

    context may contain "parent" (an App::Part) and optional "placements"
    mapping output IDs to App.Placement values. The default builder creates
    local geometry at the component origin and does not impose assembly
    placements.
    """
    import FreeCAD as App
    import Part
    import Sketcher  # noqa: F401 - native FreeCAD sketch support

    parameters = parameters or {}
    context = context or {}
    bullet_length = float(_value(parameters, "bullet_length"))
    bullet_tip_length = float(_value(parameters, "bullet_tip_length"))
    bullet_barrel_height = float(_value(parameters, "bullet_barrel_height"))
    bullet_max_radius = float(_value(parameters, "bullet_max_radius"))
    bullet_alpha = float(_value(parameters, "bullet_alpha"))
    bullet_profile_samples = int(_value(parameters, "bullet_profile_samples"))
    nose_stations = progressive_bullet_stations(
        bullet_max_radius, bullet_tip_length, bullet_alpha,
        bullet_profile_samples,
    )
    bullet_stations = nose_stations + ((bullet_max_radius, bullet_length),)
    support_count = int(_value(parameters, "support_count"))
    support_phase = float(_value(parameters, "support_phase"))
    r_in = float(_value(parameters, "support_inner_radius"))
    r_out = float(_value(parameters, "support_outer_radius"))
    support_width = float(_value(parameters, "support_width"))
    support_thickness = float(_value(parameters, "support_thickness"))
    support_carrier_overlap = float(_value(parameters, "support_carrier_overlap"))
    support_contact_station = float(_value(parameters, "support_contact_station"))
    carrier_inner = float(_value(parameters, "carrier_inner_radius"))
    carrier_outer = float(_value(parameters, "carrier_outer_radius"))
    carrier_height = float(_value(parameters, "carrier_height"))

    if bullet_length <= 0 or not bullet_stations:
        raise ValueError("Bullet profile requires positive length and stations")
    if abs(bullet_length - bullet_tip_length - bullet_barrel_height) > 1e-7:
        raise ValueError("Bullet length must equal tip transition plus cylindrical barrel height")
    if (abs(bullet_stations[0][1]) > 1e-7 or
            abs(bullet_stations[0][0]) > 1e-7 or
            abs(nose_stations[-1][1] - bullet_tip_length) > 1e-7 or
            abs(nose_stations[-1][0] - bullet_max_radius) > 1e-7 or
            abs(bullet_stations[-1][1] - bullet_length) > 1e-7):
        raise ValueError("Progressive nose must run from the axis to full radius before the full-radius barrel")
    if support_count < 1 or r_in <= 0 or r_out <= r_in:
        raise ValueError("Invalid phase-plug support pattern")
    if min(support_width, support_thickness, support_carrier_overlap, carrier_height) <= 0:
        raise ValueError("Support and carrier dimensions must be positive")
    if carrier_inner <= 0 or carrier_outer <= carrier_inner:
        raise ValueError("Invalid carrier annulus")
    if support_contact_station < 0 or abs(support_contact_station + support_thickness - bullet_length) > 1e-7:
        raise ValueError("Support axial span must terminate at the bullet end / carrier-ring plane")
    contact_radius = profile_radius_at_station(bullet_stations, support_contact_station)
    if r_in >= contact_radius:
        raise ValueError("Supports do not positively overlap the bullet at the contact station")
    if r_out <= carrier_inner:
        raise ValueError("Supports do not positively overlap the carrier annulus")

    parent = context.get("parent")
    bullet = _get_body(doc, "PhasePlugBullet", "Phase plug — bullet (provisional)")
    carrier = _get_body(doc, "PhasePlugCarrier", "Phase-plug ring — forward support / retainer (provisional)")
    for body in (bullet, carrier):
        if parent is not None and body not in parent.Group:
            parent.addObject(body)
        _clear_body(doc, body)

    # Bullet: sampled power-law candidate nose, interpolated as one meridian
    # edge and revolved into the existing cylindrical support-engagement barrel.
    # Alpha=2 is a user-approved visual scaffold, not stock-profile metrology
    # or an acoustically optimised choice.
    bullet_sketch = bullet.newObject("Sketcher::SketchObject", "BulletProfile")
    bullet_sketch.Label = "Bullet meridian — progressive alpha=%.3g candidate (not stock profile)" % bullet_alpha
    bullet_sketch.Placement = App.Placement(
        App.Vector(0, 0, 0), App.Rotation(App.Vector(1, 0, 0), 90)
    )
    nose_points = [App.Vector(radius, station, 0) for radius, station in nose_stations]
    nose_curve = Part.BSplineCurve()
    nose_curve.interpolate(nose_points)
    bullet_sketch.addGeometry(nose_curve, False)
    shoulder = App.Vector(bullet_max_radius, bullet_tip_length, 0)
    rear_outer = App.Vector(bullet_max_radius, bullet_length, 0)
    rear_axis = App.Vector(0, bullet_length, 0)
    tip_axis = App.Vector(0, 0, 0)
    for start, end in ((shoulder, rear_outer), (rear_outer, rear_axis),
                       (rear_axis, tip_axis)):
        bullet_sketch.addGeometry(Part.LineSegment(start, end), False)
    doc.recompute()
    bullet_revolution = bullet.newObject("PartDesign::Revolution", "BulletRevolution")
    bullet_revolution.Profile = bullet_sketch
    bullet_revolution.ReferenceAxis = (bullet_sketch, ["V_Axis"])
    bullet_revolution.Angle = 360.0
    doc.recompute()
    bullet_sketch.Visibility = False
    bullet_revolution.Visibility = True

    # Supports: preserve the integrated macro's three separate box solids in
    # a compound. The support set remains a distinct assembly participant.
    support_shapes = []
    arm_centres = list(support_centres(parameters))
    for index in range(support_count):
        angle_deg = support_phase + index * 360.0 / support_count
        shape = Part.makeBox(
            r_out - r_in, support_width, support_thickness + support_carrier_overlap,
            App.Vector(r_in, -support_width / 2.0, -support_thickness)
        )
        shape.rotate(App.Vector(0, 0, 0), App.Vector(0, 0, 1), angle_deg)
        support_shapes.append(shape)
    supports = doc.getObject("PhasePlugSupports")
    if supports is None:
        supports = doc.addObject("Part::Feature", "PhasePlugSupports")
    elif supports.TypeId != "Part::Feature":
        raise TypeError("PhasePlugSupports exists but is not a Part::Feature")
    if parent is not None and supports not in parent.Group:
        parent.addObject(supports)
    supports.Label = "Phase plug — %d radial supports (provisional)" % support_count
    supports.Shape = Part.Compound(support_shapes)

    # Carrier: separate annular PartDesign Body and Pad.
    carrier_sketch = carrier.newObject("Sketcher::SketchObject", "CarrierAnnulus")
    carrier_sketch.Label = "Carrier annulus — scaffold radii"
    carrier_sketch.addGeometry(
        Part.Circle(App.Vector(0, 0, 0), App.Vector(0, 0, 1), carrier_outer),
        False
    )
    carrier_sketch.addGeometry(
        Part.Circle(App.Vector(0, 0, 0), App.Vector(0, 0, 1), carrier_inner),
        False
    )
    doc.recompute()
    carrier_pad = carrier.newObject("PartDesign::Pad", "CarrierPad")
    carrier_pad.Profile = carrier_sketch
    carrier_pad.Length = carrier_height
    doc.recompute()
    carrier_sketch.Visibility = False
    carrier_pad.Visibility = True

    objects = {
        "phase_plug_bullet": bullet,
        "phase_plug_supports": supports,
        "phase_plug_carrier": carrier,
    }
    placements = context.get("placements", {})
    for component_id, obj in objects.items():
        if component_id in placements:
            obj.Placement = placements[component_id]

    # The photograph shows the bullet, three radial arms and annular ring as
    # one connected metal component. Preserve the builder-owned source features
    # for editability, but expose one refined Boolean-fused Part feature as the
    # physical/presentation part. Its operands are hidden construction sources.
    doc.recompute()
    unified = doc.getObject("PhasePlugUnified")
    if unified is None:
        unified = doc.addObject("Part::MultiFuse", "PhasePlugUnified")
    elif unified.TypeId != "Part::MultiFuse":
        raise TypeError("PhasePlugUnified exists but is not a Part::MultiFuse")
    if parent is not None and unified not in parent.Group:
        parent.addObject(unified)
    unified.Label = "Phase plug — bullet, radial supports and forward ring (one connected part)"
    unified.Shapes = [bullet, supports, carrier]
    if "Refine" in unified.PropertiesList:
        unified.Refine = True
    doc.recompute()
    # Do not hide the editable sources unless the presentation result is a
    # valid, non-empty solid. A failed PartDesign profile/revolution or fuse
    # must fail loudly rather than leave a tree entry with no visible shape.
    for source_name, source in (
        ("bullet", bullet), ("supports", supports), ("carrier", carrier),
    ):
        shape = source.Shape
        if shape.isNull() or not shape.isValid() or not shape.Solids:
            raise RuntimeError(
                "Phase-plug %s source BRep is null, invalid, or has no solids; "
                "construction sources have been left visible for diagnosis" % source_name
            )
    unified_shape = unified.Shape
    if (unified_shape.isNull() or not unified_shape.isValid() or
            len(unified_shape.Solids) != 1):
        raise RuntimeError(
            "Phase-plug unified BRep must be one valid connected solid; "
            "construction sources have been left visible for diagnosis"
        )
    for source in (bullet, supports, carrier):
        source.Visibility = False
    unified.Visibility = True
    objects["phase_plug_assembly"] = unified
    _set_string_property(unified, "ComponentID", "phase_plug",
                         "Component")
    _set_string_property(unified, "EvidenceStatus",
                         "Three-support connected topology observed; all dimensions remain preliminary")
    _set_string_property(unified, "ConstructionSources",
                         "PhasePlugBullet; PhasePlugSupports; PhasePlugCarrier")

    for component_id, obj, output in (
        ("phase_plug_bullet", bullet, bullet_revolution),
        ("phase_plug_supports", supports, supports),
        ("phase_plug_carrier", carrier, carrier_pad),
    ):
        _set_string_property(obj, "ComponentID", component_id, "Component")
        _set_string_property(obj, "BuilderSource",
                             "Integrated and standalone FT17H phase-plug macros")
        _set_string_property(obj, "EvidenceStatus",
                             "Topology observed; numeric profile and fit dimensions are preliminary")
        for key in DEFAULT_PARAMETERS:
            record = _record(parameters, key)
            if key == "bullet_stations":
                record["value"] = bullet_stations
            prefix = "Parameter_" + key
            _set_string_property(obj, prefix + "_Value", record.get("value"))
            _set_string_property(obj, prefix + "_Unit", record.get("unit", ""))
            _set_string_property(obj, prefix + "_Status", record.get("status", ""))
            _set_string_property(obj, prefix + "_Provenance", record.get("provenance", ""))

    _set_string_property(bullet, "ModelBoundary",
                         "Progressive power-law nose with user-approved alpha=%.3g visual scaffold; not a measured stock meridian or acoustically optimised profile" % bullet_alpha)
    _set_string_property(supports, "ModelBoundary",
                         "Separate compound of %d radial support solids; positioned to overlap the bullet wider section and carrier annulus" % support_count)
    _set_string_property(carrier, "ModelBoundary",
                         "Separate annular carrier; no material or fastening detail inferred")

    doc.recompute()
    return {
        "component_id": COMPONENT_ID,
        "objects": objects,
        "interfaces": ("phase_plug_support_stack",),
        "references": {
            "bullet_profile": bullet_sketch,
            "support_centres": tuple(arm_centres),
            "carrier_annulus": carrier_sketch,
        },
        "local_placement_policy": "Builder creates component-local geometry; assembly supplies placements",
        "parameters": {
            key: (bullet_stations if key == "bullet_stations" else _value(parameters, key))
            for key in DEFAULT_PARAMETERS
        },
        "interface_checks": {
            "bullet_contact_station": support_contact_station,
            "bullet_radius_at_contact": contact_radius,
            "bullet_radial_overlap": contact_radius - r_in,
            "carrier_radial_overlap": r_out - carrier_inner,
            "support_axial_span": (support_contact_station, support_contact_station + support_thickness),
            "support_carrier_axial_overlap": support_carrier_overlap,
            "bullet_end_station": bullet_length,
            "support_terminal_plane": support_contact_station + support_thickness,
        },
    }
