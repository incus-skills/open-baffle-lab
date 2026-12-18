"""FT17H terminal carrier PCB builder.

The front case owns the opening. The PCB is centred on that opening, with its
face parallel to the motor-front XY plane and its laminate thickness along Z.
Its width is constrained by the case-owned opening; its rounded outline,
in-plane depth and laminate thickness retain provisional values. The carrier
and all attached references are rotated 180 degrees in-plane so two male
quick-connect spade tabs point outward. The user-confirmed tab constraints are
4 mm riveted attachment width, 3 mm blade width, 45-degree side bend and
35-degree top splay. Rivets are separate solids and the PCB retaining screw is
a separate centre reference. Rivet size, metal gauge, exact stamped profile,
pads, solder joints and mating receptacle fit remain unresolved.
"""
import math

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
    "board_corner_radius": {
        "value": 1.0, "unit": "mm", "status": "preliminary",
        "provenance": "Editable outline seed for the softened PCB carrier perimeter visible in Library image fostex_ft17h-terminals.jpg; the low-resolution image does not calibrate the corner radius.",
    },
    "board_edge_notch_width": {
        "value": 8.5, "unit": "mm", "status": "preliminary",
        "provenance": "Image-derived construction placeholder for the central relief visible on the terminal-facing PCB edge in Library image fostex_ft17h-terminals.jpg; not dimensionally calibrated.",
    },
    "board_edge_notch_depth": {
        "value": 1.4, "unit": "mm", "status": "preliminary",
        "provenance": "Image-derived construction placeholder for the central relief visible on the terminal-facing PCB edge in Library image fostex_ft17h-terminals.jpg; not dimensionally calibrated.",
    },
    "board_notch_corner_radius": {
        "value": 0.35, "unit": "mm", "status": "preliminary",
        "provenance": "Editable corner softening seed for the image-observed central PCB edge relief; not dimensionally calibrated.",
    },
    "carrier_rotation_deg": {
        "value": 180.0, "unit": "deg", "status": "user_confirmed",
        "provenance": "User-directed 180-degree in-plane rotation so the metal terminal tabs point outward from the driver case.",
    },
    "terminal_count": {
        "value": 2, "unit": "count", "status": "observed",
        "provenance": "Two separate metal terminal blades are visible below the PCB carrier in the side elevation of Library image fostex_FT17H.png.",
    },
    "terminal_pair_half_spacing": {
        "value": 8.2, "unit": "mm", "status": "preliminary",
        "provenance": "Raster-derived estimate from the terminal pair's symmetric X positions relative to the carrier centre in Library image fostex_FT17H.png, registered to the drawing's Ø87 mm flange callout; not a physical measurement.",
    },
    "terminal_attachment_width": {
        "value": 4.0, "unit": "mm", "status": "user_confirmed",
        "provenance": "User-confirmed width of the metal terminal portion attached to the PCB; geometry is riveted. Shape correspondence is also informed by Library image fostex_ft17h-terminals.jpg.",
    },
    "terminal_blade_width": {
        "value": 3.0, "unit": "mm", "status": "user_confirmed",
        "provenance": "User-confirmed 3 mm spade-terminal width. The terminal photograph fostex_ft17h-terminals.jpg supplies qualitative topology, not a dimensional calibration.",
    },
    "terminal_bend_angle": {
        "value": 45.0, "unit": "deg", "status": "user_confirmed",
        "provenance": "User-confirmed side-elevation bend angle for each spade terminal.",
    },
    "terminal_top_splay_angle": {
        "value": 35.0, "unit": "deg", "status": "user_confirmed",
        "provenance": "User-confirmed top-view splay referenced to the radial line through each rivet centre; terminal photograph fostex_ft17h-terminals.jpg provides qualitative orientation evidence.",
    },
    "terminal_rivet_diameter": {
        "value": 1.6, "unit": "mm", "status": "preliminary",
        "provenance": "Editable visualisation placeholder for the two rivet attachments; Library image fostex_ft17h-terminals.jpg shows riveted attachment but does not establish rivet diameter.",
    },
    "terminal_attachment_length": {
        "value": 2.0, "unit": "mm", "status": "preliminary",
        "provenance": "Editable footprint placeholder for the 4 mm-wide riveted PCB attachment land; not calibrated from the photograph.",
    },
    "terminal_shoulder_length": {
        "value": 0.8, "unit": "mm", "status": "preliminary",
        "provenance": "Editable tapered transition length from the 4 mm riveted attachment land to the 3 mm male blade; the low-resolution photograph does not calibrate this stamped feature.",
    },
    "terminal_tip_chamfer": {
        "value": 0.5, "unit": "mm", "status": "preliminary",
        "provenance": "Editable clipped-nose construction seed for the male flat spade blade; exact manufactured tip treatment remains unresolved.",
    },
    "terminal_rivet_head_diameter": {
        "value": 2.4, "unit": "mm", "status": "preliminary",
        "provenance": "Visualisation placeholder for the rivet head observed on the PCB carrier; the photograph does not establish head diameter.",
    },
    "terminal_rivet_head_height": {
        "value": 0.3, "unit": "mm", "status": "preliminary",
        "provenance": "Visualisation placeholder for a low-profile rivet head above the PCB surface; the photograph does not establish head height or profile.",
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


def terminal_plan_angle(terminal_x, splay_angle=35.0):
    """Return the spade centreline angle in XY from the +X axis.

    Each terminal splays outward by the signed angle from the radial line
    joining the PCB centre to its own rivet centre.
    """
    if terminal_x == 0:
        raise ValueError("Terminal rivet must be offset from the PCB centre")
    radial_angle = 0.0 if terminal_x > 0.0 else 180.0
    signed_splay = float(splay_angle) if terminal_x > 0.0 else -float(splay_angle)
    return radial_angle + signed_splay


def board_outline_points(width, depth, notch_width, notch_depth):
    """Return the carrier perimeter with a central terminal-edge relief.

    The notch is authored on the +Y edge in component-local coordinates.
    The user-confirmed 180-degree carrier rotation brings it to the terminal-
    facing -Y edge in the assembled orientation.
    """
    width, depth = float(width), float(depth)
    notch_width, notch_depth = float(notch_width), float(notch_depth)
    if min(width, depth, notch_width, notch_depth) <= 0.0:
        raise ValueError("PCB outline and notch dimensions must be positive")
    if notch_width >= width or notch_depth >= depth:
        raise ValueError("PCB edge relief must remain inside the carrier outline")
    half_width, half_depth, half_notch = width / 2.0, depth / 2.0, notch_width / 2.0
    notch_floor = half_depth - notch_depth
    return (
        (-half_width, -half_depth),
        (half_width, -half_depth),
        (half_width, half_depth),
        (half_notch, half_depth),
        (half_notch, notch_floor),
        (-half_notch, notch_floor),
        (-half_notch, half_depth),
        (-half_width, half_depth),
    )


def _rotate_shape(shape, centre, axis, angle):
    """Apply a FreeCAD TopoShape rotation across mutating/returning API forms."""
    result = shape.rotate(centre, axis, angle)
    return result if result is not None else shape


def _vertical_edges(shape, thickness, predicate):
    selected = []
    for edge in shape.Edges:
        vertices = edge.Vertexes
        if len(vertices) != 2:
            continue
        start, end = vertices[0].Point, vertices[1].Point
        if (abs(start.x - end.x) <= 1e-7 and
                abs(start.y - end.y) <= 1e-7 and
                abs(abs(start.z - end.z) - thickness) <= 1e-7 and
                predicate(start.x, start.y)):
            selected.append(edge)
    return selected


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
    attachment_width = float(_record(parameters, "terminal_attachment_width")["value"])
    bend_angle = float(_record(parameters, "terminal_bend_angle")["value"])
    splay_angle = float(_record(parameters, "terminal_top_splay_angle")["value"])
    rivet_diameter = float(_record(parameters, "terminal_rivet_diameter")["value"])
    attachment_length = float(_record(parameters, "terminal_attachment_length")["value"])
    shoulder_length = float(_record(parameters, "terminal_shoulder_length")["value"])
    tip_chamfer = float(_record(parameters, "terminal_tip_chamfer")["value"])
    rivet_head_diameter = float(_record(parameters, "terminal_rivet_head_diameter")["value"])
    rivet_head_height = float(_record(parameters, "terminal_rivet_head_height")["value"])
    if clearance < 0:
        raise ValueError("PCB edge clearance cannot be negative")
    if depth <= 0 or thickness <= 0:
        raise ValueError("PCB depth and thickness must be positive")
    width = opening["opening_width"] - 2.0 * clearance
    if width <= 0:
        raise ValueError("PCB edge clearance consumes the case opening width")
    corner_radius = float(_record(parameters, "board_corner_radius")["value"])
    notch_width = float(_record(parameters, "board_edge_notch_width")["value"])
    notch_depth = float(_record(parameters, "board_edge_notch_depth")["value"])
    notch_radius = float(_record(parameters, "board_notch_corner_radius")["value"])
    carrier_rotation = float(_record(parameters, "carrier_rotation_deg")["value"])
    azimuth = float(opening["azimuth_deg"])
    if corner_radius <= 0 or corner_radius >= min(depth, width) / 2.0:
        raise ValueError("PCB corner radius must be positive and smaller than half its outline")
    if (notch_width <= 0 or notch_width >= width or
            notch_depth <= 0 or notch_depth >= depth or
            notch_radius <= 0 or notch_radius >= min(notch_width / 2.0, notch_depth)):
        raise ValueError("PCB edge-relief dimensions are invalid")
    if not math.isfinite(carrier_rotation):
        raise ValueError("PCB carrier rotation must be finite")
    if thickness >= opening["opening_height"]:
        raise ValueError("PCB thickness must fit within the case opening height")
    if terminal_count != 2:
        raise ValueError("The current side-elevation terminal reference contains exactly two blades")
    if min(terminal_half_spacing, terminal_blade_width,
           terminal_blade_projection, terminal_blade_thickness,
           attachment_width, rivet_diameter, attachment_length,
           shoulder_length, tip_chamfer, rivet_head_diameter,
           rivet_head_height) <= 0:
        raise ValueError("Terminal and rivet dimensions must be positive")
    if not (0.0 < bend_angle < 90.0 and 0.0 < splay_angle < 90.0):
        raise ValueError("Terminal bend and splay angles must be between 0 and 90 degrees")
    if attachment_width < terminal_blade_width:
        raise ValueError("PCB attachment land must not be narrower than the spade blade")
    if shoulder_length >= terminal_blade_projection or tip_chamfer >= terminal_blade_width / 2.0:
        raise ValueError("Male spade shoulder/tip dimensions exceed the blade envelope")
    if rivet_head_diameter < rivet_diameter:
        raise ValueError("Rivet head diameter must not be smaller than its shank")
    if terminal_half_spacing + terminal_blade_width / 2.0 >= width / 2.0:
        raise ValueError("Terminal blade envelope lies outside the PCB carrier width")
    if abs(terminal_depth_offset) + terminal_blade_thickness / 2.0 >= depth / 2.0:
        raise ValueError("Terminal depth offset places the blade outside the PCB carrier depth")
    local_board_centre = (opening["centre_x"],
                          opening["centre_y"] + depth / 2.0)
    azimuth_rad = math.radians(azimuth)
    board_centre = (
        local_board_centre[0] * math.cos(azimuth_rad) -
        local_board_centre[1] * math.sin(azimuth_rad),
        local_board_centre[0] * math.sin(azimuth_rad) +
        local_board_centre[1] * math.cos(azimuth_rad),
        opening["centre_z"],
    )
    return {
        "opening": opening,
        "edge_clearance": clearance,
        "board_width": width,
        "board_depth": depth,
        "board_thickness": thickness,
        "board_corner_radius": corner_radius,
        "board_edge_notch_width": notch_width,
        "board_edge_notch_depth": notch_depth,
        "board_notch_corner_radius": notch_radius,
        "board_outline_points": board_outline_points(width, depth, notch_width, notch_depth),
        "carrier_rotation_deg": carrier_rotation,
        "case_azimuth_deg": azimuth,
        "combined_rotation_deg": carrier_rotation + azimuth,
        "board_entry_edge_y": opening["centre_y"],
        "board_centre": board_centre,
        "clearance_record": clearance_record,
        "depth_record": depth_record,
        "thickness_record": thickness_record,
        "terminal_count": terminal_count,
        "terminal_pair_half_spacing": terminal_half_spacing,
        "terminal_blade_width": terminal_blade_width,
        "terminal_attachment_width": attachment_width,
        "terminal_bend_angle": bend_angle,
        "terminal_top_splay_angle": splay_angle,
        "terminal_rivet_diameter": rivet_diameter,
        "terminal_attachment_length": attachment_length,
        "terminal_shoulder_length": shoulder_length,
        "terminal_tip_chamfer": tip_chamfer,
        "terminal_rivet_head_diameter": rivet_head_diameter,
        "terminal_rivet_head_height": rivet_head_height,
        "terminal_blade_projection": terminal_blade_projection,
        "terminal_blade_thickness": terminal_blade_thickness,
        "terminal_depth_offset": terminal_depth_offset,
        "terminal_records": {key: _record(parameters, key) for key in (
            "terminal_count", "terminal_pair_half_spacing",
            "terminal_blade_width", "terminal_attachment_width",
            "terminal_bend_angle", "terminal_top_splay_angle",
            "terminal_rivet_diameter", "terminal_attachment_length",
            "terminal_shoulder_length", "terminal_tip_chamfer",
            "terminal_rivet_head_diameter", "terminal_rivet_head_height",
            "terminal_blade_projection", "terminal_blade_thickness",
            "terminal_depth_offset",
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
    board_bottom_z = centre_z - thickness / 2.0
    local_outline = resolved["board_outline_points"]
    rotation = math.radians(resolved["combined_rotation_deg"])
    cos_rotation, sin_rotation = math.cos(rotation), math.sin(rotation)

    def rotate_outline_point(x, y):
        """Rotate a local XY point about the carrier centre before BRep creation."""
        return (
            centre_x + x * cos_rotation - y * sin_rotation,
            centre_y + x * sin_rotation + y * cos_rotation,
        )

    # Apply the carrier orientation to the profile coordinates themselves.
    # This avoids relying on TopoShape.rotate() return/mutation semantics for
    # the PCB's defining edge relief.
    rotated_outline = [rotate_outline_point(x, y) for x, y in local_outline]
    outline_vertices = [
        App.Vector(x, y, board_bottom_z) for x, y in rotated_outline
    ]
    outline_wire = Part.Wire(
        Part.makePolygon(outline_vertices + [outline_vertices[0]]).Edges
    )
    shape = Part.Face(outline_wire).extrude(App.Vector(0, 0, thickness))
    half_width, half_depth = width / 2.0, depth / 2.0
    outer_corner_points = [
        rotate_outline_point(x, y)
        for x, y in (
            (-half_width, -half_depth),
            (half_width, -half_depth),
            (half_width, half_depth),
            (-half_width, half_depth),
        )
    ]
    outer_edges = _vertical_edges(
        shape, thickness,
        lambda x, y: any(
            abs(x - px) <= 1e-7 and abs(y - py) <= 1e-7
            for px, py in outer_corner_points
        ),
    )
    if len(outer_edges) != 4:
        raise RuntimeError("PCB outline must expose four external corner edges")
    shape = shape.makeFillet(resolved["board_corner_radius"], outer_edges)
    notch_half = resolved["board_edge_notch_width"] / 2.0
    notch_floor_local_y = half_depth - resolved["board_edge_notch_depth"]
    notch_corner_points = [
        rotate_outline_point(x, notch_floor_local_y)
        for x in (-notch_half, notch_half)
    ]
    notch_edges = _vertical_edges(
        shape, thickness,
        lambda x, y: any(
            abs(x - px) <= 1e-7 and abs(y - py) <= 1e-7
            for px, py in notch_corner_points
        ),
    )
    if len(notch_edges) != 2:
        raise RuntimeError("PCB terminal-edge relief must expose two internal corners")
    shape = shape.makeFillet(resolved["board_notch_corner_radius"], notch_edges)
    if shape.isNull() or not shape.isValid():
        raise RuntimeError("Rounded PCB carrier outline is not a valid BRep")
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

    # Shared rotation centre for the separately constructed terminal tabs,
    # rivets and retaining-screw reference. The PCB outline itself has already
    # been rotated in profile coordinates above.
    carrier_centre = App.Vector(centre_x, centre_y, centre_z)

    # The side elevation resolves the pair's X positions and downward Z
    # projection relative to the carrier. Its Y/depth coordinate is not
    # visible, so the mid-depth placement is an explicit projection assumption.
    terminal_half_spacing = resolved["terminal_pair_half_spacing"]
    terminal_blade_width = resolved["terminal_blade_width"]
    terminal_blade_projection = resolved["terminal_blade_projection"]
    terminal_blade_thickness = resolved["terminal_blade_thickness"]
    terminal_depth_offset = resolved["terminal_depth_offset"]
    azimuth_rad = math.radians(resolved["case_azimuth_deg"])
    terminal_y_offset = terminal_depth_offset * math.cos(azimuth_rad)
    terminal_x_offset = -terminal_depth_offset * math.sin(azimuth_rad)
    terminal_y = centre_y + terminal_y_offset
    terminal_shapes = []
    rivet_shapes = []
    attachment_width = resolved["terminal_attachment_width"]
    attachment_length = resolved["terminal_attachment_length"]
    bend_angle = resolved["terminal_bend_angle"]
    blade_length = terminal_blade_projection / math.cos(math.radians(bend_angle))
    splay_angle = resolved["terminal_top_splay_angle"]
    shoulder_length = resolved["terminal_shoulder_length"]
    tip_chamfer = resolved["terminal_tip_chamfer"]
    rivet_diameter = resolved["terminal_rivet_diameter"]
    rivet_head_diameter = resolved["terminal_rivet_head_diameter"]
    rivet_head_height = resolved["terminal_rivet_head_height"]
    lower_board_face_z = centre_z - thickness / 2.0
    for terminal_x in (-terminal_half_spacing, terminal_half_spacing):
        rivet_centre = App.Vector(
            centre_x + terminal_x * math.cos(azimuth_rad) + terminal_x_offset,
            terminal_y + terminal_x * math.sin(azimuth_rad),
            lower_board_face_z,
        )
        # Flat 4 mm PCB attachment land and 3 mm spade blade are separate
        # portions of one stamped terminal. The blade is rotated 45 degrees
        # in side elevation, then splayed 35 degrees about the rivet centre.
        blade_plan_angle = terminal_plan_angle(terminal_x, splay_angle)
        plan_rotation = blade_plan_angle - 90.0
        attachment = Part.makeBox(
            attachment_width, attachment_length, terminal_blade_thickness,
            App.Vector(
                rivet_centre.x - attachment_width / 2.0,
                rivet_centre.y - attachment_length / 2.0,
                lower_board_face_z - terminal_blade_thickness,
            ),
        )
        attachment = _rotate_shape(
            attachment, rivet_centre, App.Vector(0, 0, 1), plan_rotation
        )
        half_attachment = attachment_width / 2.0
        half_blade = terminal_blade_width / 2.0
        tab_outline = [
            App.Vector(rivet_centre.x - half_attachment,
                       rivet_centre.y - terminal_blade_thickness,
                       lower_board_face_z),
            App.Vector(rivet_centre.x + half_attachment,
                       rivet_centre.y - terminal_blade_thickness,
                       lower_board_face_z),
            App.Vector(rivet_centre.x + half_blade,
                       rivet_centre.y - terminal_blade_thickness,
                       lower_board_face_z - shoulder_length),
            App.Vector(rivet_centre.x + half_blade,
                       rivet_centre.y - terminal_blade_thickness,
                       lower_board_face_z - blade_length + tip_chamfer),
            App.Vector(rivet_centre.x + half_blade - tip_chamfer,
                       rivet_centre.y - terminal_blade_thickness,
                       lower_board_face_z - blade_length),
            App.Vector(rivet_centre.x - half_blade + tip_chamfer,
                       rivet_centre.y - terminal_blade_thickness,
                       lower_board_face_z - blade_length),
            App.Vector(rivet_centre.x - half_blade,
                       rivet_centre.y - terminal_blade_thickness,
                       lower_board_face_z - blade_length + tip_chamfer),
            App.Vector(rivet_centre.x - half_blade,
                       rivet_centre.y - terminal_blade_thickness,
                       lower_board_face_z - shoulder_length),
        ]
        tab_wire = Part.Wire(Part.makePolygon(tab_outline + [tab_outline[0]]).Edges)
        blade = Part.Face(tab_wire).extrude(
            App.Vector(0, terminal_blade_thickness, 0)
        )
        blade = _rotate_shape(
            blade, rivet_centre, App.Vector(1, 0, 0), bend_angle
        )
        blade = _rotate_shape(
            blade, rivet_centre, App.Vector(0, 0, 1), plan_rotation
        )
        terminal = attachment.fuse(blade)
        if len(terminal.Solids) != 1 or not terminal.isValid():
            raise RuntimeError("Bent male spade tab must resolve to one valid solid")
        terminal = _rotate_shape(
            terminal, carrier_centre, App.Vector(0, 0, 1),
            resolved["combined_rotation_deg"],
        )
        terminal_shapes.append(terminal)
        rivet_shank = Part.makeCylinder(
            rivet_diameter / 2.0, thickness + terminal_blade_thickness,
            App.Vector(rivet_centre.x, rivet_centre.y,
                       lower_board_face_z - terminal_blade_thickness),
            App.Vector(0, 0, 1),
        )
        rivet_head = Part.makeCylinder(
            rivet_head_diameter / 2.0, rivet_head_height,
            App.Vector(rivet_centre.x, rivet_centre.y,
                       centre_z + thickness / 2.0),
            App.Vector(0, 0, 1),
        )
        rivet = rivet_shank.fuse(rivet_head)
        if len(rivet.Solids) != 1 or not rivet.isValid():
            raise RuntimeError("PCB rivet shank and head must form one valid solid")
        rivet = _rotate_shape(
            rivet, carrier_centre, App.Vector(0, 0, 1),
            resolved["combined_rotation_deg"],
        )
        rivet_shapes.append(rivet)
    contacts_obj = doc.getObject("TerminalMetalContacts")
    if contacts_obj is None:
        contacts_obj = doc.addObject("Part::Feature", "TerminalMetalContacts")
    elif contacts_obj.TypeId != "Part::Feature":
        raise TypeError("TerminalMetalContacts exists but is not a Part::Feature")
    contacts_obj.Label = "Two male quick-connect flat spade tabs — 3 mm blade, riveted"
    contacts_obj.Shape = Part.makeCompound(terminal_shapes)
    if parent is not None and contacts_obj not in parent.Group:
        parent.addObject(contacts_obj)
    if "placement" in context:
        contacts_obj.Placement = context["placement"]

    rivets_obj = doc.getObject("TerminalAttachmentRivets")
    if rivets_obj is None:
        rivets_obj = doc.addObject("Part::Feature", "TerminalAttachmentRivets")
    elif rivets_obj.TypeId != "Part::Feature":
        raise TypeError("TerminalAttachmentRivets exists but is not a Part::Feature")
    rivets_obj.Label = "Two PCB terminal attachment rivets — provisional shank and head"
    rivets_obj.Shape = Part.makeCompound(rivet_shapes)
    if parent is not None and rivets_obj not in parent.Group:
        parent.addObject(rivets_obj)
    if "placement" in context:
        rivets_obj.Placement = context["placement"]
    _set = {
        "ComponentID": "terminal_rivets",
        "EvidenceStatus": "Two riveted terminal attachments observed in fostex_ft17h-terminals.jpg; 1.6 mm shank and 2.4 x 0.3 mm head dimensions are provisional visualisation values.",
    }
    for key, value in _set.items():
        if key not in rivets_obj.PropertiesList:
            rivets_obj.addProperty("App::PropertyString", key, "Evidence")
        setattr(rivets_obj, key, str(value))

    screw_ref = doc.getObject("TerminalCarrierRetainingScrewReference")
    if screw_ref is None:
        screw_ref = doc.addObject("Part::Feature", "TerminalCarrierRetainingScrewReference")
    elif screw_ref.TypeId != "Part::Feature":
        raise TypeError("TerminalCarrierRetainingScrewReference exists but is not a Part::Feature")
    screw_ref.Label = "PCB retaining screw centre — reference only"
    screw_position = App.Vector(centre_x, centre_y, centre_z + thickness / 2.0)
    screw_position = App.Rotation(
        App.Vector(0, 0, 1), resolved["carrier_rotation_deg"]
    ).multVec(screw_position - carrier_centre) + carrier_centre
    screw_ref.Shape = Part.Vertex(screw_position)
    if parent is not None and screw_ref not in parent.Group:
        parent.addObject(screw_ref)
    if "placement" in context:
        screw_ref.Placement = context["placement"]
    if "EvidenceStatus" not in screw_ref.PropertiesList:
        screw_ref.addProperty("App::PropertyString", "EvidenceStatus", "Evidence")
    screw_ref.EvidenceStatus = "Retaining screw observed in fostex_ft17h-terminals.jpg; position is a provisional carrier-centre reference and screw identity/size remain unresolved."

    terminal_properties = {
        "ComponentID": "terminal_contacts",
        "EvidenceStatus": "Terminal topology informed by Library image fostex_ft17h-terminals.jpg; terminal positions also observed in the side elevation of Library image fostex_FT17H.png. User-confirmed 3 mm spade width, 4 mm PCB attachment width, 45 degree side bend and 35 degree top splay.",
        "CarrierRelationship": "Each 4 mm attachment land is riveted at X = +/- %.3f mm relative to the carrier centre; blade width %.3f mm and vertical projection %.3f mm." % (terminal_half_spacing, terminal_blade_width, terminal_blade_projection),
        "Orientation": "Side bend %.3f degrees; top splay %.3f degrees from the radial line through each rivet centre, applied symmetrically outward." % (bend_angle, splay_angle),
        "DepthPlacementStatus": "Y offset %.3f mm from carrier mid-depth remains a projection-only assumption because the side elevation does not resolve terminal depth." % terminal_depth_offset,
        "GeometryBoundary": "Two male flat quick-connect spade-tab solids with a 4 mm riveted land, tapered shoulder, constant-width 3 mm blade and clipped nose; two separate rivets have explicit provisional shanks and low-profile heads. Stamped radii, metal gauge, exact head profile and mating receptacle fit remain unresolved.",
        "TerminalType": "Male flat spade quick-connect tab; 3 mm blade width is user-confirmed. Tapered shoulder and clipped nose are explicit editable geometry; their lengths, 0.5 mm sheet gauge and rivet-head dimensions remain provisional.",
        "CarrierOrientation": "Local PCB/tab orientation %.3f° plus shared case azimuth %.3f° = %.3f° total; case opening, PCB, tabs, rivets and retaining-screw reference remain registered." % (resolved["carrier_rotation_deg"], resolved["case_azimuth_deg"], resolved["combined_rotation_deg"]),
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
        "MechanicalRelationship": "Board face is parallel to the motor-front XY plane with normal +Z. Its centre and in-plane orientation are transformed by the same case-owned azimuth as the opening; its local entry edge remains registered to the opening and the board extends inward from the case wall. Its local width is derived from opening width. This PCB builder does not infer or change the motor's axial placement.",
        "ElectricalRelationship": "Two bent/splayed 3 mm spade terminals are separate from the carrier and riveted through 4 mm attachment lands; a separate PCB retaining-screw centre reference is provided. Copper pads, solder joints, contact metallurgy and voice-coil lead routing remain unresolved.",
        "ModelBoundary": "This object is the carrier plate only. Two bent terminal solids, two rivet solids and a retaining-screw centre reference are returned separately; no copper pads, solder joints, conductor routing or exact PCB laminate specification is inferred.",
        "BoardPlane": "XY (parallel to motor-front datum)",
        "BoardNormal": "+Z",
        "BoardCentreLocal": "(%.3f, %.3f, %.3f) mm" % (centre_x, centre_y, centre_z),
        "BoardEntryEdgeLocalY": "%.3f mm (pre-rotation local datum)" % entry_edge_y,
        "BoardAzimuthDeg": "%.3f" % resolved["case_azimuth_deg"],
        "BoardOutlineLocal": "%.3f x %.3f mm (X width x Y depth), %.3f mm external corner radius, central %.3f x %.3f mm terminal-edge relief" % (width, depth, resolved["board_corner_radius"], resolved["board_edge_notch_width"], resolved["board_edge_notch_depth"]),
        "Parameter_board_corner_radius_Value": resolved["board_corner_radius"],
        "Parameter_board_corner_radius_Unit": "mm",
        "Parameter_board_corner_radius_Status": "preliminary",
        "Parameter_board_corner_radius_Provenance": DEFAULT_PARAMETERS["board_corner_radius"]["provenance"],
        "Parameter_carrier_rotation_deg_Value": resolved["carrier_rotation_deg"],
        "Parameter_carrier_rotation_deg_Unit": "deg",
        "Parameter_carrier_rotation_deg_Status": "user_confirmed",
        "Parameter_carrier_rotation_deg_Provenance": DEFAULT_PARAMETERS["carrier_rotation_deg"]["provenance"],
        "BoardOutlineStatus": "Rounded carrier perimeter with a central terminal-edge relief is a provisional visual reconstruction from the low-resolution terminal photograph; outline radius, relief size and depth are not dimensionally calibrated.",
        "CarrierOrientation": "%.3f degree in-plane rotation about the carrier centre; user-directed so the tabs point outward." % resolved["carrier_rotation_deg"],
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
        "PairedCaseOpeningStatus": "Width and height user-confirmed; centreline 22 mm from rear datum user-confirmed; 90° azimuth from former -Y to +X wall user-directed and shared with PCB.",
        "BoardOutlineStatus": "Rounded perimeter with central terminal-edge relief is a provisional visual reconstruction from the low-resolution terminal photograph; X width is derived from the case opening while Y depth, Z thickness, relief size and corner radii remain provisional.",
        "TerminalPositionEvidence": "Two terminal positions are observed in Library image fostex_FT17H.png; terminal/carrier topology and the retaining screw are additionally visible in Library image fostex_ft17h-terminals.jpg. User-confirmed width and angular constraints are parameterised separately from provisional rivet dimensions.",
        "CentreAlignmentStatus": "Board entry edge and case-owned opening are registered after the same 90° azimuth transform; board width/depth axes rotate together. Opening dimensions and rear-datum measurement are unchanged.",
    }
    for name, value in properties.items():
        if name not in obj.PropertiesList:
            obj.addProperty("App::PropertyString", name, "Evidence")
        setattr(obj, name, str(value))

    doc.recompute()
    return {
        "component_id": COMPONENT_ID,
        "objects": {"terminal_pcb": obj, "terminal_contacts": contacts_obj,
                    "terminal_rivets": rivets_obj,
                    "retaining_screw_reference": screw_ref},
        "interfaces": ("front_case_terminal_cutout",
                       "voice_coil_lead_terminal_route"),
        "references": {
            "opening": opening,
            "board_width": width,
            "board_depth": depth,
            "board_thickness": thickness,
            "board_corner_radius": resolved["board_corner_radius"],
            "board_edge_notch_width": resolved["board_edge_notch_width"],
            "board_edge_notch_depth": resolved["board_edge_notch_depth"],
            "board_notch_corner_radius": resolved["board_notch_corner_radius"],
            "board_outline_points": resolved["board_outline_points"],
            "carrier_rotation_deg": resolved["carrier_rotation_deg"],
            "case_azimuth_deg": resolved["case_azimuth_deg"],
            "combined_rotation_deg": resolved["combined_rotation_deg"],
            "board_centre": resolved["board_centre"],
            "board_entry_edge_y": resolved["board_entry_edge_y"],
            "edge_clearance": resolved["edge_clearance"],
            "terminal_count": resolved["terminal_count"],
            "terminal_pair_half_spacing": terminal_half_spacing,
            "terminal_blade_width": terminal_blade_width,
            "terminal_attachment_width": attachment_width,
            "terminal_bend_angle": bend_angle,
            "terminal_top_splay_angle": splay_angle,
            "terminal_rivet_diameter": rivet_diameter,
            "terminal_attachment_length": attachment_length,
            "terminal_shoulder_length": shoulder_length,
            "terminal_tip_chamfer": tip_chamfer,
            "terminal_rivet_head_diameter": rivet_head_diameter,
            "terminal_rivet_head_height": rivet_head_height,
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
            "board_corner_radius": resolved["board_corner_radius"],
            "carrier_rotation_deg": resolved["carrier_rotation_deg"],
            "edge_clearance": resolved["edge_clearance"],
            "terminal_count": resolved["terminal_count"],
            "terminal_pair_half_spacing": terminal_half_spacing,
            "terminal_blade_width": terminal_blade_width,
            "terminal_attachment_width": attachment_width,
            "terminal_bend_angle": bend_angle,
            "terminal_top_splay_angle": splay_angle,
            "terminal_rivet_diameter": rivet_diameter,
            "terminal_attachment_length": attachment_length,
            "terminal_blade_projection": terminal_blade_projection,
            "terminal_blade_thickness": terminal_blade_thickness,
            "terminal_depth_offset": terminal_depth_offset,
        },
    }
