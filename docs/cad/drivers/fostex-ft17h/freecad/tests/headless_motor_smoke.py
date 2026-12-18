"""Headless FreeCAD smoke test for the FT17H motor builder.

Run with the FreeCAD-bundled Python interpreter, e.g. freecadcmd.
This validates kernel execution and shape construction, not physical correctness.
"""
import json
import math
import os
import sys

FREECAD_PYTHON = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "python"))
if FREECAD_PYTHON not in sys.path:
    sys.path.insert(0, FREECAD_PYTHON)

import FreeCAD as App
import Part
from ft17h.components import motor, carrier_surround, fasteners

doc = App.newDocument("FT17H_Headless_Motor_CI")
handle = motor.build(doc, context={})
doc.recompute()
surround_handle = carrier_surround.build(doc, motor_parameters=handle['parameters'], context={})
fastener_handle = fasteners.build(
    doc, parameters={"motor_parameters": handle["parameters"]}, context={}
)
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
# Verify that both semicircular cuts materially affect the carrier ring,
# rather than only checking that the two builders return matching metadata.
interface = surround_handle['motor_interface']
expected_surround_volume = (
    math.pi * (interface['carrier_recess_outer_radius'] ** 2
               - interface['carrier_recess_inner_radius'] ** 2)
    * surround_handle['parameters']['axial_thickness']
    - interface['lead_relief_count'] * 0.5 * math.pi
      * interface['lead_relief_semicircle_radius'] ** 2
      * surround_handle['parameters']['axial_thickness']
)
if abs(float(surround.Shape.Volume) - expected_surround_volume) > 1e-5:
    raise AssertionError('Carrier surround volume does not match annulus minus two C/D semicircular cuts')

# At the common local origin the surround should occupy the motor's annular
# locating recess without volumetric interference. This is a component-interface
# check; assembly-level placement still requires separate validation.
seating_overlap = surround.Shape.common(handle['objects']['front_plate'].Shape)
if seating_overlap.Volume > 1e-5:
    raise AssertionError('Carrier surround intersects motor front plate in the shared recess datum')

# Diagnose the two-solid front plate against the separately modelled pole piece.
# Record common volumes per plate solid; do not fuse/cut until material ownership
# is resolved from evidence.
pole_overlap_by_plate_solid = [
    float(solid.common(handle['objects']['pole_piece'].Shape).Volume)
    for solid in handle['objects']['front_plate'].Shape.Solids
]

# The front plate must now be a single through-bored solid. The pole piece is
# radially separated by the derived clearance and terminates at the plate's
# inner-face datum; no volumetric intersection is permitted.
front_plate = handle['objects']['front_plate']
pole_piece = handle['objects']['pole_piece']
# A single solid alone does not prove a through-bore. Confirm the centreline
# is outside front-plate material near both axial faces.
for bore_probe_z in (0.1, handle['parameters']['front_plate_depth'] - 0.1):
    if front_plate.Shape.isInside(App.Vector(0, 0, bore_probe_z), 1e-7, True):
        raise AssertionError('Front-plate bore is not open through both axial faces')
front_plate_pole_overlap = front_plate.Shape.common(pole_piece.Shape)
if front_plate_pole_overlap.Volume > 1e-5:
    raise AssertionError('Pole piece intersects front plate material')
if len(front_plate.Shape.Solids) != 1:
    raise AssertionError('Front plate should be one solid with a through-bore, not a central island')
if abs(pole_piece.Shape.BoundBox.ZMax - handle['parameters']['front_plate_depth']) > 1e-7:
    raise AssertionError('Pole-piece top does not terminate at the front plate inner-face datum')
expected_bore_id = (
    handle['parameters']['pole_piece_od']
    + 2.0 * handle['parameters']['magnetic_gap_radial_clearance'])
if abs(handle['parameters']['gap_outer_id'] - expected_bore_id) > 1e-9:
    raise AssertionError('Front-plate bore ID is not derived from pole OD and single radial clearance')
# The three concealed Phillips screws retain the original image-registered
# three-point pattern (derived relative to four drawing-defined Ø76 PCD
# flange holes). Keep these positions independent of screw axial orientation.
motor_values = handle["parameters"]
concealed_centres = motor.hidden_screw_centres(motor_values)
registered_centres = motor.fixing_pattern_centres(motor_values)
if len(concealed_centres) != 3 or concealed_centres != registered_centres:
    raise AssertionError("Concealed screws do not use the authoritative three-point flange-registered pattern")
