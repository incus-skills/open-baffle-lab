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
from ft17h.components import motor, carrier_surround

doc = App.newDocument("FT17H_Headless_Motor_CI")
handle = motor.build(doc, context={})
doc.recompute()
surround_handle = carrier_surround.build(doc, motor_parameters=handle['parameters'], context={})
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

surround = surround_handle['objects']['carrier_surround']
if surround.Shape.isNull() or not surround.Shape.isValid():
    raise AssertionError('Carrier surround produced invalid shape')
if len(surround.Shape.Solids) != 1 or surround.Shape.Volume <= 0:
    raise AssertionError('Carrier surround must be one positive-volume solid')
motor_angles = handle['references']['lead_relief_angles']
surround_angles = surround_handle['references']['lead_relief_angles']
if motor_angles != surround_angles:
    raise AssertionError('Motor and surround C/D angles diverge')
motor_datums = handle['references']['lead_relief_tangent_points_on_A']
surround_datums = surround_handle['references']['lead_relief_tangent_points_on_A']
if motor_datums != surround_datums:
    raise AssertionError('Motor and surround tangent datums diverge')

datum_points = handle['references']['lead_relief_tangent_points_on_A']
if len(datum_points) != 2:
    raise AssertionError("Expected two C/D tangent datum points")
radius = handle["parameters"]["gap_outer_id"] / 2.0
for x, y in datum_points:
    measured = (x * x + y * y) ** 0.5
    if abs(measured - radius) > 1e-7:
        raise AssertionError("C/D tangent datum is not on A circumference")

output_dir = os.environ.get('FREECAD_BUILD_DIR', os.path.join(os.getcwd(), 'build'))
os.makedirs(output_dir, exist_ok=True)
surround_solid_count = len(surround.Shape.Solids)
surround_volume = float(surround.Shape.Volume)
front_plate_solid_count = len(handle['objects']['front_plate'].Shape.Solids)
document_path = os.path.join(output_dir, 'FT17H_motor_surround_smoke.FCStd')
doc.recompute()
doc.saveAs(document_path)
App.closeDocument(doc.Name)
reopened = App.openDocument(document_path)
reopened.recompute()
for object_name in ('MotorFrontPlate', 'MotorPolePieceEnvelope', 'MotorMagneticGapVoid', 'CardboardCarrierSurround'):
    obj = reopened.getObject(object_name)
    if obj is None or obj.Shape.isNull() or not obj.Shape.isValid():
        raise AssertionError('Saved document did not preserve valid {}'.format(object_name))

report = {
    "freecad_version": getattr(App, "Version", lambda: ["unknown"])(),
    "component": handle["component_id"],
    "objects": records,
    "carrier_surround_solids": surround_solid_count,
    "carrier_surround_volume_mm3": surround_volume,
    "motor_surround_angles_match": motor_angles == surround_angles,
    "motor_surround_tangent_datums_match": motor_datums == surround_datums,
    "motor_front_plate_topology_review": {"solid_count": front_plate_solid_count, "status": "intended material relationship unresolved"},
    "save_reopen": "passed",
    "cd_tangent_points_on_A_mm": datum_points,
    "validation": "passed",
    "scope": "motor builder smoke test; not physical or full-assembly validation",
}
output_dir = os.environ.get("FREECAD_BUILD_DIR", os.path.join(os.getcwd(), "build"))
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "motor-validation-report.json"), "w") as stream:
    json.dump(report, stream, indent=2, sort_keys=True)

doc.recompute()
App.closeDocument(reopened.Name)
print('FT17H headless motor + carrier-surround smoke test: PASS')
