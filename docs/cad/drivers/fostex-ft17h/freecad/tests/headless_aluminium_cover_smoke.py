"""Focused BRep smoke test for the provisional aluminium cover.

Validates the outward-falling lateral profile, its 0.5 mm normal offset,
valid positive-volume BRep topology and FCStd persistence. The cover remains
separate from the horn/flange structural shape. No single-solid count is
imposed; the observed count is diagnostic only. This does not claim physical
material validation or prove bond contact.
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
if len(profile) != 5:
    raise AssertionError("Thin bonded cap section must have five profile stations")
inner_radius = float(handle["parameters"]["cover_id"]) / 2.0
outer_radius = float(handle["parameters"]["cover_od"]) / 2.0
height = float(handle["parameters"]["cover_height"])
top_land = float(handle["parameters"]["top_land_radial_width"])
if abs(profile[0][0] - inner_radius) > 1e-9 or abs(profile[0][1] + height) > 1e-9:
    raise AssertionError("Cover upper inner datum must remain at the forward end of the 7.1 mm section")
if abs(profile[1][0] - outer_radius) > 1e-9 or abs(profile[1][1]) > 1e-9:
    raise AssertionError("Cover upper outer datum must remain at the rearward reference plane")
if profile[1][0] <= profile[0][0] or profile[1][1] <= profile[0][1]:
    raise AssertionError("Cover upper meridian must rise rearward as radius increases")
if abs(profile[4][0] - inner_radius) > 1e-9 or abs(profile[4][1] + height + wall) > 1e-9:
    raise AssertionError("Cover underside bond face does not preserve the inner-edge return")
# The underside slope must be parallel to the outward-falling upper slope.
upper_dr = profile[1][0] - profile[0][0]
upper_dz = profile[1][1] - profile[0][1]
lower_dr = profile[2][0] - profile[3][0]
lower_dz = profile[2][1] - profile[3][1]
if abs(upper_dr - lower_dr) > 1e-7 or abs(upper_dz - lower_dz) > 1e-7:
    raise AssertionError("Cover underside is not parallel to the outward-falling upper profile")
# The outer connector is the normal wall-thickness vector.
connector = math.hypot(profile[2][0] - profile[1][0], profile[2][1] - profile[1][1])
if abs(connector - wall) > 1e-7:
    raise AssertionError("Cover outer-wall normal offset is not 0.5 mm")
if abs(profile[3][0] - (inner_radius + top_land + (profile[2][0] - outer_radius))) > 1e-7:
    raise AssertionError("Cover inner return does not preserve the provisional radial land")
if abs(profile[3][1] - (profile[2][1] - height)) > 1e-7:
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
    "solid_count": len(persisted.Shape.Solids),
    "solid_count_preserved_after_reopen": len(persisted.Shape.Solids) == initial_solid_count,
    "topology_policy": "no single-solid count contract; observed count is diagnostic; every returned solid must be valid",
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
