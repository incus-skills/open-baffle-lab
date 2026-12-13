"""Paired front-case and terminal-PCB composition.

The case owns the opening; the PCB is centred on it in the motor-front XY
plane. Both receive the same assembly placement. No terminal or lead geometry
is invented by this composition helper.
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
        },
        "evidence_boundary": (
            "Case opening width, height and rear-datum centreline are user-confirmed and unchanged. "
            "The PCB face is parallel to the motor-front XY plane; its X/Z centre aligns with the "
            "opening and its outer Y entry edge is registered to the lower-wall opening reference plane. "
            "It extends inward +Y. Depth and thickness are provisional construction values; terminals, "
            "pads and lead routing are unmodelled."
        ),
    }
