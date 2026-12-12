"""Headless FreeCAD smoke test for the FT17H motor builder.

Run with the FreeCAD-bundled Python interpreter, e.g. freecadcmd.
This validates kernel execution and shape construction, not physical correctness.
"""
import json
import os
import sys

FREECAD_PYTHON = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "python"))
if FREECAD_PYTHON not in sys.path:
    sys.path.insert(0, FREECAD_PYTHON)

import FreeCAD as App
import Part
from ft17h.components import motor

doc = App.newDocument("FT17H_Headless_Motor_CI")
handle = motor.build(doc, context={})
doc.recompute()

records = []
for name, obj in handle["objects"].items():
    shape = obj.Shape
    if shape.isNull():
        raise AssertionError("{} produced a null shape".format(name))
    if not shape.isValid():
        raise AssertionError("{} produced an invalid shape".format(name))
    records.append({
        "object": obj.Name,
        "label": obj.Label,
        "solids": len(shape.Solids),
        "volume_mm3": float(shape.Volume),
        "bbox_mm": {
            "xmin": float(shape.BoundBox.XMin),
            "xmax": float(shape.BoundBox.XMax),
            "ymin": float(shape.BoundBox.YMin),
            "ymax": float(shape.BoundBox.YMax),
            "zmin": float(shape.BoundBox.ZMin),
            "zmax": float(shape.BoundBox.ZMax),
        },
    })

datum_points = handle["references"]["lead_relief_tangent_points_on_A"]
if len(datum_points) != 2:
    raise AssertionError("Expected two C/D tangent datum points")
radius = handle["parameters"]["gap_outer_id"] / 2.0
for x, y in datum_points:
    measured = (x * x + y * y) ** 0.5
    if abs(measured - radius) > 1e-7:
        raise AssertionError("C/D tangent datum is not on A circumference")

report = {
    "freecad_version": getattr(App, "Version", lambda: ["unknown"])(),
    "component": handle["component_id"],
    "objects": records,
    "cd_tangent_points_on_A_mm": datum_points,
    "validation": "passed",
    "scope": "motor builder smoke test; not physical or full-assembly validation",
}
output_dir = os.environ.get("FREECAD_BUILD_DIR", os.path.join(os.getcwd(), "build"))
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "motor-validation-report.json"), "w") as stream:
    json.dump(report, stream, indent=2, sort_keys=True)

doc.recompute()
App.closeDocument(doc.Name)
print("FT17H headless motor smoke test: PASS")
