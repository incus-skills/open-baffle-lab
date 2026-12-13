"""FT17H terminal carrier PCB builder.

The front case owns the opening. The PCB is centred on that opening, with its
face parallel to the motor-front XY plane and its laminate thickness along Z.
Its width is constrained by the case-owned opening; its in-plane depth is an
editable image-derived provisional value. Terminals, pads, solder joints and
lead routing remain outside this carrier-plate model.
"""
from . import front_case as front_case_builder

COMPONENT_ID = "terminal_pcb"
DEFAULT_PARAMETERS = {
    "edge_clearance": {
        "value": 0.2, "unit": "mm", "status": "preliminary",
        "provenance": "Editable fit allowance on each X edge of the user-confirmed case opening; it does not set the board's Y depth or Z thickness.",
    },
    "board_depth": {
        "value": 8.0, "unit": "mm", "status": "preliminary",
        "provenance": "By-eye construction seed chosen to give the carrier a shallow in-plane footprint consistent with the qualitative front-view photograph fostex_ft17h-bare-drive-with-phase-plug.jpg. The image has no calibrated scale for this dimension; 8.0 mm is not image-measured or derived and must be revised when physical dimensions or a calibrated view are available.",
    },
    "board_thickness": {
        "value": 1.0, "unit": "mm", "status": "preliminary",
        "provenance": "Initial laminate-thickness construction placeholder; actual PCB thickness is not established by the photograph.",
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
    """Resolve the PCB width and centre from the case-owned opening contract."""
    opening = front_case_builder.terminal_cutout_interface(case_parameters)
    clearance_record = _record(parameters, "edge_clearance")
    depth_record = _record(parameters, "board_depth")
    thickness_record = _record(parameters, "board_thickness")
    clearance = float(clearance_record["value"])
    depth = float(depth_record["value"])
    thickness = float(thickness_record["value"])
    if clearance < 0:
        raise ValueError("PCB edge clearance cannot be negative")
    if depth <= 0 or thickness <= 0:
        raise ValueError("PCB depth and thickness must be positive")
    width = opening["opening_width"] - 2.0 * clearance
    if width <= 0:
        raise ValueError("PCB edge clearance consumes the case opening width")
    if thickness >= opening["opening_height"]:
        raise ValueError("PCB thickness must fit within the case opening height")
    return {
        "opening": opening,
        "edge_clearance": clearance,
        "board_width": width,
        "board_depth": depth,
        "board_thickness": thickness,
        "board_entry_edge_y": opening["centre_y"],
        "board_centre": (
            opening["centre_x"],
            opening["centre_y"] + depth / 2.0,
            opening["centre_z"],
        ),
        "clearance_record": clearance_record,
        "depth_record": depth_record,
        "thickness_record": thickness_record,
    }


def build(doc, parameters=None, case_parameters=None, context=None):
    """Build the centred XY carrier plate; assembly owns its placement."""
    import FreeCAD as App
    import Part

    context = context or {}
    resolved = resolve_parameters(parameters, case_parameters)
    opening = resolved["opening"]
    width = resolved["board_width"]
    depth = resolved["board_depth"]
    thickness = resolved["board_thickness"]
    centre_x, centre_y, centre_z = resolved["board_centre"]
    entry_edge_y = resolved["board_entry_edge_y"]

    # The board face is parallel to the motor front plate (XY); Z is laminate
    # thickness. Its centre is registered to the case opening's measured
    # rear-datum-derived centre, so the board passes through the opening edge-on.
    shape = Part.makeBox(
        width, depth, thickness,
        App.Vector(
            centre_x - width / 2.0,
            entry_edge_y,
            centre_z - thickness / 2.0,
        ),
    )
    obj = doc.getObject("TerminalCarrierPCB")
    if obj is None:
        obj = doc.addObject("Part::Feature", "TerminalCarrierPCB")
    elif obj.TypeId != "Part::Feature":
        raise TypeError("TerminalCarrierPCB exists but is not a Part::Feature")
    obj.Label = "Terminal carrier PCB — provisional XY carrier plate"
    obj.Shape = shape

    parent = context.get("parent")
    if parent is not None and obj not in parent.Group:
        parent.addObject(obj)
    if "placement" in context:
        obj.Placement = context["placement"]

    properties = {
        "ComponentID": COMPONENT_ID,
        "BuilderSource": "ft17h.components.terminal_pcb",
        "EvidenceStatus": "Board topology and XY orientation are image-observed in fostex_ft17h-bare-drive-with-phase-plug.jpg; board depth and laminate thickness are provisional construction placeholders.",
        "MechanicalRelationship": "Board face is parallel to the motor-front XY plane with normal +Z. Its X/Z centre aligns with the case-owned opening centre; its outer Y entry edge is registered to the lower-wall opening reference plane and the board extends inward along +Y. Its X width is derived from opening width. This PCB builder does not infer or change the motor's axial placement.",
        "ElectricalRelationship": "Voice-coil leads terminate at this carrier; terminal positions, contacts and lead routing remain unresolved.",
        "ModelBoundary": "Carrier plate only. No terminal blocks, copper pads, holes, solder joints, conductor geometry or exact PCB laminate specification inferred.",
        "BoardPlane": "XY (parallel to motor-front datum)",
        "BoardNormal": "+Z",
        "BoardCentreLocal": "(%.3f, %.3f, %.3f) mm" % (centre_x, centre_y, centre_z),
        "BoardEntryEdgeLocalY": "%.3f mm" % entry_edge_y,
        "BoardOutlineLocal": "%.3f x %.3f mm (X width x Y depth)" % (width, depth),
        "Parameter_edge_clearance_Value": resolved["edge_clearance"],
        "Parameter_edge_clearance_Unit": resolved["clearance_record"].get("unit", "mm"),
        "Parameter_edge_clearance_Status": resolved["clearance_record"].get("status", ""),
        "Parameter_edge_clearance_Provenance": resolved["clearance_record"].get("provenance", ""),
        "Parameter_board_depth_Value": depth,
        "Parameter_board_depth_Unit": resolved["depth_record"].get("unit", "mm"),
        "Parameter_board_depth_Status": resolved["depth_record"].get("status", ""),
        "Parameter_board_depth_Provenance": resolved["depth_record"].get("provenance", ""),
        "Parameter_board_thickness_Value": thickness,
        "Parameter_board_thickness_Unit": resolved["thickness_record"].get("unit", "mm"),
        "Parameter_board_thickness_Status": resolved["thickness_record"].get("status", ""),
        "Parameter_board_thickness_Provenance": resolved["thickness_record"].get("provenance", ""),
        "PairedCaseOpening": "%.3f x %.3f mm" % (
            opening["opening_width"], opening["opening_height"]),
        "PairedCaseOpeningStatus": "Width and height user-confirmed; centreline 22 mm from rear datum user-confirmed; lower (-Y) face orientation remains photo-based.",
        "BoardOutlineStatus": "X width derived from opening width minus twice the preliminary edge allowance; Y depth and Z thickness are provisional construction placeholders, not image-measured dimensions.",
        "CentreAlignmentStatus": "Board X/Z centre coincides with the case-owned opening centre; its outer Y entry edge is registered to the lower-wall opening reference plane and extends inward +Y. The opening geometry and rear-datum measurement are unchanged.",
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
            "board_depth": depth,
            "board_thickness": thickness,
            "board_centre": resolved["board_centre"],
            "board_entry_edge_y": resolved["board_entry_edge_y"],
            "edge_clearance": resolved["edge_clearance"],
            "board_plane": "XY",
            "board_normal": "+Z",
        },
        "parameters": {
            "board_width": width,
            "board_depth": depth,
            "board_thickness": thickness,
            "edge_clearance": resolved["edge_clearance"],
        },
    }
