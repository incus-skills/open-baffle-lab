"""Targeted FT17H horn-mouth and unified phase-plug BRep smoke test.

Runs independently of the full driver assembly so unrelated PCB/case
interference cannot mask validation of the horn and phase-plug changes.
"""
import json
import math
import os
import sys
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

import FreeCAD as App
import Part

from ft17h.components import front_case as front_case_builder
from ft17h.components import phase_plug as phase_plug_builder


doc = App.newDocument("FT17H_HornPhasePlugSmoke")
parent = doc.addObject("App::Part", "FT17H_HornPhasePlug")
parent.Label = "FT17H horn and phase-plug targeted validation"

front = front_case_builder.build(doc, context={"parent": parent})
horn = front["objects"]["horn_passage"]
horn_parameters = front["parameters"]
mouth_id = float(horn_parameters["horn_mouth_id"])
wall = float(horn_parameters["horn_wall_thickness"])
flat = float(horn_parameters["horn_mouth_flat_width"])
mouth_radius = mouth_id / 2.0
wall_outer_radius = mouth_radius + wall
land_outer_radius = wall_outer_radius + flat
# The meridian preserves two adjacent planar annuli at the mouth:
# the 0.8 mm wall-top band (tractrix ID to wall OD), then the separate
# 0.8 mm radial flat land (wall OD to outer land diameter).
expected_wall_top_face_area = math.pi * (
    wall_outer_radius ** 2 - mouth_radius ** 2
)
expected_land_face_area = math.pi * (
    land_outer_radius ** 2 - wall_outer_radius ** 2
)
if abs(mouth_id - 40.0) > 1e-7:
    raise AssertionError("Tractrix internal mouth ID is not the revised 40 mm drawing fit")
if not horn.Shape.isValid():
    raise AssertionError("Tractrix horn BRep is invalid")
mouth_plane_faces = [
    face for face in horn.Shape.Faces
    if abs(float(face.CenterOfMass.z)) <= 1e-7
]
land_faces = [
    face for face in mouth_plane_faces
    if abs(float(face.Area) - expected_land_face_area) <=
    max(1e-5, expected_land_face_area * 1e-7)
]
wall_top_faces = [
    face for face in mouth_plane_faces
    if abs(float(face.Area) - expected_wall_top_face_area) <=
    max(1e-5, expected_wall_top_face_area * 1e-7)
]
if not land_faces or not wall_top_faces:
    raise AssertionError(
        "Horn mouth must expose separate wall-top and 0.8 mm land annuli; "
        "expected areas %.9f and %.9f mm2; actual mouth-plane faces=%s" %
        (expected_wall_top_face_area, expected_land_face_area,
         [float(face.Area) for face in mouth_plane_faces])
    )

phase_parameters = {}
phase_placements = {
    "phase_plug_bullet": App.Placement(App.Vector(0, 0, 0), App.Rotation()),
    "phase_plug_supports": App.Placement(App.Vector(0, 0, 6.0), App.Rotation()),
    "phase_plug_carrier": App.Placement(App.Vector(0, 0, 4.3), App.Rotation()),
}
phase = phase_plug_builder.build(
    doc, parameters=phase_parameters,
    context={"parent": parent, "placements": phase_placements},
)
phase_objects = phase["objects"]
bullet = phase_objects["phase_plug_bullet"]
supports = phase_objects["phase_plug_supports"]
carrier = phase_objects["phase_plug_carrier"]
unified = phase_objects["phase_plug_assembly"]

if not bullet.Shape.isValid() or len(bullet.Shape.Solids) != 1:
    raise AssertionError("Phase-plug bullet profile must be one valid solid")
if not supports.Shape.isValid() or len(supports.Shape.Solids) != 3:
    raise AssertionError("Phase-plug radial support source must contain three valid arms")
if not carrier.Shape.isValid() or len(carrier.Shape.Solids) != 1:
    raise AssertionError("Phase-plug carrier ring must be one valid solid")
bullet_bounds = bullet.Shape.BoundBox
if abs(float(bullet_bounds.ZLength) - 6.0) > 1e-7:
    raise AssertionError("Phase-plug overall bullet length is not 6 mm")
if abs(float(bullet_bounds.ZMax - bullet_bounds.ZMin) - (
    float(phase_parameters.get("bullet_tip_length", 2.0)) +
    float(phase_parameters.get("bullet_barrel_height", 4.0))
)) > 1e-7:
    raise AssertionError("Bullet tip plus barrel axial stack does not match total length")
