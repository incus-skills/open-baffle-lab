"""Named mechanical/acoustic relationships between FT17H components.

The records intentionally describe interface meaning without inventing
coordinates, tolerances, fastener standards or fit dimensions.
"""

from dataclasses import dataclass
from typing import Optional, Tuple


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
        "Phase-plug support bears on the carrier surround, which is clamped at the motor-front locating recess.",
        "user_observed_relationship",
        ("axial stack dimensions", "contact geometry", "support/carrier seating"),
    ),
    InterfaceSpec(
        "motor_fixing_joint",
        ("front_case", "motor_front"),
        "Three fixing locations connect the drive/motor-front assembly to the front case.",
        "image_registered_provisional",
        ("fastener identity", "bore/thread specification", "engagement"),
    ),
    InterfaceSpec(
        "coil_lead_terminal_route",
        ("motor_front", "terminal_board", "front_case"),
        "Non-annular local reliefs provide a route from coil leads to the separate terminal board.",
        "user_observed_relationship",
        ("relief count and dimensions", "board thickness", "cutout face/orientation"),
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
