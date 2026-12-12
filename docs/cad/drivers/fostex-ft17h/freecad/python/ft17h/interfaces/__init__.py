"""Named mechanical/acoustic relationships between FT17H components.

The records describe interface meaning without inventing coordinates,
tolerances, fastener standards or fit dimensions.
"""
from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class InterfaceSpec:
    interface_id: str
    participants: Tuple[str, ...]
    relationship: str
    status: str
    unresolved: Tuple[str, ...] = ()


INTERFACES = (
    InterfaceSpec(
        "flange_cover_mating",
        ("mounting_flange", "aluminium_cover"),
        "Cover seats against the flange's annular shoulder.",
        "partially_defined",
        ("axial stack reconciliation", "contact profile verification"),
    ),
    InterfaceSpec(
        "cover_horn_case_relationship",
        ("aluminium_cover", "front_case", "horn_passage"),
        "Cover, raised horn-mouth region and horn passage remain distinct parts.",
        "provisional",
        ("physical attachment details", "exact acoustic mouth boundary"),
    ),
    InterfaceSpec(
        "phase_plug_support_stack",
        ("horn_passage", "phase_plug_bullet", "phase_plug_supports",
         "phase_plug_carrier", "carrier_surround", "motor_front"),
        "Phase-plug support bears on the carrier surround, clamped at the motor-front locating recess.",
        "user_observed_relationship",
        ("axial stack dimensions", "contact geometry", "support/carrier seating"),
    ),
    InterfaceSpec(
        "motor_hidden_fastener_joint",
        ("front_case", "motor_front", "hidden_screws"),
        "The bare-drive photograph shows three fastener heads on the motor-front plate; the exposed front-case photograph shows three larger apertures on the inner circular region and a separate set of three smaller dark fasteners. Initial centre-relative image-point registration gives the larger-aperture set a better three-point shape fit than the smaller-dark-fastener set, but the best normalized RMS residual is about 0.108 of the pattern RMS radius and the estimated angular gaps differ. This is a candidate correspondence only; one-to-one identity, camera distortion and physical joint function remain unverified.",
        "visual_correspondence_candidate_geometry_unverified",
        ("common angular datum and centre registration", "which visible heads/apertures form the joint", "fastener direction and retention role", "hole diameter/depth and counterbore/seat geometry", "thread/engagement", "axial seating/contact surfaces"),
    ),
    InterfaceSpec(
        "flange_mounting_fasteners",
        ("mounting_flange",),
        "Four flange mounting holes are a separate fastening pattern from the three hidden motor screws.",
        "geometry_present_fastener_definition_to_verify",
        ("counterbore and fastener definition"),
    ),
    InterfaceSpec(
        "coil_lead_terminal_route",
        ("motor_front", "terminal_carrier_pcb", "front_case"),
        "Non-annular reliefs route coil leads to the PCB, which seats at and extends through the case slot.",
        "user_observed_relationship",
        ("terminal details", "lead route", "slot seating and orientation"),
    ),
    InterfaceSpec(
        "front_case_terminal_cutout",
        ("front_case", "terminal_carrier_pcb"),
        "The front case owns the 29.6 x 5.3 mm opening; the PCB carrier outline is derived from that opening using an explicit edge-clearance parameter and shares the case placement.",
        "user_confirmed_opening_preliminary_board_fit",
        ("PCB edge clearance", "PCB laminate thickness", "board seating depth", "terminal geometry"),
    ),
    InterfaceSpec(
        "voice_coil_magnetic_gap_fit",
        ("voice_coil", "motor_front"),
        "A is the central voice-coil magnetic gap. B is the next concentric feature: the dome/voice-coil-carrier locating relief, provisionally 1 mm deep. C and D are two separate wire-relief features at the floor of B, each provisionally 0.5 mm deep and intersecting the lower circumference of B. The former and winding envelopes fit concentrically within A; B/C/D form the carrier and lead-routing interface.",
        "preliminary_parameterized_fit",
        ("former ID/OD", "winding radial build", "pole-piece OD", "gap outer ID",
         "inner/outer radial clearance", "concentricity allowance", "axial registration"),
    ),
    InterfaceSpec(
        "front_rear_case_joint",
        ("front_case", "rear_housing"),
        "Front case and rear housing form the external case assembly.",
        "provisional",
        ("joint geometry", "retention method", "internal chamber boundary"),
    ),
)


def validate_interfaces(interfaces=INTERFACES, component_ids=None) -> None:
    """Validate unique interface IDs and, when supplied, participant identities."""
    ids = [item.interface_id for item in interfaces]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate FT17H interface ID")
    if component_ids is not None:
        known = set(component_ids)
        for interface in interfaces:
            missing = set(interface.participants) - known
            if missing:
                raise ValueError(
                    "Unknown participants in %s: %s" %
                    (interface.interface_id, ", ".join(sorted(missing)))
                )
