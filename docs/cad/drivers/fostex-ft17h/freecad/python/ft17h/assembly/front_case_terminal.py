"""Paired front-case and terminal-PCB composition.

The case owns the opening; the PCB is centred on it in the motor-front XY
plane. Both receive the same assembly placement. The PCB builder returns two bent and splayed spade terminals, rivet solids and
a separate retaining-screw centre reference. This helper composes those
builder-owned objects with the carrier without duplicating their geometry.
"""
from ft17h.components import front_case as front_case_builder
from ft17h.components import terminal_pcb as terminal_pcb_builder


def build(doc, front_case_parameters=None, terminal_pcb_parameters=None,
          context=None):
    context = context or {}
    parent = context.get("parent")
    placements = context.get("placements") or {}
    case_context = {"parent": parent}
    if "front_case" in placements:
        case_context["placements"] = {"front_case": placements["front_case"]}
    if "horn_passage" in placements:
        case_context.setdefault("placements", {})["horn_passage"] = placements["horn_passage"]

    case_handle = front_case_builder.build(
        doc, parameters=front_case_parameters or {}, context=case_context
    )
    case_placement = case_handle["objects"]["front_case"].Placement
    pcb_handle = terminal_pcb_builder.build(
        doc,
        parameters=terminal_pcb_parameters or {},
        case_parameters=front_case_parameters or {},
        context={"parent": parent, "placement": case_placement},
    )
    doc.recompute()
    return {
        "components": {"front_case": case_handle, "terminal_pcb": pcb_handle},
        "interfaces": ("front_case_terminal_cutout",
                       "voice_coil_lead_terminal_route"),
        "placements": {
            "front_case": case_placement,
            "terminal_pcb": pcb_handle["objects"]["terminal_pcb"].Placement,
            "terminal_contacts": pcb_handle["objects"]["terminal_contacts"].Placement,
            "terminal_rivets": pcb_handle["objects"]["terminal_rivets"].Placement,
            "retaining_screw_reference": pcb_handle["objects"]["retaining_screw_reference"].Placement,
        },
        "references": {
            "terminal_cutout": pcb_handle["references"]["opening"],
            "pcb_outline": {
                "width": pcb_handle["references"]["board_width"],
                "depth": pcb_handle["references"]["board_depth"],
                "thickness": pcb_handle["references"]["board_thickness"],
                "entry_edge_y": pcb_handle["references"]["board_entry_edge_y"],
                "centre": pcb_handle["references"]["board_centre"],
            },
            "terminal_positions": {
                "count": pcb_handle["references"]["terminal_count"],
                "pair_half_spacing": pcb_handle["references"]["terminal_pair_half_spacing"],
                "blade_width": pcb_handle["references"]["terminal_blade_width"],
                "attachment_width": pcb_handle["references"]["terminal_attachment_width"],
                "side_bend_angle": pcb_handle["references"]["terminal_bend_angle"],
                "top_splay_angle": pcb_handle["references"]["terminal_top_splay_angle"],
                "rivet_diameter": pcb_handle["references"]["terminal_rivet_diameter"],
                "blade_projection": pcb_handle["references"]["terminal_blade_projection"],
                "blade_thickness": pcb_handle["references"]["terminal_blade_thickness"],
                "depth_offset": pcb_handle["references"]["terminal_depth_offset"],
            },
        },
        "evidence_boundary": (
            "Case opening width, height and rear-datum centreline are user-confirmed and unchanged. "
            "The PCB face is parallel to the motor-front XY plane; its X/Z centre aligns with the "
            "opening and its outer Y entry edge is registered to the lower-wall opening reference plane. "
            "The PCB outline remains a preliminary rectangular construction based on the case opening. "
            "Two terminal positions are also shown in the side elevation of fostex_FT17H.png. Two "
            "riveted 3 mm spade terminals are separate solids: the 4 mm attachment land, 45 degree "
            "side bend and 35 degree top splay from each rivet-centred radial line are user-confirmed. "
            "Rivet diameter and attachment-land length remain provisional. A separate retaining-screw "
            "centre reference is observed in fostex_ft17h-terminals.jpg; screw identity and size remain "
            "unresolved. The side-elevation Y mid-depth remains a projection assumption. Exact stamped "
            "radii, pads, solder joints and lead routing remain unresolved."
        ),
    }
