"""Cardboard carrier-surround component builder.

The annular seating envelope and lead-wire interruptions consume the motor
builder's shared recess/relief parameters. This prevents independent guesses
for two mating components. Material and thickness remain preliminary.
"""
from . import motor as motor_builder

COMPONENT_ID = "carrier_surround"
DEFAULT_PARAMETERS = {
    "axial_thickness": {
        "value": 0.8, "unit": "mm", "status": "preliminary",
        "provenance": "Legacy integrated macro SURROUND_AXIAL_THICKNESS; visual placeholder",
    },
}


def _record(parameters, key):
    record = dict(DEFAULT_PARAMETERS[key])
    supplied = (parameters or {}).get(key)
    if isinstance(supplied, dict):
        record.update(supplied)
    elif supplied is not None:
        record["value"] = supplied
    return record


def resolve_parameters(parameters=None, motor_parameters=None):
    thickness_record = _record(parameters, "axial_thickness")
    thickness = float(thickness_record["value"])
    interface = motor_builder.resolve_parameters(motor_parameters)
    if thickness <= 0 or thickness > interface["carrier_recess_depth"]:
        raise ValueError("Carrier-surround thickness must be positive and fit within the motor recess depth")
    return {"axial_thickness": thickness, "motor_interface": interface,
            "thickness_record": thickness_record}


def build(doc, parameters=None, motor_parameters=None, context=None):
    """Build the annular surround in local coordinates; assembly owns placement."""
    import FreeCAD as App
    import Part

    context = context or {}
    resolved = resolve_parameters(parameters, motor_parameters)
    v = resolved["motor_interface"]
    thickness = resolved["axial_thickness"]

    outer = Part.makeCylinder(v["carrier_recess_outer_radius"], thickness,
                              App.Vector(0, 0, 0))
    inner = Part.makeCylinder(v["carrier_recess_inner_radius"], thickness,
                              App.Vector(0, 0, 0))
    shape = outer.cut(inner)
    for angle in motor_builder.lead_relief_angles(v):
        relief = motor_builder._semicircular_relief(
            v["lead_relief_semicircle_radius"],
            v["carrier_recess_outer_radius"], angle, 0, thickness)
        shape = shape.cut(relief)

    obj = doc.getObject("CardboardCarrierSurround")
    if obj is None:
        obj = doc.addObject("Part::Feature", "CardboardCarrierSurround")
    elif obj.TypeId != "Part::Feature":
        raise TypeError("CardboardCarrierSurround exists but is not a Part::Feature")
    obj.Label = "Cardboard dome / voice-coil carrier — annular placeholder"
    obj.Shape = shape
    parent = context.get("parent")
    if parent is not None and obj not in parent.Group:
        parent.addObject(obj)
    if "placement" in context:
        obj.Placement = context["placement"]

    properties = {
        "ComponentID": COMPONENT_ID,
        "BuilderSource": "ft17h.components.carrier_surround",
        "EvidenceStatus": "Cardboard carrier surround and clamping role are user-identified; annular dimensions and material thickness remain preliminary.",
        "MechanicalRelationship": "Cardboard dome/voice-coil carrier located in motor-front recess B; the forward phase-plug ring retains the carrier toward the horn while the three concealed motor-front screws clamp the stack. Exact cardboard edge, adhesive and radial dome seating remain provisional.",
        "ModelBoundary": "Separate annular cardboard dome/voice-coil carrier with two C/D lead-wire interruptions matched to the motor builder shared parameters; no material properties, tabs, adhesive or exact dome-seat edge profile inferred.",
        "ContinuityStatus": "Two outward-facing semicircular C/D reliefs interrupt the annular carrier through its thickness. Their angular positions are defined by the farthest radial tangent points from A centre; angles and semicircle radius remain construction placeholders.",
        "Parameter_axial_thickness_Value": thickness,
        "Parameter_axial_thickness_Unit": "mm",
        "Parameter_axial_thickness_Status": _record(parameters, "axial_thickness")["status"],
        "Parameter_axial_thickness_Provenance": _record(parameters, "axial_thickness")["provenance"],
        "SharedMotorInterface": "carrier recess radii, depth and lead-relief geometry are inherited from ft17h.components.motor",
    }
    for name, value in properties.items():
        if name not in obj.PropertiesList:
            obj.addProperty("App::PropertyString", name, "Evidence")
        setattr(obj, name, str(value))
    doc.recompute()
    return {
        "component_id": COMPONENT_ID, "objects": {"carrier_surround": obj},
        "interfaces": ("motor_carrier_surround_locating_recess",
                       "phase_plug_carrier_surround_clamp"),
        "references": {
            "inner_radius": v["carrier_recess_inner_radius"],
            "outer_radius": v["carrier_recess_outer_radius"],
            "thickness": thickness,
            "lead_relief_angles": motor_builder.lead_relief_angles(v),
            "lead_relief_tangent_points_on_A": motor_builder.lead_relief_tangent_points(v),
        },
        "parameters": {"axial_thickness": thickness},
        "motor_interface": v,
    }