if abs(motor_values["hidden_screw_pattern_radius"] - 24.7) > 1e-9:
    raise AssertionError("Concealed motor screws are not on the original 24.7 mm flange-referenced image radius")
if abs(motor_values["fixing_pattern_phase"] - 90.0) > 1e-9:
    raise AssertionError("Motor screws must align with the phase-plug arm at +Y / 12 o'clock")
front_plate_depth = float(motor_values["front_plate_depth"])
pilot_diameter = float(motor_values["hidden_screw_thread_minor_diameter"])
thread_engagement = float(motor_values["hidden_screw_thread_engagement"])
head_height = float(motor_values["hidden_screw_head_height"])
under_head_length = float(motor_values["hidden_screw_length"])
for x, y in concealed_centres:
    # The motor face owns a blind threaded-pilot representation opening from
    # its front (+Z rearward) face. Head counterbores belong to the cone.
    for pilot_probe_z in (0.1, thread_engagement - 0.1):
        if front_plate.Shape.isInside(App.Vector(x, y, pilot_probe_z), 1e-7, True):
            raise AssertionError("Blind motor-front threaded pilot is obstructed")
    if not front_plate.Shape.isInside(
        App.Vector(x, y, thread_engagement + 0.1), 1e-7, True
    ):
        raise AssertionError("Motor-front threaded pilot is not blind at its specified depth")
    pilot_wall_probe = App.Vector(
        x + pilot_diameter * 0.6, y, thread_engagement / 2.0
    )
    if not front_plate.Shape.isInside(pilot_wall_probe, 1e-7, True):
        raise AssertionError("Blind motor-front pilot exceeds its candidate minor diameter")

# Standalone screw solids retain a simple local head-at-origin / shank-+Z
# convention. The top-level assembly applies the cone-owned seat placement and
# derives the installed length; no host counterbore is represented here.
fastener_object = fastener_handle["object"]
fastener_shape = fastener_object.Shape
if not fastener_shape.isValid() or len(fastener_shape.Solids) != 3:
    raise AssertionError("Three valid concealed Phillips screw solids are required")
screw_solid_centres = []
for solid in fastener_shape.Solids:
    bounds = solid.BoundBox
    if abs(float(bounds.ZMin)) > 1e-7:
        raise AssertionError("Phillips head outer face must start at the local cone-seat datum")
    if abs(float(bounds.ZMax) - (head_height + under_head_length)) > 1e-7:
        raise AssertionError("Phillips shank must extend rearward (+Z) from the head bearing plane")
    screw_solid_centres.append((float(bounds.Center.x), float(bounds.Center.y)))
for expected in concealed_centres:
    if not any(math.hypot(actual[0] - expected[0], actual[1] - expected[1]) <= 1e-7
               for actual in screw_solid_centres):
        raise AssertionError("A concealed screw solid is not at its corresponding original flange-registered motor seat")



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
persisted_objects = {}
for object_name in ('MotorFrontPlate', 'MotorPolePieceEnvelope', 'MotorMagneticGapVoid', 'CardboardCarrierSurround', 'MotorHiddenPhillipsScrews'):
    obj = reopened.getObject(object_name)
    if obj is None or obj.Shape.isNull() or not obj.Shape.isValid():
        raise AssertionError('Saved document did not preserve valid {}'.format(object_name))
    persisted_objects[object_name] = obj

# Re-check critical motor interfaces against the reopened document. Source
# document wrappers are invalid after closeDocument() and must not be reused.
persisted_front_plate = persisted_objects['MotorFrontPlate'].Shape
persisted_pole_piece = persisted_objects['MotorPolePieceEnvelope'].Shape
pilot_probe_x, pilot_probe_y = concealed_centres[0]
for pilot_probe_z in (0.1, handle['parameters']['hidden_screw_thread_engagement'] - 0.1):
    if persisted_front_plate.isInside(
        App.Vector(pilot_probe_x, pilot_probe_y, pilot_probe_z), 1e-7, True
    ):
        raise AssertionError('Reopened motor-front blind threaded pilot is obstructed')
if not persisted_front_plate.isInside(
    App.Vector(
        pilot_probe_x, pilot_probe_y,
        handle['parameters']['hidden_screw_thread_engagement'] + 0.1
    ),
    1e-7, True
):
    raise AssertionError('Reopened motor-front pilot is not blind at its specified depth')
persisted_common = persisted_front_plate.common(persisted_pole_piece)
if len(persisted_front_plate.Solids) != 1:
    raise AssertionError('Reopened front plate did not preserve its single-solid through-bore topology')
