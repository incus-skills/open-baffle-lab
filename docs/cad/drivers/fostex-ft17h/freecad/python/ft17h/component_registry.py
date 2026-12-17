"""Stable component identities and builder ownership for the FT17H assembly.

Geometry state is independent of parameter evidence status. The top-level
component IDs correspond to independently callable construction builders.
Nested IDs preserve independently identifiable solids and interfaces inside
a builder. This registry does not define dimensions or replace construction
macros as the source of truth.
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
    # Independently callable component builders.
    ComponentSpec("mounting_flange", "Mounting flange",
                  "build_ft17h_mounting_flange_component.FCMacro",
                  geometry_state="constructed"),
    ComponentSpec("aluminium_cover", "Aluminium cover",
                  "build_ft17h_aluminium_cover_component.FCMacro",
                  geometry_state="constructed"),
    ComponentSpec("front_case", "Front case and horn",
                  "build_ft17h_front_case_component.FCMacro",
                  geometry_state="constructed",
                  notes="Includes horn passage and terminal opening; wall thickness remains preliminary."),
    ComponentSpec("rear_housing", "Rear housing",
                  "build_ft17h_rear_housing_component.FCMacro",
                  geometry_state="constructed_placeholder"),
    ComponentSpec("phase_plug", "Phase-plug assembly",
                  "build_ft17h_phase_plug_component.FCMacro",
                  geometry_state="constructed_approximation"),
    ComponentSpec("motor", "Motor and pole piece",
                  "build_ft17h_motor_component.FCMacro",
                  geometry_state="constructed_preliminary",
                  notes="Separate motor-front, land, pole-piece and gap-boundary references; rear stack and axial section remain provisional."),
    ComponentSpec("carrier_surround", "Carrier surround",
                  "build_carrier_surround.FCMacro",
                  geometry_state="constructed_provisional"),
    ComponentSpec("voice_coil", "Dome and voice-coil former",
                  "build_ft17h_voice_coil_component.FCMacro",
                  geometry_state="constructed_preliminary",
                  notes="Separate former, dome shell and winding-clearance envelope; all dimensions preliminary."),
    ComponentSpec("terminal_pcb", "Terminal carrier PCB",
                  "build_ft17h_terminal_pcb_component.FCMacro",
                  geometry_state="constructed_preliminary",
                  notes="Carrier plate derives its outline from the front-case-owned opening; terminals and lead routing remain unmodelled."),
    ComponentSpec("fasteners", "Hidden fasteners",
                  "build_fasteners.FCMacro",
                  geometry_state="constructed_provisional",
                  notes="Owns three separate provisional Phillips crosshead candidate solids; MotorFrontPlate owns matching clearance bores and counterbored seats. Exact catalogue identity and substrate thread engagement remain unresolved."),

    # Stable nested identities: separate outputs/references within builders.
    ComponentSpec("horn_passage", "Horn passage", None, "front_case",
                  geometry_state="constructed_approximation"),
    ComponentSpec("phase_plug_bullet", "Phase-plug bullet", None, "phase_plug",
                  geometry_state="constructed_approximation"),
    ComponentSpec("phase_plug_supports", "Phase-plug supports", None, "phase_plug",
                  geometry_state="constructed_approximation"),
    ComponentSpec("phase_plug_carrier", "Phase-plug carrier", None, "phase_plug",
                  geometry_state="constructed_approximation"),
    ComponentSpec("motor_front", "Motor front and pole-piece interface", None,
                  "motor", geometry_state="constructed_preliminary",
                  notes="Includes registration relief."),
    ComponentSpec("motor_rear_envelope", "Motor rear envelope", None,
                  "motor", geometry_state="constructed_provisional"),
    ComponentSpec("motor_fixing_pattern", "Motor fixing pattern", None,
                  "motor", geometry_state="constructed_reference"),
    ComponentSpec("hidden_screws", "Three hidden screw locations/solids", None,
                  "fasteners", geometry_state="constructed_provisional_solids"),
    ComponentSpec("terminal_carrier_pcb", "Terminal PCB interface identity", None,
                  "terminal_pcb", geometry_state="constructed_preliminary"),
    ComponentSpec("dome_voice_coil_former", "Dome and voice-coil former identity", None,
                  "voice_coil", geometry_state="constructed_preliminary"),
    ComponentSpec("voice_coil_dome", "Voice-coil dome", None, "voice_coil",
                  geometry_state="constructed_preliminary",
                  notes="Separate dome shell output; convex face projects hornward (-Z)."),
    ComponentSpec("voice_coil_former", "Voice-coil former", None, "voice_coil",
                  geometry_state="constructed_preliminary",
                  notes="Separate hollow former output; extends motorward (+Z)."),
    ComponentSpec("central_front_features", "Central front-feature references", None,
                  "front_case", geometry_state="constructed_reference"),
    ComponentSpec("horn_mouth_rim", "Horn-mouth rim reference", None,
                  "front_case", geometry_state="constructed_reference"),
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
