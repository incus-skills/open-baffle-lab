"""Exploded-view definitions and reversible FreeCAD presentation adapter.

Offsets are presentation displacements in the assembly coordinate frame. They
are not physical dimensions, clearances, tolerances or disassembly evidence.
The adapter uses ordinary document-object placements; it does not depend on
FreeCAD's native Assembly workbench or modify component geometry.
"""

from dataclasses import dataclass
from typing import Dict, Tuple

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


# The translations below are deliberately illustrative display offsets.
# Their magnitudes and directions are not inferred physical extraction paths.
EXPLODED_VIEWS: Tuple[ExplodedView, ...] = (
    ExplodedView(
        "complete_driver",
        "FT17H complete driver — exploded",
        (
            ExplodedStep("cover", ("aluminium_cover",), (0.0, 0.0, -10.0),
                         "Separate the cover from the flange for visibility."),
            ExplodedStep("hidden_screws", ("hidden_screws",), (0.0, 0.0, 18.0),
                         "Pull the three rear-facing Phillips heads 6 mm rearward beyond the motor body; shanks point forward (-Z) toward the horn/front-case stack."),
            ExplodedStep("rear_housing", ("rear_housing",), (0.0, 0.0, 14.0),
                         "Expose the rear shell boundary."),
            ExplodedStep("phase_plug", ("phase_plug",), (0.0, 0.0, -12.0),
                         "Move the bullet/support/carrier group together."),
            ExplodedStep("motor", ("motor",), (0.0, 0.0, 12.0),
                         "Expose the motor-front and pole-piece representation."),
            ExplodedStep("surround", ("carrier_surround",), (0.0, 0.0, 18.0),
                         "Separate the cardboard carrier-surround placeholder."),
            ExplodedStep("voice_coil", ("voice_coil",), (0.0, 0.0, 24.0),
                         "Expose former, dome and winding-clearance envelope."),
            ExplodedStep("terminal_pcb", ("terminal_pcb",), (0.0, -10.0, 0.0),
                         "Move the carrier plate outward from the case slot."),
        ),
        "assembly",
        status="provisional_presentation",
        notes=("Illustrative presentation only. The integral front_horn_flange "
               "physical member and front-case shell remain reference bodies; the "
               "removable aluminium cover is separate. Offsets do not represent a "
               "physical removal sequence, service clearance or measured separation."),
    ),
    ExplodedView(
        "motor_phase_plug_detail",
        "FT17H motor and phase-plug detail — exploded",
        (
            # User-defined horn-to-motor detail order: connected phase-plug
            # bullet/support/ring group, cardboard dome/voice-coil carrier,
            # dome, voice coil, motor face, then its rear-entry screw heads.
            # The screw shanks project forward (-Z); the heads pull rearward.
            # Offsets expose retention interfaces and do not imply literal
            # removal travel.
            ExplodedStep("phase_plug_ring", ("phase_plug",), (0.0, 0.0, -18.0),
                         "Move the connected bullet, three supports and forward annular phase-plug ring together."),
            ExplodedStep("cardboard_dome_voice_coil_carrier", ("carrier_surround",), (0.0, 0.0, -10.0),
                         "Show the cardboard dome/voice-coil carrier immediately behind the phase-plug ring in the user-defined stack."),
            ExplodedStep("dome", ("voice_coil_dome",), (0.0, 0.0, -2.0),
                         "Show the dome after the cardboard carrier; its cap faces hornward and its skirt meets the carrier datum."),
            ExplodedStep("voice_coil", ("voice_coil_former",), (0.0, 0.0, 8.0),
                         "Show the former and winding-clearance envelope extending rearwards into the magnetic gap."),
            ExplodedStep("motor_front_plate", ("motor_front",), (0.0, 0.0, 18.0),
                         "Show the motor face after the voice coil; the screw heads seat on its rear-facing side."),
            ExplodedStep("motor_front_screws", ("hidden_screws",), (0.0, 0.0, 24.0),
                         "Show the three rear-facing Phillips heads pulled 6 mm behind the motor face; shanks project forward (-Z) through the motor face toward the horn."),
            ExplodedStep("terminal_pcb", ("terminal_carrier_pcb",), (0.0, -12.0, 0.0),
                         "Show the terminal carrier plate outside the case opening."),
        ),
        "subassembly",
        status="provisional_presentation",
        notes=("The detailed display follows the user's horn-to-motor stack/retention order: "
               "phase-plug ring, cardboard dome/voice-coil carrier, dome, voice coil, "
               "motor face and its rear-entry screws (heads behind the face, shanks projecting forward). "
               "The integral front_horn_flange remains the fixed reference physical member. "
               "Offsets intentionally separate nested interfaces for inspection; they do not "
               "alter assembled contact/placement or represent measured removal travel."),
    ),
)