if persisted_common.Volume > 1e-5:
    raise AssertionError('Reopened pole piece intersects front plate material')
persisted_pole_top_z = float(persisted_pole_piece.BoundBox.ZMax)
if abs(persisted_pole_top_z - handle['parameters']['front_plate_depth']) > 1e-7:
    raise AssertionError('Reopened pole-piece top does not preserve the front-plate inner-face datum')

report = {
    "freecad_version": getattr(App, "Version", lambda: ["unknown"])(),
    "component": handle["component_id"],
    "objects": records,
    "carrier_surround_solids": surround_solid_count,
    "carrier_surround_volume_mm3": surround_volume,
    "carrier_surround_expected_volume_mm3": float(expected_surround_volume),
    "carrier_surround_motor_front_plate_common_volume_mm3": float(seating_overlap.Volume),
    "front_plate_solid_pole_piece_overlap_mm3": pole_overlap_by_plate_solid,
    "front_plate_pole_piece_common_volume_mm3": float(front_plate_pole_overlap.Volume),
    "front_plate_solids_after_blind_thread_pilots": len(persisted_front_plate.Solids),
    "concealed_motor_screw_seat_count": len(concealed_centres),
    "concealed_motor_screw_pattern_radius_mm": float(motor_values["fixing_pattern_radius"]),
    "concealed_motor_screw_pattern_phase_deg_plus_y_up": float(motor_values["fixing_pattern_phase"]),
    "concealed_motor_screw_centres_motor_local_xy_mm": [
        [float(x), float(y)] for x, y in concealed_centres
    ],
    "concealed_motor_screw_pattern_source": "Three larger front-case apertures registered to four drawing-defined flange holes on Ø76 PCD; image-derived preliminary",
    "central_7_1mm_drawing_datum_is_not_screw_pattern": True,
    "concealed_motor_screw_candidate": "Phillips crosshead M2.5 envelope; provisional",
    "concealed_motor_screw_counterbore_entry_face": "front-case conical transition; seat datum is flange-owned",
    "concealed_motor_screw_axis_direction": "+Z rearward from cone into motor-front receiver",
    "concealed_motor_screw_head_z_mm": [0.0, float(head_height)],
    "concealed_motor_screw_shank_z_mm": [float(head_height), float(head_height + under_head_length)],
    "concealed_motor_screw_counterbore_diameter_mm": float(motor_values["hidden_screw_counterbore_diameter"]),
    "concealed_motor_screw_counterbore_depth_mm": float(motor_values["hidden_screw_counterbore_depth"]),
    "concealed_motor_screw_under_head_length_mm": float(motor_values["hidden_screw_length"]),
    "concealed_motor_screw_through_bores_open": False,
    "motor_front_threaded_pilots_blind": True,
    "motor_front_blind_thread_pilot_diameter_mm": float(pilot_diameter),
    "motor_front_blind_thread_engagement_mm": float(thread_engagement),
    "concealed_motor_screw_shanks_run_forward": False,
    "through_bore_open_at_both_axial_faces": True,
    "pole_piece_top_z_mm": persisted_pole_top_z,
    "reopened_front_plate_pole_piece_common_volume_mm3": float(persisted_common.Volume),
    "front_plate_inner_face_z_mm": float(handle['parameters']['front_plate_depth']),
    "magnetic_gap_radial_clearance_mm": float(handle['parameters']['magnetic_gap_radial_clearance']),
    "derived_front_plate_bore_id_mm": float(handle['parameters']['gap_outer_id']),
    "pole_piece_physical_role": "separate CAD component; integral member of magnetic motor assembly",
    "motor_surround_angles_match": motor_angles == surround_angles,
    "motor_surround_tangent_datums_match": motor_datums == surround_datums,
    "motor_front_plate_topology_review": {"solid_count": front_plate_solid_count, "status": "through-bore; pole-piece non-overlap and axial termination asserted"},
    "save_reopen": "passed",
    "cd_tangent_points_on_A_mm": datum_points,
    "validation": "passed",
    "scope": "motor builder smoke test; not physical or full-assembly validation",
}
output_dir = os.environ.get("FREECAD_BUILD_DIR", os.path.join(os.getcwd(), "build"))
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "motor-validation-report.json"), "w") as stream:
    json.dump(report, stream, indent=2, sort_keys=True)

App.closeDocument(reopened.Name)
# The original document was already closed before reopening; do not reuse
# its invalidated Python wrapper or attempt to close it a second time.
print('FT17H headless motor + carrier-surround smoke test: PASS')
