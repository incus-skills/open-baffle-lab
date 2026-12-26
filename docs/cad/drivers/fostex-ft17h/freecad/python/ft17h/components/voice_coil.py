"""FT17H voice-coil former and dome builder.

Former, winding envelope and dome remain distinct geometric outputs.
Dimensions are editable preliminary construction parameters. The shared
magnetic-gap fit is evaluated through ft17h.interfaces.voice_coil_gap.
"""
import math
COMPONENT_ID = "voice_coil"
DEFAULT_PARAMETERS = {
    "former_id": {"value": 13.7, "unit": "mm", "status": "preliminary",
                  "provenance": "Initial fit seed; coordinated with provisional pole-piece OD"},
    "former_od": {"value": 14.1, "unit": "mm", "status": "preliminary",
                  "provenance": "Initial former wall construction seed; not measured"},
    "former_length": {"value": 8.0, "unit": "mm", "status": "preliminary",
                      "provenance": "Initial axial construction seed; subject to assembly envelope"},
    "winding_od": {"value": 15.8, "unit": "mm", "status": "preliminary",
                   "provenance": "Initial winding outer envelope; distinct from former OD"},
    "winding_axial_start": {"value": 0.0, "unit": "mm", "status": "preliminary",
                            "provenance": "Local coil-gap registration datum"},
    "winding_axial_end": {"value": 2.5, "unit": "mm", "status": "preliminary",
                          "provenance": "Initial winding axial build; editable"},
    "dome_outer_radius": {"value": 10.0, "unit": "mm", "status": "provisional_placeholder",
                          "provenance": "Existing FT17H reconstruction envelope seed; not measured or extracted from the generic 25.4mm_tweeter_diaphragm_example.jpg"},
    "dome_inner_radius": {"value": 9.5, "unit": "mm", "status": "provisional_placeholder",
                          "provenance": "Provisional inner shell radius used only to construct a thin dome shell; actual diaphragm thickness/profile unresolved"},
    "dome_cap_height": {"value": 4.5, "unit": "mm", "status": "provisional_placeholder",
                        "provenance": "Existing FT17H reconstruction envelope seed; not measured or transferred from the generic dome example"},
    "dome_profile_model": {"value": "spherical_cap", "unit": "model", "status": "provisional_model_choice",
                           "provenance": "Selectable initial meridian model; the generic dome example illustrates curvature but does not establish the FT17H profile"},
    "dome_meridian_stations": {"value": ((1.0, 0.0), (0.8, 0.408946), (0.6, 0.683785), (0.4, 0.863821), (0.2, 0.966548), (0.0, 1.0)),
                               "unit": "normalised (radius fraction, depth fraction)", "status": "provisional_derived_profile_seed",
                               "provenance": "Editable meridian stations generated from the existing provisional 10.0 mm skirt radius / 4.5 mm spherical-cap seed; normalized coordinates, not FT17H measurements or extracted from the generic example image. Used only when dome_profile_model=meridian_spline."},
}


def spherical_cap_radius(skirt_radius, sagitta):
    """Sphere radius for a spherical cap, using skirt radius and cap sagitta."""
    a, h = float(skirt_radius), float(sagitta)
    if a <= 0.0 or h <= 0.0:
        raise ValueError("Dome skirt radius and sagitta must be positive")
    return (a * a + h * h) / (2.0 * h)