_VIEW_BY_ID = {view.view_id: view for view in EXPLODED_VIEWS}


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
        if len(step.component_ids) != len(set(step.component_ids)):
            raise ValueError("Duplicate component ID in exploded step %s" % step.step_id)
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


def get_exploded_view(view_id: str) -> ExplodedView:
    try:
        return _VIEW_BY_ID[view_id]
    except KeyError:
        raise KeyError("Unknown FT17H exploded view: %s" % view_id)


def _unique_presentation_objects(handle):
    """Return builder-owned presentation objects once, keyed by object name."""
    objects = {}
    for component_id, members in handle.get("presentation_objects", {}).items():
        for obj in members:
            if obj is None or not hasattr(obj, "Placement"):
                raise TypeError(
                    "Presentation member %s contains an object without Placement" %
                    component_id
                )
            objects[obj.Name] = obj
    if not objects:
        raise ValueError("Assembly handle has no presentation objects")
    return objects


def _has_property(obj, name):
    return name in getattr(obj, "PropertiesList", ())


def _ensure_placement_property(obj):
    name = "FT17H_AssembledPlacement"
    if not _has_property(obj, name):
        obj.addProperty("App::PropertyPlacement", name, "FT17H Presentation",
                        "Canonical assembled placement used to restore this presentation")
    return name


def capture_assembled_placements(handle):
    """Persist the current assembled placements on each mapped document object.

    Call after the assembly builder has recomputed and before applying a view.
    This intentionally refreshes prior snapshots after a component rebuild.
    """
    objects = _unique_presentation_objects(handle)
    for obj in objects.values():
        name = _ensure_placement_property(obj)
        setattr(obj, name, obj.Placement)
    parent = handle["parent"]
    if not _has_property(parent, "FT17H_ExplodedViewID"):
        parent.addProperty("App::PropertyString", "FT17H_ExplodedViewID",
                           "FT17H Presentation",
                           "Currently applied presentation; empty means assembled")
    parent.FT17H_ExplodedViewID = ""
    return tuple(sorted(objects))


def restore_assembled_placements(handle):
    """Restore mapped objects to their persisted assembled placements."""
    objects = _unique_presentation_objects(handle)
    restored = []
    for obj in objects.values():
        name = "FT17H_AssembledPlacement"
        if _has_property(obj, name):
            obj.Placement = getattr(obj, name)
            restored.append(obj.Name)
    parent = handle["parent"]
    if _has_property(parent, "FT17H_ExplodedViewID"):
        parent.FT17H_ExplodedViewID = ""
    return tuple(sorted(restored))


def restore_document_presentation(doc):
    """Restore an exploded document after reopening, without builder handles."""
    restored = []
    for obj in doc.Objects:
        if _has_property(obj, "FT17H_AssembledPlacement") and hasattr(obj, "Placement"):
            obj.Placement = obj.FT17H_AssembledPlacement
            restored.append(obj.Name)
        if obj.Name == "FT17H_DriverAssembly" and _has_property(
                obj, "FT17H_ExplodedViewID"):
            obj.FT17H_ExplodedViewID = ""
    doc.recompute()
    return tuple(sorted(restored))


def apply_exploded_view(doc, handle, view_id):
    """Apply a named presentation while retaining a persistent restore path."""
    import FreeCAD as App

    view = get_exploded_view(view_id) if isinstance(view_id, str) else view_id
    validate_exploded_view(view)
    objects = _unique_presentation_objects(handle)
    mapping = handle["presentation_objects"]
    offsets = component_explosion_offsets(view)
    missing = set(offsets) - set(mapping)
    if missing:
        raise ValueError("No document objects mapped for exploded components: %s" %
                         ", ".join(sorted(missing)))

    # A view switch always starts from the saved assembled state, never from
    # the displacement left by the previous view.
    restore_assembled_placements(handle)
    for obj in objects.values():
        if not _has_property(obj, "FT17H_AssembledPlacement"):
            name = _ensure_placement_property(obj)
            setattr(obj, name, obj.Placement)

    for component_id, translation_mm in offsets.items():
        dx, dy, dz = translation_mm
        translation = App.Placement(
            App.Vector(dx, dy, dz), App.Rotation()
        )
        for obj in mapping[component_id]:
            assembled = obj.FT17H_AssembledPlacement
            obj.Placement = translation.multiply(assembled)

    parent = handle["parent"]
    if not _has_property(parent, "FT17H_ExplodedViewID"):
        parent.addProperty("App::PropertyString", "FT17H_ExplodedViewID",
                           "FT17H Presentation",
                           "Currently applied presentation; empty means assembled")
    parent.FT17H_ExplodedViewID = view.view_id
    doc.recompute()
    return {
        "view_id": view.view_id,
        "component_offsets": offsets,
        "moved_object_names": tuple(sorted(
            obj.Name for component_id in offsets
            for obj in mapping[component_id]
        )),
        "object_count": len(objects),
    }


for _view in EXPLODED_VIEWS:
    validate_exploded_view(_view)
