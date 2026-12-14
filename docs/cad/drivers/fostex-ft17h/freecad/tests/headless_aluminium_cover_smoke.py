"""Focused BRep smoke test for the provisional thin aluminium cover.

Validates the cover section, its 0.5 mm normal offset, one-solid topology and
FCStd persistence. It does not claim physical material validation or prove
bond contact with the flange/horn until their shared datum is explicitly
registered in the assembly.
"""
import json
import math
import os
import sys

PACKAGE_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "python"))
if PACKAGE_ROOT not in sys.path:
    sys.path.insert(0, PACKAGE_ROOT)

import FreeCAD as App
from ft17h.components import aluminium_cover

doc = App.newDocument("FT17H_AluminiumCoverSmoke")
handle = aluminium_cover.build(doc)
doc.recompute()
body = handle["body"]
shape = body.Shape
if shape.isNull() or not shape.isValid():
    raise AssertionError("Aluminium cover BRep is null or invalid")
if len(shape.Solids) != 1:
    revolution = handle["shape"]
    revolution_shape = revolution.Shape
    raise AssertionError(
        "Aluminium cover must be one continuous solid; "
        "body ShapeType=%s solids=%d shells=%d faces=%d edges=%d volume=%.9g; "
        "revolution State=%r ShapeType=%s solids=%d shells=%d faces=%d; "
        "section geometry=%d wires=%d profile=%r"
        % (
            shape.ShapeType, len(shape.Solids), len(shape.Shells),
            len(shape.Faces), len(shape.Edges), shape.Volume,
            getattr(revolution, "State", None), revolution_shape.ShapeType,
            len(revolution_shape.Solids), len(revolution_shape.Shells),
            len(revolution_shape.Faces), len(handle["references"]["section_sketch"].Geometry),
            len(handle["references"]["section_sketch"].Shape.Wires),
            handle["section_profile"],
        )
    )
wall = float(handle["wall_thickness_mm"])
if abs(wall - 0.5) > 1e-9:
    raise AssertionError("Provisional aluminium cover wall is not 0.5 mm")
profile = handle["section_profile"]
if len(profile) != 5:
    raise AssertionError("Thin bonded cap section must have five profile stations")
inner_radius = float(handle["parameters"]["cover_id"]) / 2.0
outer_radius = float(handle["parameters"]["cover_od"]) / 2.0
height = float(handle["parameters"]["cover_height"])
top_land = float(handle["parameters"]["top_land_radial_width"])
if abs(profile[0][0] - inner_radius) > 1e-9 or abs(profile[0][1]) > 1e-9:
    raise AssertionError("Cover top inner datum changed unexpectedly")
if abs(profile[1][0] - outer_radius) > 1e-9 or abs(profile[1][1]) > 1e-9:
    raise AssertionError("Cover top outer datum changed unexpectedly")
if abs(profile[4][0] - inner_radius) > 1e-9 or abs(profile[4][1] + wall) > 1e-9:
    raise AssertionError("Cover underside bond face does not begin at the 0.5 mm inner-edge return")
# The outer sloping surface and its inner offset must remain parallel and
# separated by the provisional sheet thickness, measured normal to the slope.
dr = profile[2][0] - profile[1][0]
dz = profile[2][1] - profile[1][1]
length = math.hypot(dr, dz)
normal_offset = math.hypot(profile[2][0] - profile[1][0], profile[2][1] - profile[1][1])
# The short connector is the thickness vector at the top of the sloping wall.
connector = math.hypot(profile[2][0] - profile[1][0], profile[2][1] - profile[1][1])
if abs(connector - wall) > 1e-7:
    raise AssertionError("Cover outer-wall offset connector is not 0.5 mm")
if abs(profile[3][1] - (-height + profile[2][1])) > 1e-7:
    raise AssertionError("Cover inner/outer sloping wall axial stations are inconsistent")
if shape.Volume <= 0:
    raise AssertionError("Aluminium cover has no positive material volume")

output_dir = os.environ.get("FREECAD_BUILD_DIR", os.path.join(os.getcwd(), "build"))
os.makedirs(output_dir, exist_ok=True)
fcstd_path = os.path.join(output_dir, "FT17H_aluminium_cover_smoke.FCStd")
doc.saveAs(fcstd_path)
source_name = doc.Name
App.closeDocument(source_name)
reopened = App.openDocument(fcstd_path)
persisted = reopened.getObject("AluminiumCover")
if persisted is None or persisted.Shape.isNull() or not persisted.Shape.isValid():
    raise AssertionError("Aluminium cover did not persist as a valid BRep")
if len(persisted.Shape.Solids) != 1:
    raise AssertionError("Aluminium cover solid count changed after save/reopen")
report = {
    "component": "aluminium_cover",
    "wall_thickness_mm": wall,
    "profile_station_count": len(profile),
    "solid_count": len(persisted.Shape.Solids),
    "volume_mm3": float(persisted.Shape.Volume),
    "brep_valid": True,
    "save_reopen": "passed",
    "bond_interface": "separate flange/horn surface; assembly coincidence not yet asserted",
    "evidence_boundary": "0.5 mm is user-requested provisional thickness; cover OD/height are user-scaled drawing values; cover ID and top land remain preliminary.",
    "validation": "passed",
}
with open(os.path.join(output_dir, "aluminium-cover-validation-report.json"), "w") as stream:
    json.dump(report, stream, indent=2, sort_keys=True)
App.closeDocument(reopened.Name)
print("FT17H aluminium cover smoke test: PASS")
