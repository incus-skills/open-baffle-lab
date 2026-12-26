"""Headless FreeCAD BRep and persistence test for the station-defined dome meridian.

Run with the pinned FreeCAD 1.1.3 command-line runtime. This verifies CAD
kernel construction and document persistence, not physical diaphragm fidelity.
"""
import json
import os
import sys

FREECAD_PYTHON = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "python"))
if FREECAD_PYTHON not in sys.path:
    sys.path.insert(0, FREECAD_PYTHON)

import FreeCAD as App
from ft17h.components import voice_coil

output_dir = os.environ.get("FREECAD_BUILD_DIR", os.path.join(os.getcwd(), "build"))
os.makedirs(output_dir, exist_ok=True)
document_path = os.path.join(output_dir, "ft17h-dome-meridian-validation.FCStd")
report_path = os.path.join(output_dir, "dome-meridian-validation-report.json")

doc = App.newDocument("FT17H_DomeMeridian_CI")
handle = voice_coil.build(
    doc,
    parameters={"dome_profile_model": "meridian_spline"},
)
doc.recompute()

dome = handle["objects"]["dome"]
shape = dome.Shape
if shape.isNull() or not shape.isValid():
    raise AssertionError("Station-defined diaphragm dome produced an invalid BRep")
if len(shape.Solids) != 1 or shape.Volume <= 0.0:
    raise AssertionError("Station-defined diaphragm dome must be one positive-volume solid")

profile = handle["dome_profile"]
if profile["model"] != "meridian_spline":
    raise AssertionError("Requested station-defined meridian was not selected")
if profile["station_count"] < 3:
    raise AssertionError("Station-defined meridian has insufficient interpolation stations")

bounds = shape.BoundBox
report = {
    "validation": "passed",
    "profile_model": profile["model"],
    "station_count": profile["station_count"],
    "shape_type": shape.ShapeType,
    "shape_valid": bool(shape.isValid()),
    "solid_count": len(shape.Solids),
    "volume_mm3": float(shape.Volume),
    "bounds_mm": {
        "xmin": float(bounds.XMin), "xmax": float(bounds.XMax),
        "ymin": float(bounds.YMin), "ymax": float(bounds.YMax),
        "zmin": float(bounds.ZMin), "zmax": float(bounds.ZMax),
    },
    "inner_profile_relationship": profile["inner_profile_relationship"],
    "evidence_boundary": (
        "Provisional normalized stations derived from the existing spherical-cap "
        "construction seed; generic example image dimensions are not transferred; "
        "not physical or acoustic validation."
    ),
}

doc.recompute()
doc.saveAs(document_path)
App.closeDocument(doc.Name)
reopened = App.openDocument(document_path)
reopened_dome = reopened.getObject("VoiceCoilDome")
if reopened_dome is None or reopened_dome.Shape.isNull():
    raise AssertionError("Saved station-defined dome is missing after reopen")
if not reopened_dome.Shape.isValid() or len(reopened_dome.Shape.Solids) != 1:
    raise AssertionError("Reopened station-defined dome is not one valid solid")
if abs(float(reopened_dome.Shape.Volume) - report["volume_mm3"]) > 1e-6:
    raise AssertionError("Station-defined dome volume changed across save/reopen")
report["save_reopen"] = "passed"
report["reopened_shape_valid"] = bool(reopened_dome.Shape.isValid())
report["reopened_solid_count"] = len(reopened_dome.Shape.Solids)

with open(report_path, "w") as stream:
    json.dump(report, stream, indent=2, sort_keys=True)

App.closeDocument(reopened.Name)
print("FT17H station-defined diaphragm meridian BRep smoke test: PASS")
