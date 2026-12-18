"""Report-only FreeCAD BRep diagnostic for the FT17H cover interfaces.

Builds the production assembly without modifying its builders or placements,
adds a separately named revolved drawing-envelope candidate, records pairwise
BRep common volumes and distances, and verifies FCStd save/reopen persistence.
The candidate is a drawing envelope, not a proposed thin-wall solid.
"""
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "python"))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import FreeCAD as App
import Part
from ft17h.components import motor
from ft17h.assembly.driver import build


def stage(message):
    print("FT17H cover-interface diagnostic: {}".format(message), flush=True)


def global_shape(obj):
    """Return assembly-coordinate geometry without double-transforming Bodies.

    FreeCAD PartDesign::Body.Shape is already expressed in the Body's placed
    coordinate system (the assembly smoke report records that BoundBox
    directly). Standalone Part::Feature objects retain local Shape geometry,
    so their Placement must be applied explicitly.
    """
    shape = obj.Shape.copy()
    if obj.TypeId != "PartDesign::Body":
        shape.transformShape(obj.Placement.toMatrix(), True)
    return shape


def placement_record(obj):
    p = obj.Placement
    return {"x_mm": float(p.Base.x), "y_mm": float(p.Base.y),
            "z_mm": float(p.Base.z)}


def shape_record(shape):
    b = shape.BoundBox
    return {
        "valid": bool(shape.isValid()),
        "null": bool(shape.isNull()),
        "solid_count": len(shape.Solids),
        "volume_mm3": float(shape.Volume),
        "bounds_mm": {
            "xmin": float(b.XMin), "xmax": float(b.XMax),
            "ymin": float(b.YMin), "ymax": float(b.YMax),
            "zmin": float(b.ZMin), "zmax": float(b.ZMax),
        },
    }


def pair_record(first, second):
    common = first.common(second)
    distance = first.distToShape(second)[0]
    return {
        "common_volume_mm3": float(common.Volume),
        "minimum_distance_mm": float(distance),
        "common_shape_valid": bool(common.isValid()) if not common.isNull() else True,
    }



