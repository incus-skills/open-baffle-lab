"""FT17H voice-coil former and dome builder.

Former, winding envelope and dome remain distinct geometric outputs.
Dimensions are editable preliminary construction parameters. The shared
magnetic-gap fit is evaluated through ft17h.interfaces.voice_coil_gap.
"""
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
}


def spherical_cap_radius(skirt_radius, sagitta):
    """Sphere radius for a spherical cap, using skirt radius and cap sagitta."""
    a, h = float(skirt_radius), float(sagitta)
    if a <= 0.0 or h <= 0.0:
        raise ValueError("Dome skirt radius and sagitta must be positive")
    return (a * a + h * h) / (2.0 * h)


def dome_profile_summary(parameters=None):
    """Return dome-profile inputs and derived spherical-cap radius."""
    parameters = parameters or {}
    ro = _value(parameters, "dome_outer_radius")
    h = _value(parameters, "dome_cap_height")
    model = str(_record(parameters, "dome_profile_model")["value"])
    if model != "spherical_cap":
        raise ValueError("Unsupported dome_profile_model: %s" % model)
    return {
        "model": model,
        "chord": 2.0 * ro,
        "sagitta": h,
        "sphere_radius": spherical_cap_radius(ro, h),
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
              if key != "dome_profile_model"}
    values["dome_profile_model"] = str(_record(parameters, "dome_profile_model")["value"])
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
    # The example image is a qualitative profile reference only. Keep the
    # FT17H construction envelope independent: its existing 10.0 mm skirt
    # radius and 4.5 mm cap height remain provisional reconstruction seeds.
    # The spherical-cap implementation is an explicit selectable model, not
    # a claim that the physical FT17H diaphragm is spherical.
    profile_model = str(_record(parameters, "dome_profile_model")["value"])
    if profile_model != "spherical_cap":
        raise ValueError("Unsupported dome_profile_model: %s" % profile_model)
    # Treat dome_outer_radius as the skirt radius, not the sphere radius.
    # Derive spherical radii from the skirt radius and cap height.
    sphere_ro = spherical_cap_radius(ro, h)
    inner_skirt = ro - (ro - ri)
    sphere_ri = (inner_skirt * inner_skirt + h * h) / (2.0 * h)
    outer_sphere = Part.makeSphere(sphere_ro, App.Vector(0, 0, sphere_ro - h))
    inner_sphere = Part.makeSphere(sphere_ri, App.Vector(0, 0, sphere_ri - h))
    cap_clip = Part.makeBox(2 * ro + 2, 2 * ro + 2, h,
                            App.Vector(-ro - 1, -ro - 1, -h))
    dome_shape = outer_sphere.cut(inner_sphere).common(cap_clip)

    dome = doc.getObject("VoiceCoilDome")
    if dome is None:
        dome = doc.addObject("Part::Feature", "VoiceCoilDome")
    elif dome.TypeId != "Part::Feature":
        raise TypeError("VoiceCoilDome exists but is not a Part::Feature")
    dome.Shape = dome_shape
    dome.Label = "Dome — horn-facing spherical-cap shell; skirt at cardboard carrier datum"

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
    _set_string_property(dome, "ModelBoundary", "Separate spherical-cap shell approximation selected by dome_profile_model; generic example image is qualitative only; convex face projects toward horn (-Z), former/motor is +Z")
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
