"""Stable component identities for the FT17H assembly.

Geometry state is independent of parameter evidence status. A constructed
component may contain preliminary parameters. This registry records identity,
ownership and geometry state; it does not define dimensions.
"""
from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass(frozen=True)
class ComponentSpec:
    component_id: str
    label: str
    builder: Optional[str]
    parent_id: Optional[str] = None
    geometry_state: str = "not_modelled"
    notes: str = ""


COMPONENTS: Tuple[ComponentSpec, ...] = (
    ComponentSpec("mounting_flange", "Mounting flange", None,
                  geometry_state="constructed"),
    ComponentSpec("aluminium_cover", "Aluminium cover", None,
                  geometry_state="constructed"),
    ComponentSpec("horn_passage", "Horn passage", None,
                  geometry_state="constructed_approximation",
                  notes="First-pass profile hypothesis; retain revisable parameters."),
    ComponentSpec("front_case", "Front case", None,
                  geometry_state="constructed",
                  notes="Outer case exists; wall-thickness parameter is preliminary."),
    ComponentSpec("rear_housing", "Rear housing", None,
                  geometry_state="constructed_placeholder"),
    ComponentSpec("phase_plug", "Phase-plug assembly", None,
                  geometry_state="constructed_approximation"),
    ComponentSpec("phase_plug_bullet", "Phase-plug bullet", None, "phase_plug",
                  geometry_state="constructed_approximation"),
    ComponentSpec("phase_plug_supports", "Phase-plug supports", None, "phase_plug",
                  geometry_state="constructed_approximation"),
    ComponentSpec("phase_plug_carrier", "Phase-plug carrier", None, "phase_plug",
                  geometry_state="constructed_approximation"),
    ComponentSpec("motor_assembly", "Initial motor representation", None,
                  geometry_state="constructed"),
    ComponentSpec("motor_front", "Motor-front and pole-piece interface", None,
                  "motor_assembly", geometry_state="constructed",
                  notes="Includes registration relief."),
    ComponentSpec("motor_rear_envelope", "Motor rear envelope", None,
                  "motor_assembly", geometry_state="constructed_provisional"),
    ComponentSpec("carrier_surround", "Cardboard carrier surround", None,
                  geometry_state="constructed_provisional"),
    ComponentSpec("hidden_screws", "Three hidden screws", None,
                  geometry_state="locations_identified_solids_absent"),
    ComponentSpec("terminal_carrier_pcb", "Terminal carrier PCB", None,
                  geometry_state="not_modelled"),
    ComponentSpec("dome_voice_coil_former", "Dome and voice-coil former", None,
                  geometry_state="not_modelled"),
    ComponentSpec("central_front_features", "Central front-feature references", None,
                  geometry_state="constructed_reference"),
    ComponentSpec("motor_fixing_pattern", "Motor fixing pattern", None,
                  geometry_state="constructed_reference"),
    ComponentSpec("horn_mouth_rim", "Raised horn-mouth rim reference", None,
                  geometry_state="constructed_reference"),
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
