"""Presentation-only exploded-view definitions for the FT17H assembly.

The data model is independent of FreeCAD's native Assembly workbench API.
Offsets are display displacements, not physical dimensions or assembly
placements. Native FreeCAD adapters will be added only after live 1.1.3 API
inspection and execution.
"""

from dataclasses import dataclass
from typing import Dict, Optional, Tuple

from .component_registry import COMPONENTS
from .placements import Vector3, sum_translations


@dataclass(frozen=True)
class ExplodedStep:
    step_id: str
    component_ids: Tuple[str, ...]
    translation_mm: Vector3
    rationale: str = ""


@dataclass(frozen=True)
class ExplodedView:
    view_id: str
    label: str
    steps: Tuple[ExplodedStep, ...]
    detail_level: str
    status: str = "planned"
    notes: str = ""


# The first two views are named now; offsets and movement sequence are
# intentionally unset until assembled placements and component identities are
# checked in the live FreeCAD document.
EXPLODED_VIEWS: Tuple[ExplodedView, ...] = (
    ExplodedView(
        "complete_driver",
        "FT17H complete driver — exploded",
        (),
        "assembly",
        notes="Primary view: all major components and interfaces.",
    ),
    ExplodedView(
        "motor_phase_plug_detail",
        "FT17H motor and phase-plug detail — exploded",
        (),
        "subassembly",
        notes="Detailed view: motor-front clamp stack, carrier surround, "
              "phase-plug bullet, supports and carrier.",
    ),
)


def validate_exploded_view(view: ExplodedView,
                           component_ids=None) -> None:
    known = set(component_ids or
                (item.component_id for item in COMPONENTS))
    step_ids = [step.step_id for step in view.steps]
    if len(step_ids) != len(set(step_ids)):
        raise ValueError("Duplicate step ID in exploded view %s" % view.view_id)
    for step in view.steps:
        if not step.component_ids:
            raise ValueError("Exploded step %s has no component IDs" % step.step_id)
        missing = set(step.component_ids) - known
        if missing:
            raise ValueError(
                "Unknown components in step %s: %s" %
                (step.step_id, ", ".join(sorted(missing)))
            )


def component_explosion_offsets(view: ExplodedView) -> Dict[str, Vector3]:
    """Accumulate ordered presentation translations for each component."""
    validate_exploded_view(view)
    contributions = {}
    for step in view.steps:
        for component_id in step.component_ids:
            contributions.setdefault(component_id, []).append(step.translation_mm)
    return {
        component_id: sum_translations(translations)
        for component_id, translations in contributions.items()
    }


for _view in EXPLODED_VIEWS:
    validate_exploded_view(_view)
