"""FT17H terminal carrier PCB builder.

The front case owns the opening. The PCB is centred on that opening, with its
face parallel to the motor-front XY plane and its laminate thickness along Z.
Its width is constrained by the case-owned opening; its in-plane depth is an
editable image-derived provisional value. Two separate metal-terminal blade
envelopes are placed relative to the carrier from the side elevation in
Library image fostex_FT17H.png; their exact thickness, bend profile and
through-depth location remain provisional. Pads, solder joints and lead
routing remain outside this model.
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
    "terminal_count": {
        "value": 2, "unit": "count", "status": "observed",
        "provenance": "Two separate metal terminal blades are visible below the PCB carrier in the side elevation of Library image fostex_FT17H.png.",
    },
    "terminal_pair_half_spacing": {
        "value": 8.2, "unit": "mm", "status": "preliminary",
        "provenance": "Raster-derived estimate from the terminal pair's symmetric X positions relative to the carrier centre in Library image fostex_FT17H.png, registered to the drawing's Ø87 mm flange callout; not a physical measurement.",
    },
    "terminal_blade_width": {
        "value": 2.6, "unit": "mm", "status": "preliminary",
        "provenance": "Raster-derived envelope estimate from the side elevation in Library image fostex_FT17H.png; actual stamped profile is unresolved.",
    },
    "terminal_blade_projection": {
        "value": 4.2, "unit": "mm", "status": "preliminary",
        "provenance": "Raster-derived downward projection estimate from the PCB carrier edge in the side elevation in Library image fostex_FT17H.png; not a physical measurement.",
    },
    "terminal_blade_thickness": {
        "value": 0.5, "unit": "mm", "status": "preliminary",
        "provenance": "Visualisation-only thickness placeholder; the side elevation in Library image fostex_FT17H.png does not establish the metal gauge.",
    },
    "terminal_depth_offset": {
        "value": 0.0, "unit": "mm", "status": "preliminary",
        "provenance": "The side elevation in Library image fostex_FT17H.png does not resolve terminal position through PCB depth. Zero places the blade envelopes at carrier mid-depth as a neutral, editable projection assumption; revise from physical inspection or another calibrated view.",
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
    terminal_count = int(_record(parameters, "terminal_count")["value"])
    terminal_half_spacing = float(_record(parameters, "terminal_pair_half_spacing")["value"])
    terminal_blade_width = float(_record(parameters, "terminal_blade_width")["value"])
    terminal_blade_projection = float(_record(parameters, "terminal_blade_projection")["value"])
    terminal_blade_thickness = float(_record(parameters, "terminal_blade_thickness")["value"])
    terminal_depth_offset = float(_record(parameters, "terminal_depth_offset")["value"])
    if clearance < 0:
        raise ValueError("PCB edge clearance cannot be negative")
    if depth <= 0 or thickness <= 0:
        raise ValueError("PCB depth and thickness must be positive")
    width = opening["opening_width"] - 2.0 * clearance
    if width <= 0:
        raise ValueError("PCB edge clearance consumes the case opening width")
    if thickness >= opening["opening_height"]:
        raise ValueError("PCB thickness must fit within the case opening height")
    if terminal_count != 2:
        raise ValueError("The current side-elevation terminal reference contains exactly two blades")
    if min(terminal_half_spacing, terminal_blade_width,
           terminal_blade_projection, terminal_blade_thickness) <= 0:
        raise ValueError("Terminal blade envelope dimensions must be positive")
    if terminal_half_spacing + terminal_blade_width / 2.0 >= width / 2.0:
        raise ValueError("Terminal blade envelope lies outside the PCB carrier width")
    if abs(terminal_depth_offset) + terminal_blade_thickness / 2.0 >= depth / 2.0:
        raise ValueError("Terminal depth offset places the blade outside the PCB carrier depth")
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
        "terminal_count": terminal_count,
        "terminal_pair_half_spacing": terminal_half_spacing,
        "terminal_blade_width": terminal_blade_width,
        "terminal_blade_projection": terminal_blade_projection,
        "terminal_blade_thickness": terminal_blade_thickness,
        "terminal_depth_offset": terminal_depth_offset,
        "terminal_records": {key: _record(parameters, key) for key in (
            "terminal_count", "terminal_pair_half_spacing",
            "terminal_blade_width", "terminal_blade_projection",
            "terminal_blade_thickness", "terminal_depth_offset",
        )},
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

    # The side elevation resolves the pair's X positions and downward Z
    # projection relative to the carrier. Its Y/depth coordinate is not
    # visible, so the mid-depth placement is an explicit projection assumption.
    terminal_half_spacing = resolved["terminal_pair_half_spacing"]
    terminal_blade_width = resolved["terminal_blade_width"]
    terminal_blade_projection = resolved["terminal_blade_projection"]
    terminal_blade_thickness = resolved["terminal_blade_thickness"]
    terminal_depth_offset = resolved["terminal_depth_offset"]
    terminal_y = centre_y + terminal_depth_offset
    terminal_bottom_z = centre_z - thickness / 2.0 - terminal_blade_projection
    terminal_shapes = []
    for terminal_x in (-terminal_half_spacing, terminal_half_spacing):
        terminal_shapes.append(Part.makeBox(
            terminal_blade_width,
            terminal_blade_thickness,
            terminal_blade_projection,
            App.Vector(
                centre_x + terminal_x - terminal_blade_width / 2.0,
                terminal_y - terminal_blade_thickness / 2.0,
                terminal_bottom_z,
            ),
        ))
    contacts_obj = doc.getObject("TerminalMetalContacts")
    if contacts_obj is None:
        contacts_obj = doc.addObject("Part::Feature", "TerminalMetalContacts")
    elif contacts_obj.TypeId != "Part::Feature":
        raise TypeError("TerminalMetalContacts exists but is not a Part::Feature")
    contacts_obj.Label = "Two metal terminal blades — side-elevation reference envelopes"
    contacts_obj.Shape = Part.makeCompound(terminal_shapes)
    if parent is not None and contacts_obj not in parent.Group:
        parent.addObject(contacts_obj)
    if "placement" in context:
        contacts_obj.Placement = context["placement"]

    terminal_properties = {
        "ComponentID": "terminal_contacts",
        "EvidenceStatus": "Two terminal positions observed in the side elevation of Library image fostex_FT17H.png; dimensions are raster-derived envelopes, not measured metal geometry.",
        "CarrierRelationship": "Two blades are centred at X = +/- %.3f mm relative to the carrier centre and project %.3f mm below its lower Z face." % (terminal_half_spacing, terminal_blade_projection),
        "DepthPlacementStatus": "Y offset %.3f mm from carrier mid-depth is a projection-only assumption because the source side elevation does not resolve terminal depth; the offset remains editable." % terminal_depth_offset,
        "GeometryBoundary": "Separate two-solid rectangular envelope only; stamped bends, exact cross-section, metal gauge, solder pads, contacts and lead routing are unresolved.",
    }
    for key, value in terminal_properties.items():
        if key not in contacts_obj.PropertiesList:
            contacts_obj.addProperty("App::PropertyString", key, "Evidence")
        setattr(contacts_obj, key, str(value))
    for key, record in resolved["terminal_records"].items():
        prefix = "Parameter_" + key
        for suffix, value in (
            ("Value", record.get("value")),
            ("Unit", record.get("unit", "")),
            ("Status", record.get("status", "")),
            ("Provenance", record.get("provenance", "")),
        ):
            name = prefix + "_" + suffix
            if name not in contacts_obj.PropertiesList:
                contacts_obj.addProperty("App::PropertyString", name, "Evidence")
            setattr(contacts_obj, name, str(value))

    properties = {
        "ComponentID": COMPONENT_ID,
        "BuilderSource": "ft17h.components.terminal_pcb",
        "EvidenceStatus": "Carrier-board topology and XY orientation are image-observed in fostex_ft17h-bare-drive-with-phase-plug.jpg; two metal terminal positions are observed in the side elevation of Library image fostex_FT17H.png. Board depth, laminate thickness and terminal envelope dimensions retain explicit provisional status.",
        "MechanicalRelationship": "Board face is parallel to the motor-front XY plane with normal +Z. Its X/Z centre aligns with the case-owned opening centre; its outer Y entry edge is registered to the lower-wall opening reference plane and the board extends inward along +Y. Its X width is derived from opening width. This PCB builder does not infer or change the motor's axial placement.",
        "ElectricalRelationship": "Two metal terminal blade positions are shown as separate raster-derived envelopes; copper pads, solder joints, contact construction and voice-coil lead routing remain unresolved.",
        "ModelBoundary": "This object is the carrier plate only. Two separate metal terminal envelope solids are returned alongside it; no copper pads, holes, solder joints, conductor routing or exact PCB laminate specification is inferred.",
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
        "TerminalPositionEvidence": "Two metal terminal blade locations are observed relative to the carrier in the side elevation of Library image fostex_FT17H.png; the separate envelope geometry carries its own raster-derived parameter records.",
        "CentreAlignmentStatus": "Board X/Z centre coincides with the case-owned opening centre; its outer Y entry edge is registered to the lower-wall opening reference plane and extends inward +Y. The opening geometry and rear-datum measurement are unchanged.",
    }
    for name, value in properties.items():
        if name not in obj.PropertiesList:
            obj.addProperty("App::PropertyString", name, "Evidence")
        setattr(obj, name, str(value))

    doc.recompute()
    return {
        "component_id": COMPONENT_ID,
        "objects": {"terminal_pcb": obj, "terminal_contacts": contacts_obj},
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
            "terminal_count": resolved["terminal_count"],
            "terminal_pair_half_spacing": terminal_half_spacing,
            "terminal_blade_width": terminal_blade_width,
            "terminal_blade_projection": terminal_blade_projection,
            "terminal_blade_thickness": terminal_blade_thickness,
            "terminal_depth_offset": terminal_depth_offset,
            "board_plane": "XY",
            "board_normal": "+Z",
        },
        "parameters": {
            "board_width": width,
            "board_depth": depth,
            "board_thickness": thickness,
            "edge_clearance": resolved["edge_clearance"],
            "terminal_count": resolved["terminal_count"],
            "terminal_pair_half_spacing": terminal_half_spacing,
            "terminal_blade_width": terminal_blade_width,
            "terminal_blade_projection": terminal_blade_projection,
            "terminal_blade_thickness": terminal_blade_thickness,
            "terminal_depth_offset": terminal_depth_offset,
        },
    }
