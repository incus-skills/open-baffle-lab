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
from ft17h.assembly.driver import build


def stage(message):
    print("FT17H cover-interface diagnostic: {}".format(message), flush=True)


def global_shape(obj):
    shape = obj.Shape.copy()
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

all_shapes = dict(global_shapes)
all_shapes["drawing_envelope_candidate"] = candidate_shape
pairs = {}
names = list(all_shapes)
for i, first_name in enumerate(names):
    for second_name in names[i + 1:]:
        pairs[first_name + "__" + second_name] = pair_record(
            all_shapes[first_name], all_shapes[second_name]
        )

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
report = {
    "validation": "passed",
    "scope": "diagnostic measurements only; no fit/collision acceptance criteria",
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
    "pairwise_brep_relationships": pairs,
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
             "DrawingCoverEnvelopeCandidate"):
    obj = reopened.getObject(name)
    if obj is None or obj.Shape.isNull() or not obj.Shape.isValid():
        raise AssertionError("Save/reopen lost or invalidated {}".format(name))
persisted_candidate = reopened.getObject("DrawingCoverEnvelopeCandidate")
if abs(float(global_shape(persisted_candidate).Volume) -
       report["drawing_envelope_candidate"]["global_brep"]["volume_mm3"]) > 1e-7:
    raise AssertionError("Drawing-envelope candidate volume changed after save/reopen")
report["save_reopen"] = "passed"
report["persisted_candidate"] = shape_record(global_shape(persisted_candidate))
with open(report_path, "w") as stream:
    json.dump(report, stream, indent=2, sort_keys=True)
App.closeDocument(reopened.Name)
print("FT17H cover-interface diagnostic: PASS", flush=True)
