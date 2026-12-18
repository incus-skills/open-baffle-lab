"""Focused BRep smoke test for the one-piece provisional aluminium cover.

The component is one PartDesign Body with a hidden section sketch and one
revolved tip feature. The body must contain exactly one connected solid.
This proves model topology, not physical material validation or bond contact;
the cover remains separate from the horn/flange structural assembly.
"""
import json
import math
import os
import sys

PACKAGE_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "python"))
if PACKAGE_ROOT not in sys.path:
    sys.path.insert(0, PACKAGE_ROOT)

import FreeCAD as App
from ft17h.components import aluminium_cover, motor

doc = App.newDocument("FT17H_AluminiumCoverSmoke")
handle = aluminium_cover.build(doc)
doc.recompute()
body = handle["body"]
shape = body.Shape
if shape.isNull() or not shape.isValid():
    raise AssertionError("Aluminium cover BRep is null or invalid")
if not shape.Solids:
    raise AssertionError("Aluminium cover BRep contains no volumetric solids")
if any(not solid.isValid() for solid in shape.Solids):
    raise AssertionError("Aluminium cover contains an invalid solid")
initial_solid_count = len(shape.Solids)
initial_volume = float(shape.Volume)
wall = float(handle["wall_thickness_mm"])
if abs(wall - 0.5) > 1e-9:
    raise AssertionError("Provisional aluminium cover wall is not 0.5 mm")
profile = handle["section_profile"]
if len(profile) != 10:
    raise AssertionError("Two-bevel bonded cap section must retain ten ordered section vertices")
inner_radius = float(handle["parameters"]["cover_id"]) / 2.0
outer_radius = float(handle["parameters"]["cover_od"]) / 2.0
height = float(handle["parameters"]["cover_height"])
top_land = float(handle["parameters"]["top_land_radial_width"])
if abs(profile[0][0] - inner_radius) > 1e-9 or abs(profile[0][1]) > 1e-9:
    raise AssertionError("Cover top inner datum changed unexpectedly")
if abs(profile[1][0] - outer_radius) > 1e-9 or abs(profile[1][1]) > 1e-9:
    raise AssertionError("Cover top outer datum changed unexpectedly")
if abs(profile[9][0] - inner_radius) > 1e-9 or abs(profile[9][1] + wall) > 1e-9:
    raise AssertionError("Cover underside bond face does not retain the 0.5 mm inner-edge return")
outer = handle["outer_profile_stations"]
offset = handle["offset_profile_stations"]
if len(outer) != 4 or len(offset) != 4:
    raise AssertionError("Cover must retain four source and four normal-offset stations")
expected_outer = (
    (outer_radius, 0.0),
    (23.35, -(height - 0.8)),
    (inner_radius + top_land, -height),
    (inner_radius, -height),
)
for actual, expected in zip(outer, expected_outer):
    if math.hypot(actual[0] - expected[0], actual[1] - expected[1]) > 1e-7:
        raise AssertionError("Two-bevel cover source station differs from its recorded drawing datum")
for index, (first, second) in enumerate(zip(outer, outer[1:])):
    shifted_first, shifted_second = offset[index], offset[index + 1]
    dr, dz = second[0] - first[0], second[1] - first[1]
    length = math.hypot(dr, dz)
    cross = dr * (shifted_first[1] - first[1]) - dz * (shifted_first[0] - first[0])
    if abs(abs(cross) / length - wall) > 1e-7:
        raise AssertionError("Cover normal offset does not preserve 0.5 mm segment spacing")
    shifted_dr = shifted_second[0] - shifted_first[0]
    shifted_dz = shifted_second[1] - shifted_first[1]
    if abs(dr * shifted_dz - dz * shifted_dr) > 1e-7:
        raise AssertionError("Cover offset segment is not parallel to its source segment")
miter = offset[0]
if abs(miter[1] + wall) > 1e-7:
    raise AssertionError("Outer corner miter does not meet the top-face offset plane")
first, second = outer[0], outer[1]
dr, dz = second[0] - first[0], second[1] - first[1]
if abs(abs(dr * (miter[1] - first[1]) - dz * (miter[0] - first[0])) / math.hypot(dr, dz) - wall) > 1e-7:
    raise AssertionError("Outer corner miter is not one wall thickness from the bevel")
if len(body.Shape.Solids) != 1:
    raise AssertionError("Two-bevel annular cover must be one connected solid")
motor_values = motor.resolve_parameters()
screw_centres = motor.fixing_pattern_centres(motor_values)
clearance_diameter = float(motor_values["hidden_screw_clearance_bore_diameter"])
if len(screw_centres) != 3:
    raise AssertionError("Cover must inherit the three motor screw-clearance locations")
for x, y in screw_centres:
    if body.Shape.isInside(App.Vector(x, y, -wall / 2.0), 1e-7, True):
        raise AssertionError("Aluminium cover top-land shank-clearance hole is missing")
    if not body.Shape.isInside(
        App.Vector(x + clearance_diameter * 0.6, y, -wall / 2.0),
        1e-7, True
    ):
        raise AssertionError("Aluminium cover shank-clearance hole exceeds its candidate diameter")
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
if len(persisted.Shape.Solids) != initial_solid_count:
    raise AssertionError(
        "Aluminium cover solid count changed after save/reopen: %d -> %d"
        % (initial_solid_count, len(persisted.Shape.Solids))
    )
if abs(float(persisted.Shape.Volume) - initial_volume) > max(1e-7, initial_volume * 1e-9):
    raise AssertionError("Aluminium cover volume changed after save/reopen")
report = {
    "component": "aluminium_cover",
    "wall_thickness_mm": wall,
    "profile_station_count": len(profile),
    "source_outer_station_count": len(outer),
    "normal_offset_station_count": len(offset),
    "outer_profile_stations_rz_mm": [[float(r), float(z)] for r, z in outer],
    "normal_offset_stations_rz_mm": [[float(r), float(z)] for r, z in offset],
    "solid_count": len(persisted.Shape.Solids),
    "motor_screw_clearance_hole_count": len(screw_centres),
    "motor_screw_clearance_hole_diameter_mm": clearance_diameter,
    "motor_screw_clearance_hole_pattern_xy_mm": [[float(x), float(y)] for x, y in screw_centres],
    "solid_count_preserved_after_reopen": len(persisted.Shape.Solids) == initial_solid_count,
    "topology_policy": "one PartDesign Body containing exactly one connected valid solid; section sketch, revolution and three axial shank-clearance pockets are feature history, not separate cover pieces",
    "volume_mm3": float(persisted.Shape.Volume),
    "brep_valid": True,
    "save_reopen": "passed",
    "bond_interface": "separate flange/horn surface; three motor-pattern shank-clearance holes pass through the cover top land; assembly coincidence not yet asserted",
    "evidence_boundary": "0.5 mm is user-requested provisional thickness; cover OD/height are user-scaled drawing values; cover ID and top land remain preliminary.",
    "validation": "passed",
}
with open(os.path.join(output_dir, "aluminium-cover-validation-report.json"), "w") as stream:
    json.dump(report, stream, indent=2, sort_keys=True)
App.closeDocument(reopened.Name)
print("FT17H aluminium cover smoke test: PASS")
