"""Stable component identities for the FT17H assembly.

This registry records component identity and intended ownership only. It does
not define geometry, dimensions, FreeCAD object types or evidence upgrades.
"""

from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass(frozen=True)
class ComponentSpec:
    component_id: str
    label: str
    builder: Optional[str]
    parent_id: Optional[str] = None
    status: str = "planned"
    notes: str = ""


COMPONENTS: Tuple[ComponentSpec, ...] = (
    ComponentSpec("mounting_flange", "Mounting flange", None, status="integrated_macro"),
    ComponentSpec("aluminium_cover", "Aluminium cover", None, status="integrated_macro"),
    ComponentSpec("horn_passage", "Horn passage", None, status="integrated_macro",
                  notes="Tractrix is a first-pass profile hypothesis."),
    ComponentSpec("front_case", "Front case", None, status="integrated_macro"),
    ComponentSpec("rear_housing", "Rear housing", None, status="integrated_macro"),
    ComponentSpec("phase_plug", "Phase-plug assembly", None, status="planned"),
    ComponentSpec("phase_plug_bullet", "Phase-plug bullet", None, "phase_plug",
                  status="integrated_macro"),
    ComponentSpec("phase_plug_supports", "Phase-plug supports", None, "phase_plug",
                  status="integrated_macro"),
    ComponentSpec("phase_plug_carrier", "Phase-plug carrier", None, "phase_plug",
                  status="integrated_macro"),
    ComponentSpec("motor_assembly", "Initial motor representation", None, status="planned"),
    ComponentSpec("motor_front", "Motor-front interface", None, "motor_assembly",
                  status="integrated_macro"),
    ComponentSpec("motor_rear_envelope", "Motor rear envelope", None, "motor_assembly",
                  status="integrated_macro"),
    ComponentSpec("carrier_surround", "Cardboard carrier surround", None,
                  status="integrated_macro"),
    ComponentSpec("terminal_board", "Terminal board", None, status="integrated_macro"),
    ComponentSpec("central_front_features", "Central front-feature references", None,
                  status="integrated_macro"),
    ComponentSpec("motor_fixing_pattern", "Motor fixing pattern", None,
                  status="integrated_macro"),
    ComponentSpec("horn_mouth_rim", "Raised horn-mouth rim reference", None,
                  status="integrated_macro"),
)


def get_component(component_id: str) -> ComponentSpec:
    """Return one component specification by stable ID."""
    for component in COMPONENTS:
        if component.component_id == component_id:
            return component
    raise KeyError("Unknown FT17H component ID: %s" % component_id)


def validate_registry(components=COMPONENTS) -> None:
    """Raise ValueError for duplicate IDs or missing parent references."""
    ids = [item.component_id for item in components]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate FT17H component ID")
    known = set(ids)
    for item in components:
        if item.parent_id is not None and item.parent_id not in known:
            raise ValueError(
                "Unknown parent %s for component %s" %
                (item.parent_id, item.component_id)
            )


validate_registry()
