"""FT17H terminal carrier PCB builder.

The front case owns the opening. This builder derives the PCB outline from
that opening plus an explicit fit allowance; it never edits the case geometry.
The board is a preliminary carrier plate only: terminals, pads, solder joints
and lead routing are not dimensioned by the available photograph.
"""
from . import front_case as front_case_builder

COMPONENT_ID = "terminal_pcb"
DEFAULT_PARAMETERS = {
    "edge_clearance": {
        "value": 0.2, "unit": "mm", "status": "preliminary",
        "provenance": "Editable assembly-fit allowance on each edge of the user-confirmed case opening; not measured.",
    },
    "board_thickness": {
        "value": 1.0, "unit": "mm", "status": "preliminary",
        "provenance": "Initial visual construction placeholder; actual PCB laminate thickness not established.",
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


def resolve_parameters(parameters=None, case_parameters=None):
    """Resolve board dimensions from the case-owned cutout contract."""
    opening = front_case_builder.terminal_cutout_interface(case_parameters)
    clearance_record = _record(parameters, "edge_clearance")
    thickness_record = _record(parameters, "board_thickness")
    clearance = float(clearance_record["value"])
    thickness = float(thickness_record["value"])
    if clearance < 0:
        raise ValueError("PCB edge clearance cannot be negative")
    if thickness <= 0:
        raise ValueError("PCB thickness must be positive")
    width = opening["opening_width"] - 2.0 * clearance
    height = opening["opening_height"] - 2.0 * clearance
    if width <= 0 or height <= 0:
        raise ValueError("PCB edge clearance consumes the case opening")
    return {
        "opening": opening,
        "edge_clearance": clearance,
        "board_thickness": thickness,
        "board_width": width,
        "board_height": height,
        "clearance_record": clearance_record,
        "thickness_record": thickness_record,
    }


def build(doc, parameters=None, case_parameters=None, context=None):
    """Build a local-coordinate carrier plate; assembly owns its placement."""
    import FreeCAD as App
    import Part

    context = context or {}
    resolved = resolve_parameters(parameters, case_parameters)
    opening = resolved["opening"]
    width = resolved["board_width"]
    height = resolved["board_height"]
    thickness = resolved["board_thickness"]

    shape = Part.makeBox(
        width, thickness, height,
        App.Vector(-width / 2.0, opening["centre_y"],
                   opening["centre_z"] - height / 2.0),
    )
    obj = doc.getObject("TerminalCarrierPCB")
    if obj is None:
        obj = doc.addObject("Part::Feature", "TerminalCarrierPCB")
    elif obj.TypeId != "Part::Feature":
        raise TypeError("TerminalCarrierPCB exists but is not a Part::Feature")
    obj.Label = "Terminal carrier PCB — preliminary carrier plate"
    obj.Shape = shape

    parent = context.get("parent")
    if parent is not None and obj not in parent.Group:
        parent.addObject(obj)
    if "placement" in context:
        obj.Placement = context["placement"]

    properties = {
        "ComponentID": COMPONENT_ID,
        "BuilderSource": "ft17h.components.terminal_pcb",
        "EvidenceStatus": "Separate purple carrier board and terminal carrier are visible in fostex_ft17h-bare-drive-without-phase-plug.jpg; image establishes topology only.",
        "MechanicalRelationship": "Board outline is derived from the front-case terminal opening and shared edge-clearance parameter. Board uses the same local datum and assembly placement as the case.",
        "ElectricalRelationship": "Voice-coil leads terminate at this carrier and pass through the motor-front lead-relief route; terminal positions and lead routing remain unresolved.",
        "ModelBoundary": "Carrier plate only. No terminal blocks, copper pads, holes, solder joints, conductor geometry or exact PCB laminate specification inferred.",
        "Parameter_edge_clearance_Value": resolved["edge_clearance"],
        "Parameter_edge_clearance_Unit": resolved["clearance_record"].get("unit", "mm"),
        "Parameter_edge_clearance_Status": resolved["clearance_record"].get("status", ""),
        "Parameter_edge_clearance_Provenance": resolved["clearance_record"].get("provenance", ""),
        "Parameter_board_thickness_Value": thickness,
        "Parameter_board_thickness_Unit": resolved["thickness_record"].get("unit", "mm"),
        "Parameter_board_thickness_Status": resolved["thickness_record"].get("status", ""),
        "Parameter_board_thickness_Provenance": resolved["thickness_record"].get("provenance", ""),
        "PairedCaseOpening": "%.3f x %.3f mm" % (
            opening["opening_width"], opening["opening_height"]),
        "PairedCaseOpeningStatus": "Width and height user-confirmed; centreline 22 mm from rear datum user-confirmed; lower (-Y) face orientation remains photo-based.",
        "BoardOutlineStatus": "Derived from opening minus twice the explicit preliminary edge clearance; not an independent measured PCB outline.",
    }
    for name, value in properties.items():
        if name not in obj.PropertiesList:
            obj.addProperty("App::PropertyString", name, "Evidence")
        setattr(obj, name, str(value))

    doc.recompute()
    return {
        "component_id": COMPONENT_ID,
        "objects": {"terminal_pcb": obj},
        "interfaces": ("front_case_terminal_cutout",
                       "voice_coil_lead_terminal_route"),
        "references": {
            "opening": opening,
            "board_width": width,
            "board_height": height,
            "board_thickness": thickness,
            "edge_clearance": resolved["edge_clearance"],
        },
        "parameters": {
            "board_width": width,
            "board_height": height,
            "board_thickness": thickness,
            "edge_clearance": resolved["edge_clearance"],
        },
    }