barrel_start = float(phase_parameters.get("bullet_tip_length", 2.0))
barrel_end = barrel_start + float(phase_parameters.get("bullet_barrel_height", 4.0))
barrel_r0 = phase_plug_builder.profile_radius_at_station(
    phase_parameters.get("bullet_stations", phase_plug_builder.DEFAULT_PARAMETERS["bullet_stations"]["value"]),
    barrel_start,
)
barrel_r1 = phase_plug_builder.profile_radius_at_station(
    phase_parameters.get("bullet_stations", phase_plug_builder.DEFAULT_PARAMETERS["bullet_stations"]["value"]),
    barrel_end,
)
if abs(barrel_r0 - barrel_r1) > 1e-7:
    raise AssertionError("Phase-plug barrel is not constant diameter over its 4 mm height")

bullet_support_common = bullet.Shape.common(supports.Shape)
support_carrier_common = supports.Shape.common(carrier.Shape)
if float(bullet_support_common.Volume) <= 0.0:
    raise AssertionError("Radial arms do not positively engage the bullet barrel")
if float(support_carrier_common.Volume) <= 0.0:
    raise AssertionError("Radial arms do not positively engage the annular carrier")
if unified.Shape.isNull() or not unified.Shape.isValid():
    raise AssertionError("Unified phase-plug Boolean result is null or invalid")
unified_solid_count = len(unified.Shape.Solids)
if unified_solid_count != 1:
    raise AssertionError(
        "Bullet, three radial arms and annular ring must be one solid; got %d" %
        unified_solid_count
    )

doc.recompute()
bullet_solid_count = len(bullet.Shape.Solids)
support_solid_count = len(supports.Shape.Solids)
output_dir = os.environ.get("FREECAD_BUILD_DIR", os.path.join(os.getcwd(), "build"))
os.makedirs(output_dir, exist_ok=True)
fcstd_path = os.path.join(output_dir, "FT17H_horn_phase_plug_smoke.FCStd")
report_path = os.path.join(output_dir, "horn-phase-plug-validation-report.json")
doc.saveAs(fcstd_path)
App.closeDocument(doc.Name)
reopened = App.openDocument(fcstd_path)
persisted_horn = reopened.getObject("TractrixHorn")
persisted_phase = reopened.getObject("PhasePlugUnified")
if persisted_horn is None or not persisted_horn.Shape.isValid():
    raise AssertionError("Horn BRep did not persist through save/reopen")
if persisted_phase is None or not persisted_phase.Shape.isValid():
    raise AssertionError("Unified phase-plug BRep did not persist through save/reopen")
persisted_solids = len(persisted_phase.Shape.Solids)
if persisted_solids != 1:
    raise AssertionError("Unified phase-plug save/reopen solid count changed: %d" % persisted_solids)

report = {
    "component": "horn_and_unified_phase_plug",
    "horn_mouth_internal_diameter_mm": mouth_id,
    "horn_wall_thickness_mm": wall,
    "horn_flat_land_radial_width_mm": flat,
    "horn_outer_land_diameter_mm": 2.0 * land_outer_radius,
    "horn_planar_mouth_face_area_mm2": expected_land_face_area,
    "horn_wall_top_face_area_mm2": expected_wall_top_face_area,
    "horn_wall_top_face_found": True,
    "horn_wall_outer_diameter_mm": 2.0 * wall_outer_radius,
    "horn_land_face_found": True,
    "horn_brep_valid": True,
    "phase_plug_tip_transition_height_mm": float(phase_parameters.get("bullet_tip_length", 2.0)),
    "phase_plug_barrel_height_mm": float(phase_parameters.get("bullet_barrel_height", 4.0)),
    "phase_plug_barrel_start_radius_mm": barrel_r0,
    "phase_plug_barrel_end_radius_mm": barrel_r1,
    "phase_plug_bullet_solid_count": bullet_solid_count,
    "phase_plug_support_solid_count": support_solid_count,
    "phase_plug_bullet_support_common_volume_mm3": float(bullet_support_common.Volume),
    "phase_plug_support_carrier_common_volume_mm3": float(support_carrier_common.Volume),
    "phase_plug_unified_solid_count": unified_solid_count,
    "phase_plug_unified_brep_valid": True,
    "save_reopen": "passed",
    "reopened_unified_solid_count": persisted_solids,
    "validation": "passed",
    "evidence_boundary": "40 mm horn ID is preliminary/raster-derived; 4 mm barrel height is user-requested provisional; 2 mm tip transition and bullet diameter remain provisional; BRep checks establish construction validity only.",
}
with open(report_path, "w") as stream:
    json.dump(report, stream, indent=2, sort_keys=True)
App.closeDocument(reopened.Name)
print("FT17H horn and unified phase-plug smoke test: PASS")
