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

# Resolve actual FreeCAD document objects recursively. Builder handles are
# intentionally heterogeneous: some expose "body"/"object", others expose
# "objects", and nested composition handles add further dict/list layers.
# Do not assume a particular handle-key convention to discover BReps.
objects = {}
def collect(component):
    if isinstance(component, dict):
        for value in component.values():
            collect(value)
    elif isinstance(component, (list, tuple, set)):
        for value in component:
            collect(value)
    elif (
        hasattr(component, "Name")
        and hasattr(component, "TypeId")
        and hasattr(component, "Shape")
        and not component.TypeId.startswith("Sketcher::")
    ):
        objects[component.Name] = component

collect(handle["components"])
if not objects:
    raise AssertionError(
        "No builder-owned shape objects found in returned component handles"
    )

records = [shape_record(obj) for obj in objects.values()]
solid_objects = [r for r in records if r["solid_count"] > 0]
if not solid_objects:
    raise AssertionError("Assembly contains no solid component geometry")

# All builder-owned objects must be members of the single top-level App::Part.
parent = handle["parent"]
if parent.TypeId != "App::Part":
    raise AssertionError("Top-level assembly parent is not an App::Part")
parent_members = {obj.Name for obj in parent.Group}
missing_members = set(objects) - parent_members
if missing_members:
    raise AssertionError(
        "Objects missing from top-level assembly group: {}".format(
            sorted(missing_members)
        )
    )

# PCB and case share the same assembly placement because the cutout is the
# host interface from which the carrier plate is derived.
case_obj = handle["components"]["front_acoustic_stack"]["components"][
    "front_case"
]["objects"]["front_case"]
pcb_obj = handle["components"]["terminal_pcb"]["objects"]["terminal_pcb"]
if (pcb_obj.Placement.Base - case_obj.Placement.Base).Length > 1e-7:
    raise AssertionError("Terminal PCB placement diverges from its front case")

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
