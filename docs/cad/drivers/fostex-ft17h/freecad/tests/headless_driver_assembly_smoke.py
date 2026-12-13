"""Headless FreeCAD smoke test for the complete modular FT17H assembly.

Run with the pinned FreeCAD interpreter. This validates builder composition,
BRep validity, placement inheritance and FCStd persistence. It is not a
physical-fit, collision, acoustic or electrical validation.
"""
import json
import os
import sys

PACKAGE_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "python")
)
if PACKAGE_ROOT not in sys.path:
    sys.path.insert(0, PACKAGE_ROOT)

import FreeCAD as App
from ft17h.assembly.driver import build


def shape_record(obj):
    shape = obj.Shape
    if shape.isNull():
        raise AssertionError("{} has a null shape".format(obj.Name))
    if not shape.isValid():
        raise AssertionError("{} has an invalid shape".format(obj.Name))
    bounds = shape.BoundBox
    return {
        "name": obj.Name,
        "label": obj.Label,
        "type_id": obj.TypeId,
        "solid_count": len(shape.Solids),
        "volume_mm3": float(shape.Volume),
        "placement": {
            "x": float(obj.Placement.Base.x),
            "y": float(obj.Placement.Base.y),
            "z": float(obj.Placement.Base.z),
        },
        "bounds_mm": {
            "xmin": float(bounds.XMin), "xmax": float(bounds.XMax),
            "ymin": float(bounds.YMin), "ymax": float(bounds.YMax),
            "zmin": float(bounds.ZMin), "zmax": float(bounds.ZMax),
        },
    }


doc = App.newDocument("FT17H_ModularDriverAssembly_CI")
handle = build(doc)
doc.recompute()

expected_component_ids = {
    "mounting_flange",
    "aluminium_cover",
    "front_acoustic_stack",
    "rear_housing",
    "terminal_pcb",
    "fastener_references",
}
actual_component_ids = set(handle["components"])
if actual_component_ids != expected_component_ids:
    raise AssertionError(
        "Assembly component inventory mismatch: {}".format(
            sorted(actual_component_ids)
        )
    )

# The top-level App::Part owns component roots, while each PartDesign::Body
# owns its internal feature history. Recursively traversing builder handles
# conflates those two ownership levels (and can include the parent itself).
# Inventory the direct assembly members here; body feature histories remain
# encapsulated by their owning component bodies.
parent = handle["parent"]
if parent.TypeId != "App::Part":
    raise AssertionError("Top-level assembly parent is not an App::Part")

objects = {}
for obj in parent.Group:
    if not hasattr(obj, "Shape"):
        continue
    if obj.TypeId.startswith("Sketcher::"):
        continue
    objects[obj.Name] = obj

if not objects:
    raise AssertionError("Top-level assembly has no shape-bearing component members")

records = [shape_record(obj) for obj in objects.values()]
solid_objects = [r for r in records if r["solid_count"] > 0]
if not solid_objects:
    raise AssertionError("Assembly contains no solid component geometry")

# PCB and case share the same assembly placement because the cutout is the
# host interface from which the carrier plate is derived.
case_obj = handle["components"]["front_acoustic_stack"]["components"][
    "front_case"
]["objects"]["front_case"]
pcb_obj = handle["components"]["terminal_pcb"]["objects"]["terminal_pcb"]
if (pcb_obj.Placement.Base - case_obj.Placement.Base).Length > 1e-7:
    raise AssertionError("Terminal PCB placement diverges from its front case")

# Paired geometry checks: PCB/case opening and voice-coil/motor gap.
# These are BRep checks of the current parameterised construction only;
# they do not establish that the provisional dimensions match the hardware.
pcb_common = pcb_obj.Shape.common(case_obj.Shape)
if pcb_common.Volume > 1e-7:
    raise AssertionError(
        "Terminal PCB intersects the case wall outside its case-owned opening"
    )

motor_objects = handle["components"]["front_acoustic_stack"]["components"]["motor"]["objects"]
voice_objects = handle["components"]["front_acoustic_stack"]["components"]["voice_coil"]["objects"]
pole_obj = motor_objects["pole_piece"]
gap_void_obj = motor_objects["gap_void"]
former_obj = voice_objects["former"]
winding_obj = voice_objects["winding_envelope"]

former_pole_common = former_obj.Shape.common(pole_obj.Shape)
if former_pole_common.Volume > 1e-7:
    raise AssertionError("Voice-coil former intersects the motor pole-piece envelope")

winding_gap_common = winding_obj.Shape.common(gap_void_obj.Shape)
winding_volume = float(winding_obj.Shape.Volume)
if abs(float(winding_gap_common.Volume) - winding_volume) > max(1e-6, winding_volume * 1e-7):
    raise AssertionError(
        "Voice-coil winding envelope is not fully contained by the motor-owned gap void"
    )

# The motor-fixing references are intentionally non-solid reference geometry.
fastener_obj = handle["components"]["fastener_references"]["object"]
if fastener_obj.Shape.isNull() or not fastener_obj.Shape.isValid():
    raise AssertionError("Motor fixing reference geometry is invalid")

output_dir = os.environ.get(
    "FREECAD_BUILD_DIR", os.path.join(os.getcwd(), "build")
)
os.makedirs(output_dir, exist_ok=True)
document_path = os.path.join(output_dir, "FT17H_modular_driver_assembly.FCStd")
doc.recompute()
doc.saveAs(document_path)
source_names = set(objects)
App.closeDocument(doc.Name)

reopened = App.openDocument(document_path)
reopened.recompute()
persisted_parent = reopened.getObject("FT17H_DriverAssembly")
if persisted_parent is None or persisted_parent.TypeId != "App::Part":
    raise AssertionError("Saved assembly parent did not persist")
persisted_members = {obj.Name for obj in persisted_parent.Group}
if not source_names.issubset(persisted_members):
    raise AssertionError("Saved assembly group lost component membership")

persisted_records = []
for name in sorted(source_names):
    obj = reopened.getObject(name)
    if obj is None:
        raise AssertionError("Saved assembly lost object {}".format(name))
    persisted_records.append(shape_record(obj))

report = {
    "freecad_version": getattr(App, "Version", lambda: ["unknown"])(),
    "component_id": handle["component_id"],
    "component_ids": sorted(actual_component_ids),
    "object_count": len(records),
    "objects": records,
    "solid_object_count": len(solid_objects),
    "assembly_parent": persisted_parent.Name,
    "persisted_member_count": len(persisted_members),
    "persisted_object_count": len(persisted_records),
    "pcb_case_placement_match": True,
    "pcb_case_opening_brep_clearance": float(pcb_common.Volume) <= 1e-7,
    "voice_coil_former_pole_brep_clearance": float(former_pole_common.Volume) <= 1e-7,
    "voice_coil_winding_contained_in_gap_brep": abs(float(winding_gap_common.Volume) - winding_volume) <= max(1e-6, winding_volume * 1e-7),
    "unresolved_interfaces": list(handle["unresolved_interfaces"]),
    "save_reopen": "passed",
    "validation": "passed",
    "scope": (
        "top-level builder composition, valid BReps, assembly grouping, "
        "PCB/case placement inheritance and FCStd persistence; not physical "
        "fit, collision, acoustic, thermal, magnetic or electrical validation"
    ),
}
with open(
    os.path.join(output_dir, "driver-assembly-validation-report.json"), "w"
) as stream:
    json.dump(report, stream, indent=2, sort_keys=True)

App.closeDocument(reopened.Name)
print("FT17H top-level modular driver assembly smoke test: PASS")