def resolve_dome_meridian(parameters=None):
    """Resolve editable normalized outer/inner meridians in local (radius, z).

    Station pairs are (radius_fraction, depth_fraction), ordered from skirt
    to apex. The spherical model derives separate inner/outer circular arcs;
    the spline model scales one normalized station curve to the inner skirt.
    Neither relationship claims a constant-thickness normal offset.
    """
    parameters = parameters or {}
    ro = _value(parameters, "dome_outer_radius")
    ri = _value(parameters, "dome_inner_radius")
    h = _value(parameters, "dome_cap_height")
    model = str(_record(parameters, "dome_profile_model")["value"])
    if not (0.0 < ri < ro and 0.0 < h <= ro):
        raise ValueError("Dome radii and sagitta must define a positive nested envelope")
    if model == "spherical_cap":
        sphere_radius = spherical_cap_radius(ro, h)
        centre_z = sphere_radius - h
        fractions = (1.0, 0.8, 0.6, 0.4, 0.2, 0.0)
        stations = tuple(
            (q, (math.sqrt(max(0.0, sphere_radius ** 2 - (ro * q) ** 2))
                 - centre_z) / h)
            for q in fractions
        )
        inner_sphere_radius = spherical_cap_radius(ri, h)
        inner_centre_z = inner_sphere_radius - h
        inner_stations = tuple(
            (q, (math.sqrt(max(0.0, inner_sphere_radius ** 2 - (ri * q) ** 2))
                 - inner_centre_z) / h)
            for q in fractions
        )
    elif model == "meridian_spline":
        stations = tuple(
            (float(pair[0]), float(pair[1]))
            for pair in _record(parameters, "dome_meridian_stations")["value"]
        )
        if len(stations) < 3:
            raise ValueError("A spline meridian requires at least three stations")
        if abs(stations[0][0] - 1.0) > 1e-9 or abs(stations[0][1]) > 1e-9:
            raise ValueError("Meridian stations must begin at skirt (1, 0)")
        if abs(stations[-1][0]) > 1e-9 or abs(stations[-1][1] - 1.0) > 1e-9:
            raise ValueError("Meridian stations must end at apex (0, 1)")
        for index, (radius_fraction, depth_fraction) in enumerate(stations):
            if not (0.0 <= radius_fraction <= 1.0 and
                    0.0 <= depth_fraction <= 1.0):
                raise ValueError("Normalised meridian stations must lie within [0, 1]")
            if index and not (
                radius_fraction < stations[index - 1][0] and
                depth_fraction > stations[index - 1][1]
            ):
                raise ValueError("Meridian stations must move strictly from skirt to apex")
        inner_stations = stations
        sphere_radius = None
    else:
        raise ValueError("Unsupported dome_profile_model: %s" % model)

    outer = tuple((ro * radius_fraction, -h * depth_fraction)
                  for radius_fraction, depth_fraction in stations)
    inner = tuple((ri * radius_fraction, -h * depth_fraction)
                  for radius_fraction, depth_fraction in reversed(inner_stations))
    inner_relationship = (
        "separate spherical-cap meridian using inner skirt radius and same cap sagitta; "
        "not a constant-thickness offset"
        if model == "spherical_cap" else
        "same normalised depth curve, radially scaled to inner skirt radius; "
        "not a constant-thickness offset"
    )
    return {
        "model": model,
        "stations": stations,
        "outer_meridian": outer,
        "inner_meridian": inner,
        "sphere_radius": sphere_radius,
        "inner_profile_relationship": inner_relationship,
    }