def right_normal_offset(stations, distance):
    """Mitered right-hand normal offset of an ordered 2D polyline."""
    import math
    points = [(float(r), float(z)) for r, z in stations]
    directions = []
    normals = []
    for first, second in zip(points, points[1:]):
        dr, dz = second[0] - first[0], second[1] - first[1]
        length = math.hypot(dr, dz)
        if length <= 1e-12:
            raise ValueError("Duplicate drawing station")
        directions.append((dr / length, dz / length))
        normals.append((-dz / length, dr / length))  # left normal
    # The profile runs from outer rim toward the axis. Its material-side
    # offset is the right normal, i.e. the negative of the left normal.
    normals = [(-nr, -nz) for nr, nz in normals]
    result = [
        (points[0][0] + distance * normals[0][0],
         points[0][1] + distance * normals[0][1])
    ]
    for i in range(1, len(points) - 1):
        p = points[i]
        n0, n1 = normals[i - 1], normals[i]
        d0, d1 = directions[i - 1], directions[i]
        a = (p[0] + distance * n0[0], p[1] + distance * n0[1])
        b = (p[0] + distance * n1[0], p[1] + distance * n1[1])
        cross = d0[0] * d1[1] - d0[1] * d1[0]
        if abs(cross) <= 1e-10:
            result.append(((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0))
            continue
        delta = (b[0] - a[0], b[1] - a[1])
        parameter = (delta[0] * d1[1] - delta[1] * d1[0]) / cross
        result.append((a[0] + parameter * d0[0],
                       a[1] + parameter * d0[1]))
    last = points[-1]
    result.append((last[0] + distance * normals[-1][0],
                   last[1] + distance * normals[-1][1]))
    return result


def thin_wall_profile_candidate(doc, stations, wall, axial_offset):
    """Revolve a separate 0.5 mm strip around the drawing-derived profile.

    This is a local profile-strip candidate, not a complete cover cap: it
    deliberately makes no assumption about the inner annular cap closure.
    """
    offset = right_normal_offset(stations, wall)
    polygon = list(stations) + list(reversed(offset))
    vertices = [App.Vector(r, 0, z + axial_offset) for r, z in polygon]
    wire = Part.makePolygon(vertices + [vertices[0]])
    face = Part.Face(wire)
    if face.isNull() or not face.isValid():
        raise AssertionError("Mitered two-bevel cap section face is invalid")
    revolved = face.revolve(
        App.Vector(0, 0, 0), App.Vector(0, 0, 1), 360.0
    )
    feature = doc.addObject("Part::Feature", "TwoBevelThinWallCandidate")
    feature.Label = "REPORT ONLY — two-bevel 0.5 mm normal-offset profile strip"
    feature.Shape = revolved
    feature.addProperty("App::PropertyString", "EvidenceStatus", "Evidence")
    feature.EvidenceStatus = (
        "Image-derived two-bevel stations; 0.5 mm wall is provisional; "
        "normal-offset strip is not a complete cover cap."
    )
    feature.addProperty("App::PropertyString", "UseRestriction", "Evidence")
    feature.UseRestriction = (
        "Diagnostic-only profile strip; do not substitute for production cover."
    )
    return feature, offset



def full_cap_profile_candidate(doc, stations, wall, axial_offset,
                               inner_radius, inner_underside_z):
    """Build a complete annular-cap section candidate from drawing stations.

    Retains the existing builder's top annulus and shallow inner return, while
    replacing its single straight bevel underside with a normal-offset return
    of the two-bevel drawing contour. No cup wall or independent base is added.
    """
    offset = right_normal_offset(stations, wall)
    # Miter the first bevel offset against the adjoining top-face offset line.
    previous = (float(inner_radius), 0.0)
    first = (float(stations[0][0]), float(stations[0][1]))
    second = (float(stations[1][0]), float(stations[1][1]))
    pdx, pdz = first[0] - previous[0], first[1] - previous[1]
    plen = (pdx * pdx + pdz * pdz) ** 0.5
    sdx, sdz = second[0] - first[0], second[1] - first[1]
    slen = (sdx * sdx + sdz * sdz) ** 0.5
    dp, dn = (pdx / plen, pdz / plen), (sdx / slen, sdz / slen)
    np, nn = (dp[1], -dp[0]), (dn[1], -dn[0])
    a = (first[0] + wall * np[0], first[1] + wall * np[1])
    b = (first[0] + wall * nn[0], first[1] + wall * nn[1])
    cross = dp[0] * dn[1] - dp[1] * dn[0]
    delta = (b[0] - a[0], b[1] - a[1])
    t = (delta[0] * dn[1] - delta[1] * dn[0]) / cross
    offset[0] = (a[0] + t * dp[0], a[1] + t * dp[1])
    polygon = (
        [(float(inner_radius), 0.0), first]
        + [(float(r), float(z)) for r, z in stations[1:]]
        + list(reversed(offset))
        + [(float(inner_radius), float(inner_underside_z))]
    )
    vertices = [App.Vector(r, 0, z + axial_offset) for r, z in polygon]
    wire = Part.makePolygon(vertices + [vertices[0]])
    face = Part.Face(wire)
    revolved = face.revolve(
        App.Vector(0, 0, 0), App.Vector(0, 0, 1), 360.0
    )
    feature = doc.addObject("Part::Feature", "TwoBevelFullCapCandidate")
    feature.Label = "REPORT ONLY — complete two-bevel annular-cap candidate"
    feature.Shape = revolved
    feature.addProperty("App::PropertyString", "EvidenceStatus", "Evidence")
    feature.EvidenceStatus = (
        "Drawing-derived two-bevel stations; 0.5 mm normal offset provisional; "
        "inner return retains current builder's shallow cap closure."
    )
    feature.addProperty("App::PropertyString", "UseRestriction", "Evidence")
    feature.UseRestriction = (
        "Diagnostic-only full cap candidate; not production geometry."
    )
    return feature, polygon, offset


def drawing_envelope(doc, axial_offset):
    # Image/drawing-derived silhouette recorded in aluminium-cover-section.md.
    # This is deliberately a solid envelope for comparison only; it is not a
    # thin-shell material definition and does not add a guessed wall thickness.
    stations = [
        (20.75, 0.0),
        (32.50, 0.0),
        (23.35, -6.30),
        (22.05, -7.10),
        (20.75, -7.10),
    ]
    vertices = [App.Vector(r, 0, z + axial_offset) for r, z in stations]
    wire = Part.makePolygon(vertices + [vertices[0]])
    face = Part.Face(wire)
    revolved = face.revolve(
        App.Vector(0, 0, 0), App.Vector(0, 0, 1), 360.0
    )
    feature = doc.addObject("Part::Feature", "DrawingCoverEnvelopeCandidate")
    feature.Label = "REPORT ONLY — drawing-derived cover silhouette envelope"
    feature.Shape = revolved
    feature.addProperty("App::PropertyString", "EvidenceStatus", "Evidence")
    feature.EvidenceStatus = (
        "Image/drawing-derived five-station envelope; not a measured solid "
        "and not a manufacturable wall-thickness definition."
    )
    feature.addProperty("App::PropertyString", "UseRestriction", "Evidence")
    feature.UseRestriction = (
        "Diagnostic comparison only; must not replace production cover builder."
    )
    return feature, stations


stage("build production assembly without changing builders or placements")
doc = App.newDocument("FT17H_CoverInterfaceDiagnostic")
handle = build(doc)
doc.recompute()

cover_obj = handle["components"]["aluminium_cover"]["body"]
flange_obj = handle["components"]["mounting_flange"]["body"]
case_objects = handle["components"]["front_acoustic_stack"]["components"]["front_case"]["objects"]
horn_obj = case_objects["horn_passage"]
case_obj = case_objects["front_case"]

objects = {
    "production_cover": cover_obj,
    "mounting_flange": flange_obj,
    "horn_passage": horn_obj,
}
global_shapes = {key: global_shape(obj) for key, obj in objects.items()}
for name, shape in global_shapes.items():
    if shape.isNull() or not shape.isValid():
        raise AssertionError("{} is null or invalid".format(name))

# The top-level assembly smoke test records Body.Shape.BoundBox directly.
# Guard against applying the cover Body placement a second time here.
cover_bounds = global_shapes["production_cover"].BoundBox
if abs(cover_bounds.ZMax - (-0.8000000000000000)) > 1e-7:
    raise AssertionError("Production cover global ZMax disagrees with assembly smoke-test coordinates")
if abs(cover_bounds.ZMin - (-7.900000000000007)) > 1e-7:
    raise AssertionError("Production cover global ZMin disagrees with assembly smoke-test coordinates")

stage("construct independent drawing-envelope candidate")
candidate_obj, stations = drawing_envelope(doc, float(cover_obj.Placement.Base.z))
# The candidate vertices are already expressed in assembly Z. Keep object
# placement at identity so global_shape() applies no second axial offset.
doc.recompute()
candidate_shape = global_shape(candidate_obj)
if candidate_shape.isNull() or not candidate_shape.isValid():
    raise AssertionError("Drawing-envelope candidate is null or invalid")
expected_candidate_z = (float(cover_obj.Placement.Base.z),
                        float(cover_obj.Placement.Base.z) - 7.1)
if abs(candidate_shape.BoundBox.ZMax - expected_candidate_z[0]) > 1e-7:
    raise AssertionError("Drawing envelope top datum received an incorrect axial offset")
if abs(candidate_shape.BoundBox.ZMin - expected_candidate_z[1]) > 1e-7:
    raise AssertionError("Drawing envelope lower datum received an incorrect axial offset")

profile_stations = [(32.50, 0.0), (23.35, -6.30),
                    (22.05, -7.10), (20.75, -7.10)]
wall_thickness = float(handle["components"]["aluminium_cover"]["parameters"]["cover_wall_thickness"])
wall_candidate_obj, wall_offset_stations = thin_wall_profile_candidate(
    doc, profile_stations, wall_thickness, float(cover_obj.Placement.Base.z)
)
doc.recompute()
wall_candidate_shape = global_shape(wall_candidate_obj)
if wall_candidate_shape.isNull() or not wall_candidate_shape.isValid():
    raise AssertionError("Two-bevel thin-wall profile candidate is invalid")
if len(wall_candidate_shape.Solids) != 1:
    raise AssertionError("Two-bevel thin-wall profile candidate is not one solid")

inner_radius = float(cover_params["cover_id"]) / 2.0 if "cover_params" in globals() else float(handle["components"]["aluminium_cover"]["parameters"]["cover_id"]) / 2.0
inner_underside_z = -float(handle["components"]["aluminium_cover"]["parameters"]["cover_wall_thickness"])
full_cap_obj, full_cap_profile, full_cap_offset = full_cap_profile_candidate(
    doc, profile_stations, wall_thickness,
    float(cover_obj.Placement.Base.z), inner_radius, inner_underside_z
)
doc.recompute()
# Match the production cover's three motor-shank clearance holes in the
# candidate's local coordinates, then persist the perforated candidate before
# measuring it. This keeps the save/reopen volume comparison meaningful.
motor_values = handle["components"]["front_acoustic_stack"]["components"]["motor"]["parameters"]
screw_centres = motor.fixing_pattern_centres(motor_values)
clearance_diameter = float(motor_values["hidden_screw_clearance_bore_diameter"])
full_cap_shape_local = full_cap_obj.Shape.copy()
for screw_x, screw_y in screw_centres:
    clearance_hole = Part.makeCylinder(
        clearance_diameter / 2.0, wall_thickness,
        App.Vector(
            screw_x, screw_y,
            float(cover_obj.Placement.Base.z) - wall_thickness
        ),
        App.Vector(0, 0, 1),
    )
    full_cap_shape_local = full_cap_shape_local.cut(clearance_hole)
full_cap_obj.Shape = full_cap_shape_local
doc.recompute()
full_cap_shape = global_shape(full_cap_obj)
if full_cap_shape.isNull() or not full_cap_shape.isValid():
    raise AssertionError("Complete two-bevel annular-cap candidate is invalid")
if len(full_cap_shape.Solids) != 1:
    raise AssertionError("Complete two-bevel annular-cap candidate is not one solid")

all_shapes = dict(global_shapes)
all_shapes["drawing_envelope_candidate"] = candidate_shape
all_shapes["two_bevel_thin_wall_candidate"] = wall_candidate_shape
all_shapes["two_bevel_full_cap_candidate"] = full_cap_shape
pairs = {}
names = list(all_shapes)
for i, first_name in enumerate(names):
    for second_name in names[i + 1:]:
        pairs[first_name + "__" + second_name] = pair_record(
            all_shapes[first_name], all_shapes[second_name]
        )
production_candidate = pairs["production_cover__two_bevel_full_cap_candidate"]
if production_candidate["minimum_distance_mm"] > 1e-7:
    raise AssertionError("Production cover does not coincide with the mitered two-bevel cap candidate")
if abs(production_candidate["common_volume_mm3"] - full_cap_shape.Volume) > max(1e-6, full_cap_shape.Volume * 1e-8):
    raise AssertionError("Production cover BRep differs from the mitered full-cap candidate volume")
if len(global_shapes["production_cover"].Solids) != 1:
    raise AssertionError("Production cover is not one connected solid")
cover_params = handle["components"]["aluminium_cover"]["parameters"]
front_params = handle["components"]["front_acoustic_stack"]["components"]["front_case"]["parameters"]
cover_placement = cover_obj.Placement
cover_height = float(cover_params["cover_height"])
cover_rear_reference_z = float(
    cover_placement.multVec(App.Vector(0, 0, -cover_height)).z
)
horn_mouth_z = float(horn_obj.Placement.Base.z)
protrusion = cover_rear_reference_z - horn_mouth_z
drawing_mouth_z = (
    float(front_params["flange_thickness"])
    + float(front_params["rear_depth_from_flange_rear"])
    - float(front_params["overall_depth_drawing"])
)

stage("record actual placements and interface relationships")
production_section = [
    (float(r), float(z))
    for r, z in handle["components"]["aluminium_cover"]["section_profile"]
]
profile_start, profile_end = production_section[0], production_section[-1]
inner_closure = {
    "start_rz_mm": [profile_end[0], profile_end[1]],
    "end_rz_mm": [profile_start[0], profile_start[1]],
    "length_mm": float(((profile_start[0] - profile_end[0]) ** 2
                         + (profile_start[1] - profile_end[1]) ** 2) ** 0.5),
    "status": "present_in_production_builder_section",
    "evidence": "builder-generated section boundary; 0.5 mm thickness remains provisional",
}
if abs(profile_start[0] - profile_end[0]) > 1e-9:
    raise AssertionError("Production cover section does not close at a common inner radius")
if abs(inner_closure["length_mm"] - wall_thickness) > 1e-7:
    raise AssertionError("Production cover inner-edge closure differs from its provisional wall parameter")

report = {
    "validation": "passed",
    "scope": "diagnostic measurements only; no fit/collision acceptance criteria",
    "production_section_topology": {
        "section_profile_rz_mm": [[r, z] for r, z in production_section],
        "inner_annular_edge_closure": inner_closure,
        "interpretation": "The current builder already closes the annular section at the inner radius. This records construction topology only; it does not establish that the closure or 0.5 mm wall matches the physical part or drawing intent.",
    },
    "coordinate_policy": "PartDesign::Body.Shape is already in placed assembly coordinates; standalone Part::Feature.Shape is transformed by its Placement exactly once.",
    "production_objects": {
        name: {
            "placement": placement_record(objects[name]),
            "global_brep": shape_record(global_shapes[name]),
        } for name in objects
    },
    "drawing_envelope_candidate": {
        "object": candidate_obj.Name,
        "stations_rz_mm": [[float(r), float(z)] for r, z in stations],
        "placement": placement_record(candidate_obj),
        "global_brep": shape_record(candidate_shape),
        "axial_offset_applied_once_mm": float(cover_obj.Placement.Base.z),
        "evidence_status": candidate_obj.EvidenceStatus,
    },
    "two_bevel_thin_wall_candidate": {
        "object": wall_candidate_obj.Name,
        "source_stations_rz_mm": [[float(r), float(z)] for r, z in profile_stations],
        "right_normal_offset_stations_rz_mm": [[float(r), float(z)] for r, z in wall_offset_stations],
        "wall_thickness_mm": wall_thickness,
        "wall_thickness_status": "provisional_placeholder",
        "global_brep": shape_record(wall_candidate_shape),
        "evidence_status": wall_candidate_obj.EvidenceStatus,
        "model_scope": "profile strip only; no inner annular cap closure assumed",
    },
    "two_bevel_full_cap_candidate": {
        "object": full_cap_obj.Name,
        "section_profile_rz_mm": [[float(r), float(z)] for r, z in full_cap_profile],
        "normal_offset_stations_rz_mm": [[float(r), float(z)] for r, z in full_cap_offset],
        "outer_corner_miter_station_rz_mm": [float(full_cap_offset[0][0]), float(full_cap_offset[0][1])],
        "wall_thickness_mm": wall_thickness,
        "wall_thickness_status": "provisional_placeholder",
        "inner_return": "existing builder's shallow inner return at -wall; no cup wall or independent base",
        "independent_candidate": False,
        "candidate_relationship": "Reconstructed from the same section and closure rules as the production builder; equality with production geometry is implementation parity, not independent drawing validation.",
        "global_brep": shape_record(full_cap_shape),
        "evidence_status": full_cap_obj.EvidenceStatus,
    },
    "pairwise_brep_relationships": pairs,
    "interface_interpretation_boundary": "Non-zero common volume between production cover and horn passage is a BRep intersection, not evidence of an accepted bond/contact interface. Zero common volume and near-zero distance between cover and flange indicate boundary proximity only; the intended physical mating/bonding surface remains unverified by the available drawing callouts.",
    "axial_datums": {
        "cover_rear_face_reference_z_mm": cover_rear_reference_z,
        "actual_horn_mouth_z_mm": horn_mouth_z,
        "actual_horn_mouth_protrusion_from_cover_reference_mm": protrusion,
        "user_confirmed_protrusion_mm": float(front_params["horn_protrusion_from_cover"]),
        "drawing_formula_mouth_z_mm": drawing_mouth_z,
        "actual_minus_drawing_formula_mouth_z_mm": horn_mouth_z - drawing_mouth_z,
        "front_case_placement": placement_record(case_obj),
    },
    "save_reopen": "pending",
}

output_dir = os.environ.get("FREECAD_BUILD_DIR", os.path.join(os.getcwd(), "build"))
os.makedirs(output_dir, exist_ok=True)
fcstd = os.path.join(output_dir, "FT17H_cover_interface_diagnostic.FCStd")
report_path = os.path.join(output_dir, "cover-interface-diagnostic-report.json")
doc.recompute()
doc.saveAs(fcstd)
doc_name = doc.Name
App.closeDocument(doc_name)

stage("reopen diagnostic document and verify candidate persistence")
reopened = App.openDocument(fcstd)
for name in ("AluminiumCover", "MountingFlange", "TractrixHorn",
             "DrawingCoverEnvelopeCandidate", "TwoBevelThinWallCandidate", "TwoBevelFullCapCandidate"):
    obj = reopened.getObject(name)
    if obj is None or obj.Shape.isNull() or not obj.Shape.isValid():
        raise AssertionError("Save/reopen lost or invalidated {}".format(name))
persisted_candidate = reopened.getObject("DrawingCoverEnvelopeCandidate")
if abs(float(global_shape(persisted_candidate).Volume) -
       report["drawing_envelope_candidate"]["global_brep"]["volume_mm3"]) > 1e-7:
    raise AssertionError("Drawing-envelope candidate volume changed after save/reopen")
persisted_wall = reopened.getObject("TwoBevelThinWallCandidate")
if persisted_wall is None or persisted_wall.Shape.isNull() or not persisted_wall.Shape.isValid():
    raise AssertionError("Save/reopen lost or invalidated the thin-wall candidate")
if abs(float(global_shape(persisted_wall).Volume) - wall_candidate_shape.Volume) > 1e-7:
    raise AssertionError("Thin-wall candidate volume changed after save/reopen")
report["save_reopen"] = "passed"
report["persisted_two_bevel_candidate"] = shape_record(global_shape(persisted_wall))
persisted_cap = reopened.getObject("TwoBevelFullCapCandidate")
if persisted_cap is None or persisted_cap.Shape.isNull() or not persisted_cap.Shape.isValid():
    raise AssertionError("Save/reopen lost or invalidated the full cap candidate")
if abs(float(global_shape(persisted_cap).Volume) - full_cap_shape.Volume) > 1e-7:
    raise AssertionError("Full cap candidate volume changed after save/reopen")
report["persisted_two_bevel_full_cap_candidate"] = shape_record(global_shape(persisted_cap))
report["persisted_candidate"] = shape_record(global_shape(persisted_candidate))
with open(report_path, "w") as stream:
    json.dump(report, stream, indent=2, sort_keys=True)
App.closeDocument(reopened.Name)
print("FT17H cover-interface diagnostic: PASS", flush=True)