def dome_profile_summary(parameters=None):
    """Return editable dome-profile inputs and derived geometry."""
    parameters = parameters or {}
    ro = _value(parameters, "dome_outer_radius")
    h = _value(parameters, "dome_cap_height")
    meridian = resolve_dome_meridian(parameters)
    return {
        "model": meridian["model"],
        "chord": 2.0 * ro,
        "sagitta": h,
        "sphere_radius": meridian["sphere_radius"],
        "station_count": len(meridian["stations"]),
        "stations": meridian["stations"],
        "inner_profile_relationship": meridian["inner_profile_relationship"],
        "status": "provisional_reconstruction_envelope_not_measured",
        "reference_image_role": "25.4mm_tweeter_diaphragm_example.jpg is qualitative profile guidance only; its 16 mm chord and 4 mm sagitta are not used as FT17H dimensions",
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


def _set_string_property(obj, name, value, group="Evidence"):
    if name not in obj.PropertiesList:
        obj.addProperty("App::PropertyString", name, group)
    setattr(obj, name, str(value))


def build(doc, parameters=None, context=None):
    """Create/update former and dome in doc; assembly owns their placement."""
    import FreeCAD as App
    import Part

    from ft17h.interfaces.voice_coil_gap import DEFAULT_FIT, VoiceCoilGapFit

    parameters = parameters or {}
    context = context or {}
    values = {key: _value(parameters, key) for key in DEFAULT_PARAMETERS
              if key not in ("dome_profile_model", "dome_meridian_stations")}
    values["dome_profile_model"] = str(_record(parameters, "dome_profile_model")["value"])
    values["dome_meridian_stations"] = tuple(_record(parameters, "dome_meridian_stations")["value"])
    if not (0 < values["former_id"] < values["former_od"] < values["winding_od"]):
        raise ValueError("Former and winding diameters must be strictly nested")
    if values["dome_inner_radius"] >= values["dome_outer_radius"]:
        raise ValueError("Dome inner radius must be smaller than outer radius")
    if values["dome_cap_height"] <= 0 or values["dome_cap_height"] > values["dome_outer_radius"]:
        raise ValueError("Dome cap height is outside the spherical-cap envelope")

    # A cylindrical former is represented as its own hollow solid.
    outer = Part.makeCylinder(values["former_od"] / 2.0, values["former_length"])
    inner = Part.makeCylinder(values["former_id"] / 2.0, values["former_length"] + 0.2,
                              App.Vector(0, 0, -0.1))
    former_shape = outer.cut(inner)

    former = doc.getObject("VoiceCoilFormer")
    if former is None:
        former = doc.addObject("Part::Feature", "VoiceCoilFormer")
    elif former.TypeId != "Part::Feature":
        raise TypeError("VoiceCoilFormer exists but is not a Part::Feature")
    former.Shape = former_shape
    former.Label = "Voice-coil former — extends rearwards from dome skirt into motor gap"

    # The dome is a separate thin spherical-cap shell, clipped to the negative-Z
    # side of its skirt plane. Its convex face projects toward the horn (-Z);
    # its skirt meets the former at the shared local Z=0 datum.
    ro = values["dome_outer_radius"]
    ri = values["dome_inner_radius"]
    h = values["dome_cap_height"]
    # The generic example image is qualitative only. The selected profile
    # implementation is an explicit model choice, not measured FT17H geometry.
    meridian = resolve_dome_meridian(parameters)
    profile_model = meridian["model"]
    if profile_model == "spherical_cap":
        sphere_ro = meridian["sphere_radius"]
        sphere_ri = spherical_cap_radius(ri, h)
        outer_sphere = Part.makeSphere(sphere_ro, App.Vector(0, 0, sphere_ro - h))
        inner_sphere = Part.makeSphere(sphere_ri, App.Vector(0, 0, sphere_ri - h))
        cap_clip = Part.makeBox(2 * ro + 2, 2 * ro + 2, h,
                                App.Vector(-ro - 1, -ro - 1, -h))
        dome_shape = outer_sphere.cut(inner_sphere).common(cap_clip)
    else:
        # Closed meridian section in XZ plane; inner curve is radially scaled
        # to the inner skirt radius, not a constant-thickness normal offset.
        outer_points = [App.Vector(radius, 0, z)
                        for radius, z in meridian["outer_meridian"]]
        inner_points = [App.Vector(radius, 0, z)
                        for radius, z in meridian["inner_meridian"]]
        outer_curve = Part.BSplineCurve()
        outer_curve.interpolate(outer_points)
        inner_curve = Part.BSplineCurve()
        inner_curve.interpolate(inner_points)
        # Sort the independently interpolated meridian edges before wire
        # construction.  Their common apex is an exact shared axis point;
        # the skirt is closed by the radial bridge.
        section_edges = Part.sortEdges([
            outer_curve.toShape(),
            inner_curve.toShape(),
            Part.makeLine(inner_points[-1], outer_points[0]),
        ])
        if len(section_edges) != 1:
            raise ValueError(
                "Dome meridian edges do not form one connected wire (%d chains)" %
                len(section_edges)
            )
        section_wire = Part.Wire(section_edges[0])
        if not section_wire.isClosed():
            raise ValueError("Dome meridian section wire is not closed")
        section_face = Part.Face(section_wire)
        if section_face.isNull() or not section_face.isValid():
            # Preserve the failing topology as actionable CI diagnostics. A
            # closed wire is not sufficient evidence that OpenCASCADE accepted
            # the bounded face; report its actual edges and endpoint topology.
            edge_diagnostics = []
            for edge in section_wire.Edges:
                endpoints = []
                for vertex in edge.Vertexes:
                    point = vertex.Point
                    endpoints.append((
                        round(float(point.x), 9),
                        round(float(point.y), 9),
                        round(float(point.z), 9),
                    ))
                bounds = edge.BoundBox
                edge_diagnostics.append({
                    "valid": bool(edge.isValid()),
                    "length_mm": round(float(edge.Length), 9),
                    "endpoints_mm": endpoints,
                    "bounds_mm": (
                        round(float(bounds.XMin), 9),
                        round(float(bounds.XMax), 9),
                        round(float(bounds.YMin), 9),
                        round(float(bounds.YMax), 9),
                        round(float(bounds.ZMin), 9),
                        round(float(bounds.ZMax), 9),
                    ),
                })
            try:
                face_area = round(float(section_face.Area), 9)
            except Exception as error:
                face_area = "unavailable: %s" % error
            diagnostics = {
                "wire_valid": bool(section_wire.isValid()),
                "wire_closed": bool(section_wire.isClosed()),
                "wire_edge_count": len(section_wire.Edges),
                "wire_vertex_count": len(section_wire.Vertexes),
                "face_null": bool(section_face.isNull()),
                "face_valid": bool(section_face.isValid()),
                "face_area_mm2": face_area,
                "edges": edge_diagnostics,
            }
            raise ValueError(
                "Dome meridian section did not form a valid face; "
                "topology diagnostics: %r" % diagnostics
            )
        dome_shape = section_face.revolve(
            App.Vector(0, 0, 0), App.Vector(0, 0, 1), 360.0
        )
        if not dome_shape.isValid() or len(dome_shape.Solids) != 1:
            raise ValueError("Dome meridian revolution must produce one valid solid")

    dome = doc.getObject("VoiceCoilDome")
    if dome is None:
        dome = doc.addObject("Part::Feature", "VoiceCoilDome")
    elif dome.TypeId != "Part::Feature":
        raise TypeError("VoiceCoilDome exists but is not a Part::Feature")
    dome.Shape = dome_shape
    dome.Label = "Dome — horn-facing %s meridian shell; skirt at cardboard carrier datum" % profile_model

    # Keep the winding envelope as a reference object, not merged into the
    # former or dome. This is the envelope used by the gap fit contract.
    winding = doc.getObject("VoiceCoilWindingEnvelope")
    if winding is None:
        winding = doc.addObject("Part::Feature", "VoiceCoilWindingEnvelope")
    elif winding.TypeId != "Part::Feature":
        raise TypeError("VoiceCoilWindingEnvelope exists but is not a Part::Feature")
    winding_outer = Part.makeCylinder(
        values["winding_od"] / 2.0,
        values["winding_axial_end"] - values["winding_axial_start"],
        App.Vector(0, 0, values["winding_axial_start"])
    )
    # The winding occupies an annulus outside the former, not a solid
    # cylinder through its centre. Keep the former/winding boundary paired
    # through the former OD so the winding BRep matches the gap-fit contract.
    winding_inner = Part.makeCylinder(
        values["former_od"] / 2.0,
        values["winding_axial_end"] - values["winding_axial_start"] + 0.2,
        App.Vector(0, 0, values["winding_axial_start"] - 0.1)
    )
    winding.Shape = winding_outer.cut(winding_inner)
    winding.Label = "Voice-coil winding envelope — rearwards in motor magnetic gap (clearance reference)"

    fit_defaults = DEFAULT_FIT
    fit = VoiceCoilGapFit(
        pole_piece_od=float(context.get("pole_piece_od", fit_defaults.pole_piece_od)),
        former_id=values["former_id"],
        former_od=values["former_od"],
        winding_od=values["winding_od"],
        gap_outer_id=float(context.get("gap_outer_id", fit_defaults.gap_outer_id)),
        winding_axial_start=values["winding_axial_start"],
        winding_axial_end=values["winding_axial_end"],
        gap_axial_start=float(context.get("gap_axial_start", fit_defaults.gap_axial_start)),
        gap_axial_end=float(context.get("gap_axial_end", fit_defaults.gap_axial_end)),
    )
    fit.validate()

    objects = {"former": former, "dome": dome, "winding_envelope": winding}
    for obj in objects.values():
        _set_string_property(obj, "ComponentID", COMPONENT_ID, "Component")
        _set_string_property(obj, "BuilderSource", "ft17h.components.voice_coil")
        _set_string_property(obj, "EvidenceStatus",
                             "All dimensions preliminary construction parameters; fit evaluated against motor interface")
        for key in DEFAULT_PARAMETERS:
            record = _record(parameters, key)
            prefix = "Parameter_" + key
            _set_string_property(obj, prefix + "_Value", record.get("value"))
            _set_string_property(obj, prefix + "_Unit", record.get("unit", ""))
            _set_string_property(obj, prefix + "_Status", record.get("status", ""))
            _set_string_property(obj, prefix + "_Provenance", record.get("provenance", ""))

    _set_string_property(former, "ModelBoundary", "Hollow former only; winding is a separate envelope")
    _set_string_property(dome, "ModelBoundary", "Separate meridian shell selected by dome_profile_model; inner profile is radially scaled, not a constant-thickness offset; generic example image is qualitative only; convex face projects toward horn (-Z), former/motor is +Z")
    _set_string_property(winding, "ModelBoundary", "Clearance envelope only; no wire, adhesive or winding detail")

    parent = context.get("parent")
    if parent is not None:
        for obj in objects.values():
            if obj not in parent.Group:
                parent.addObject(obj)
    if "placement" in context:
        for obj in objects.values():
            obj.Placement = context["placement"]

    doc.recompute()
    return {
        "component_id": COMPONENT_ID,
        "objects": objects,
        "interfaces": ("voice_coil_magnetic_gap_fit", "dome_former_joint"),
        "fit": {
            "inner_radial_clearance": fit.inner_clearance,
            "outer_radial_clearance": fit.outer_clearance,
            "winding_axial_overlap": fit.winding_axial_overlap,
        },
        "parameters": values,
        "dome_profile": dome_profile_summary(parameters),
    }
