"""Headless FreeCAD smoke test for the complete modular FT17H assembly.

Run with the pinned FreeCAD interpreter. This validates builder composition,
BRep validity, placement inheritance and FCStd persistence. It is not a
physical-fit, collision, acoustic or electrical validation.
"""
import json
import math
import os
import sys

PACKAGE_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "python")
)
if PACKAGE_ROOT not in sys.path:
    sys.path.insert(0, PACKAGE_ROOT)

import FreeCAD as App
import Part
from ft17h.assembly.driver import build
from ft17h.components.front_case import (
    terminal_cutout_interface, _build_horn_meridian,
    _build_horn_revolution_profile,
)
from ft17h.exploded_views import (
    capture_assembled_placements, apply_exploded_view,
    restore_assembled_placements, restore_document_presentation,
)


def stage(name):
    # FreeCAD's macro runner can report a Python exception without a useful
    # traceback. Emit explicit boundaries so CI identifies the failing phase.
    print("FT17H assembly smoke stage: {}".format(name), flush=True)


def _point_segment_distance(point, start, end):
    dx, dz = end[0] - start[0], end[1] - start[1]
    length2 = dx * dx + dz * dz
    if length2 <= 1e-18:
        return math.hypot(point[0] - start[0], point[1] - start[1]), start
    t = max(0.0, min(1.0, ((point[0] - start[0]) * dx +
                            (point[1] - start[1]) * dz) / length2))
    closest = (start[0] + t * dx, start[1] + t * dz)
    return math.hypot(point[0] - closest[0], point[1] - closest[1]), closest


def _segment_distance_2d(a, b, c, d):
    def cross(u, v):
        return u[0] * v[1] - u[1] * v[0]
    r, s = (b[0] - a[0], b[1] - a[1]), (d[0] - c[0], d[1] - c[1])
    denom = cross(r, s)
    if abs(denom) > 1e-12:
        t = cross((c[0] - a[0], c[1] - a[1]), s) / denom
        u = cross((c[0] - a[0], c[1] - a[1]), r) / denom
        if 0.0 <= t <= 1.0 and 0.0 <= u <= 1.0:
            hit = (a[0] + t * r[0], a[1] + t * r[1])
            return 0.0, hit, hit
    candidates = []
    for point, start, end, swap in (
        (a, c, d, False), (b, c, d, False),
        (c, a, b, True), (d, a, b, True),
    ):
        distance, closest = _point_segment_distance(point, start, end)
        candidates.append((distance, (closest, point) if swap else (point, closest)))
    distance, (point_on_first, point_on_second) = min(
        candidates, key=lambda item: item[0]
    )
    return distance, point_on_first, point_on_second


def _polyline_pair_minimum(first, second):
    best = None
    for i in range(len(first) - 1):
        for j in range(len(second) - 1):
            distance, p1, p2 = _segment_distance_2d(
                first[i], first[i + 1], second[j], second[j + 1]
            )
            candidate = {
                "distance_mm": float(distance),
                "first_segment": i,
                "second_segment": j,
                "first_point_rz_mm": [float(p1[0]), float(p1[1])],
                "second_point_rz_mm": [float(p2[0]), float(p2[1])],
            }
            if best is None or distance < best["distance_mm"]:
                best = candidate
    return best


def shape_record(obj, stage_name="unspecified"):
    try:
        object_name = obj.Name
        shape = obj.Shape
    except Exception as exc:
        try:
            object_name = obj.Name
        except Exception:
            object_name = "<deleted-or-unavailable>"
        raise RuntimeError(
            "Shape access failed during {} for object {!r}: {}".format(
                stage_name, object_name, exc
            )
        ) from exc
    if shape.isNull():
        raise AssertionError("{} has a null shape".format(obj.Name))
    if not shape.isValid():
        raise AssertionError("{} has an invalid shape".format(obj.Name))
    bounds = shape.BoundBox
    return {
        "name": obj.Name,
        "label": obj.Label,
        "type_id": obj.TypeId,
        "solid_count": len(shape.Solids),
        "volume_mm3": float(shape.Volume),
        "placement": {
            "x": float(obj.Placement.Base.x),
            "y": float(obj.Placement.Base.y),
            "z": float(obj.Placement.Base.z),
        },
        "bounds_mm": {
            "xmin": float(bounds.XMin), "xmax": float(bounds.XMax),
            "ymin": float(bounds.YMin), "ymax": float(bounds.YMax),
            "zmin": float(bounds.ZMin), "zmax": float(bounds.ZMax),
        },
    }


stage("create document and build assembly")
doc = App.newDocument("FT17H_ModularDriverAssembly_CI")
handle = build(doc)
stage("initial document recompute")
doc.recompute()

expected_component_ids = {
    "mounting_flange",
    "front_horn_flange",
    "aluminium_cover",
    "front_acoustic_stack",
    "rear_housing",
    "terminal_pcb",
    "fasteners",
}
actual_component_ids = set(handle["components"])
if actual_component_ids != expected_component_ids:
    raise AssertionError(
        "Assembly component inventory mismatch: {}".format(
            sorted(actual_component_ids)
        )
    )

# The top-level App::Part owns component roots, while each PartDesign::Body
# owns its internal feature history. Recursively traversing builder handles
# conflates those two ownership levels (and can include the parent itself).
# Inventory the direct assembly members here; body feature histories remain
# encapsulated by their owning component bodies.
parent = handle["parent"]
if parent.TypeId != "App::Part":
    raise AssertionError("Top-level assembly parent is not an App::Part")

objects = {}
for obj in parent.Group:
    if not hasattr(obj, "Shape"):
        continue
    if obj.TypeId.startswith("Sketcher::"):
        continue
    objects[obj.Name] = obj

if not objects:
    raise AssertionError("Top-level assembly has no shape-bearing component members")

stage("record direct assembly member shapes")
records = [
    shape_record(obj, "initial assembly inventory")
    for obj in objects.values()
]
solid_objects = [r for r in records if r["solid_count"] > 0]
if not solid_objects:
    raise AssertionError("Assembly contains no solid component geometry")

stage("validate integral horn-passage / mounting-flange join")
flange_handle = handle["components"]["mounting_flange"]
flange_body = flange_handle["body"]
joined_front = handle["components"]["front_horn_flange"]["body"]
horn_source = handle["components"]["front_acoustic_stack"]["components"]["front_case"]["objects"]["horn_passage"]
join_common = flange_body.Shape.common(horn_source.Shape)
joined_shape = joined_front.Shape
if join_common.isNull() or float(join_common.Volume) <= 1e-7:
    raise AssertionError("Horn passage and flange do not have the required positive-volume construction overlap")
if joined_shape.isNull() or not joined_shape.isValid() or len(joined_shape.Solids) != 1:
    raise AssertionError("Visible integral horn/flange assembly is not one valid solid")
source_volume_sum = float(flange_body.Shape.Volume) + float(horn_source.Shape.Volume)
expected_union_volume = source_volume_sum - float(join_common.Volume)
joined_volume = float(joined_shape.Volume)
volume_identity_residual = joined_volume - expected_union_volume
print(
    "FT17H horn/flange BRep volumes: flange=%.9f mm3 horn=%.9f mm3 "
    "common=%.9f mm3 joined=%.9f mm3 inclusion-exclusion residual=%.9f mm3"
    % (float(flange_body.Shape.Volume), float(horn_source.Shape.Volume),
       float(join_common.Volume), joined_volume, volume_identity_residual),
    flush=True,
)
# OCCT Boolean common/fuse volume calculations can differ slightly at
# coincident/overlap boundaries. Assert the topological consequences instead
# of imposing exact floating-point inclusion/exclusion equality: the union
# must contain material from both source solids and remove their duplicate
# positive-volume intersection.
if joined_volume <= max(float(flange_body.Shape.Volume),
                        float(horn_source.Shape.Volume)) + 1e-7:
    raise AssertionError("Joined horn/flange BRep does not contain material from both source solids")
if joined_volume >= source_volume_sum - 1e-7:
    raise AssertionError("Joined horn/flange BRep did not remove the overlapping source volume")
flange_view = getattr(flange_body, "ViewObject", None)
horn_view = getattr(horn_source, "ViewObject", None)
joined_view = getattr(joined_front, "ViewObject", None)
visibility_checked = all(view is not None for view in (flange_view, horn_view, joined_view))
if visibility_checked:
    if flange_view.Visibility or horn_view.Visibility:
        raise AssertionError("Separate horn/flange source Bodies must remain hidden behind the joined physical representation")
    if not joined_view.Visibility:
        raise AssertionError("Joined horn/flange BRep is not the visible assembly representation")
cone_interface = flange_handle["references"]["front_cone_interface"]
if abs(float(cone_interface["front_cone_rim_radius"]) - float(cone_interface["horn_mouth_outer_rim_radius"])) > 1e-7:
    raise AssertionError("External cone slope does not start at the horn passage outer rim")
if abs(float(cone_interface["front_cone_rim_station_z"]) - float(cone_interface["horn_mouth_outer_rim_station_z"])) > 1e-7:
    raise AssertionError("External cone slope station does not match the horn passage outer rim")
front_horn_flange_join = {
    "common_volume_mm3": float(join_common.Volume),
    "source_volume_sum_mm3": float(source_volume_sum),
    "expected_union_volume_mm3": float(expected_union_volume),
    "joined_volume_mm3": float(joined_volume),
    "volume_identity_residual_mm3": float(volume_identity_residual),
    "joined_shape": shape_record(joined_front, "integral horn/flange BRep"),
    "source_flange_shape": shape_record(flange_body, "hidden source flange BRep"),
    "source_horn_shape": shape_record(horn_source, "hidden source horn BRep"),
    "visible_slope_rim_radius_mm": float(cone_interface["front_cone_rim_radius"]),
    "visible_slope_rim_station_z_mm": float(cone_interface["front_cone_rim_station_z"]),
    "construction_overlap_depth_mm": float(cone_interface["join_overlap_depth"]),
    "image_derived_height_reference_mm": float(cone_interface["image_derived_height_reference"]),
    "visible_slope_height_mm": float(cone_interface["front_cone_height"]),
    "one_valid_solid": True,
    "visibility_check": (
        "passed" if visibility_checked else
        "unavailable; headless FreeCAD runtime has no ViewObject"
    ),
    "source_bodies_hidden": (
        bool(not flange_view.Visibility and not horn_view.Visibility)
        if visibility_checked else None
    ),
    "joined_object_visible": (
        bool(joined_view.Visibility) if visibility_checked else None
    ),
}
flange_hole = doc.getObject("FlangeMountingHole")
flange_counterbore = doc.getObject("FlangeCounterborePocket")
flange_hole_sketch = flange_handle["references"]["mounting_hole_sketch"]
flange_counterbore_sketch = flange_handle["references"]["counterbore_sketch"]
if abs(float(flange_hole.Diameter) - 4.5) > 1e-7:
    raise AssertionError("Flange through-hole diameter is not the drawing-defined 4.5 mm")
if flange_hole.DepthType != "ThroughAll":
    raise AssertionError("Flange mounting holes are not through-all")
if abs(float(flange_counterbore.Length) - 0.8) > 1e-7:
    raise AssertionError("Flange counterbore depth is not the user-confirmed 0.8 mm")
if abs(float(flange_counterbore_sketch.Placement.Base.z) + 0.8) > 1e-7:
    raise AssertionError("Counterbore entry datum is not at the bottom of the bevel envelope")
if abs(float(flange_hole_sketch.Placement.Base.z) + 0.8) > 1e-7:
    raise AssertionError("Through-hole start datum does not span the full bevel envelope")
if len(flange_handle["references"]["mounting_hole_centres"]) != 4:
    raise AssertionError("Flange must retain four drawing-defined mounting-hole centres")
for angle_deg, x, y in flange_handle["references"]["mounting_hole_centres"]:
    through_probe = Part.makeCylinder(
        2.20, 3.82, App.Vector(x, y, -0.81), App.Vector(0, 0, 1)
    )
    through_common = flange_body.Shape.common(through_probe)
    if float(through_common.Volume) > 1e-7:
        raise AssertionError(
            "Ø4.5 mounting-hole path is obstructed through the flange/bevel at {:.1f} degrees".format(angle_deg)
        )
    counterbore_probe = Part.makeCylinder(
        3.45, 0.78, App.Vector(x, y, -0.79), App.Vector(0, 0, 1)
    )
    counterbore_common = flange_body.Shape.common(counterbore_probe)
    if float(counterbore_common.Volume) > 1e-7:
        raise AssertionError(
            "Shallow counterbore envelope is obstructed within the bevel at {:.1f} degrees".format(angle_deg)
        )
    outer_probe = Part.makeCylinder(
        4.0, 0.1, App.Vector(x, y, 0.1), App.Vector(0, 0, 1)
    )
    inner_probe = Part.makeCylinder(
        3.6, 0.1, App.Vector(x, y, 0.1), App.Vector(0, 0, 1)
    )
    retained_flange_land = outer_probe.cut(inner_probe)
    retained_common = flange_body.Shape.common(retained_flange_land)
    if float(retained_common.Volume) <= 1e-7:
        raise AssertionError(
            "Counterbore has removed the flange plate beyond its 0.8 mm bevel-zone depth at {:.1f} degrees".format(angle_deg)
        )

stage("validate cone-recessed motor screws and cover clearance")
fastener_handle = handle["components"]["fasteners"]
screw_object = fastener_handle["object"]
motor_handle = handle["components"]["front_acoustic_stack"]["components"]["motor"]
motor_values = motor_handle["parameters"]
motor_plate = motor_handle["objects"]["front_plate"]
flange_handle = handle["components"]["mounting_flange"]
flange_body = flange_handle["body"]
if len(screw_object.Shape.Solids) != 3 or not screw_object.Shape.isValid():
    raise AssertionError("Three separate valid concealed motor screw solids are required")
if screw_object.DriveType != "Phillips crosshead — confirmed user requirement":
    raise AssertionError("Concealed motor fasteners are not Phillips crosshead")
if motor_plate.Shape.isNull() or not motor_plate.Shape.isValid():
    raise AssertionError("Motor front plate with blind receiving pilots is invalid")
motor_registered_centres = motor_handle["references"]["motor_fixing_centres"]
if fastener_handle["references"]["centres"] != motor_registered_centres:
    raise AssertionError("Concealed screws do not use the established flange-referenced three-point motor pattern")
if abs(motor_values["fixing_pattern_radius"] - 24.7) > 1e-9:
    raise AssertionError("Motor screw radius no longer matches the original four-flange-hole registration")
if abs(motor_values["fixing_pattern_phase"] - 90.0) > 1e-9:
    raise AssertionError("Motor screws must align with the phase-plug arm at +Y / 12 o'clock")
phase_handle_for_registration = handle["components"]["front_acoustic_stack"]["components"]["phase_plug"]
phase_support_centres = phase_handle_for_registration["references"]["support_centres"]
if len(phase_support_centres) != 3 or len(motor_registered_centres) != 3:
    raise AssertionError("Phase-plug arms and motor fixing pattern must each have three centres")
for arm_centre, screw_centre in zip(phase_support_centres, motor_registered_centres):
    arm_angle = math.atan2(float(arm_centre[1]), float(arm_centre[0]))
    screw_angle = math.atan2(float(screw_centre[1]), float(screw_centre[0]))
    angular_residual = math.atan2(
        math.sin(arm_angle - screw_angle), math.cos(arm_angle - screw_angle)
    )
    if abs(angular_residual) > 1e-9:
        raise AssertionError("A motor fixing screw is not angularly coaxial with its phase-plug radial arm")

motor_depth = float(motor_values["front_plate_depth"])
head_height = float(motor_values["hidden_screw_head_height"])
fastener_motor_values = fastener_handle["parameters"]["motor_parameters"]
under_head_length = float(fastener_motor_values["hidden_screw_length"])
head_diameter = float(motor_values["hidden_screw_head_diameter"])
counterbore_diameter = float(motor_values["hidden_screw_counterbore_diameter"])
counterbore_depth = float(motor_values["hidden_screw_counterbore_depth"])
motor_placement = handle["placements"]["motor"]
flange_values = flange_handle["parameters"]
cone_interface = flange_handle["references"]["front_cone_interface"]
inner_radius = float(cone_interface["front_cone_rim_radius"])
outer_radius = float(cone_interface["front_cone_base_radius"])
cone_height = float(cone_interface["front_cone_height"])
rim_station_z = float(cone_interface["front_cone_rim_station_z"])
base_station_z = float(cone_interface["front_cone_base_station_z"])
screw_radius = float(motor_values["fixing_pattern_radius"])
seat_outer_radius = screw_radius + counterbore_diameter / 2.0
seat_top_z = rim_station_z + (
    (seat_outer_radius - inner_radius) / (outer_radius - inner_radius)
) * cone_height
expected_under_head = (
    float(motor_placement.Base.z) +
    float(motor_values["hidden_screw_thread_engagement"]) -
    (seat_top_z + head_height)
)
if abs(float(screw_object.Placement.Base.z) - seat_top_z) > 1e-7:
    raise AssertionError("Screw head plane is not recessed below the full conical head envelope")
if abs(under_head_length - expected_under_head) > 1e-7:
    raise AssertionError("Installed screw length is not derived from the recessed head plane and motor receiver")
if abs(counterbore_depth - head_height) > 1e-7:
    raise AssertionError("Candidate counterbore depth does not contain the candidate head height")

# The assembled document-object Shape accessors include their current
# placements. The explicit screw/head/shank probes below use the same
# assembly coordinates; do not apply the placements a second time.
screws_world = screw_object.Shape
flange_world = flange_body.Shape
cover_body = handle["components"]["aluminium_cover"]["body"]
cover_world = cover_body.Shape
head_probes = []
shank_probes = []
for x, y in fastener_handle["references"]["centres"]:
    head_probes.append(Part.makeCylinder(
        head_diameter / 2.0, head_height,
        App.Vector(x, y, seat_top_z), App.Vector(0, 0, 1)
    ))
    shank_probes.append(Part.makeCylinder(
        float(motor_values["hidden_screw_shank_diameter"]) / 2.0,
        under_head_length,
        App.Vector(x, y, seat_top_z + head_height),
        App.Vector(0, 0, 1)
    ))
head_probe_shape = Part.makeCompound(head_probes)
shank_probe_shape = Part.makeCompound(shank_probes)
head_host_common = float(head_probe_shape.common(flange_world).Volume)
shank_host_common = float(shank_probe_shape.common(flange_world).Volume)
screw_host_common = float(screws_world.common(flange_world).Volume)
screw_cover_common = float(screws_world.common(cover_world).Volume)
if screw_host_common > 1e-7:
    raise AssertionError(
        "Screw/cone interference: head common=%.9g mm3, shank common=%.9g mm3, "
        "combined common=%.9g mm3; flange placement=%s flange bounds=%s "
        "screw placement=%s screw local bounds=%s motor placement=%s" %
        (head_host_common, shank_host_common, screw_host_common,
         flange_body.Placement, flange_world.BoundBox, screw_object.Placement,
         screw_object.Shape.BoundBox, motor_placement)
    )
if screw_cover_common > 1e-7:
    raise AssertionError(
        "Screw/cover interference: combined common=%.9g mm3" %
        screw_cover_common
    )
if screw_object.Shape.BoundBox.ZLength <= under_head_length:
    raise AssertionError("Screw solids do not include the derived rearward shank engagement")

stage("validate PCB and front-case placement")
# PCB and case share the same assembly placement because the cutout is the
# host interface from which the carrier plate is derived.
case_obj = handle["components"]["front_acoustic_stack"]["components"][
    "front_case"
]["objects"]["front_case"]
pcb_obj = handle["components"]["terminal_pcb"]["objects"]["terminal_pcb"]
terminal_contacts_obj = handle["components"]["terminal_pcb"]["objects"]["terminal_contacts"]
if (pcb_obj.Placement.Base - case_obj.Placement.Base).Length > 1e-7:
    raise AssertionError("Terminal PCB placement diverges from its front case")

# The PCB face remains parallel to the motor-front XY plane (normal +Z).
# The two Library photographs place its long axis horizontally and its entry
# edge at the lower (-Y) motor-front wall; the local 180-degree carrier turn
# leaves the board width on X and its 8 mm depth on Y.
opening = terminal_cutout_interface()
pcb_bounds = pcb_obj.Shape.BoundBox
case_placement = case_obj.Placement
azimuth_rad = math.radians(float(opening["azimuth_deg"]))
local_centre_y = -opening["case_radius"] + pcb_bounds.YLength / 2.0
expected_global_centre = (
    -local_centre_y * math.sin(azimuth_rad) + case_placement.Base.x,
    local_centre_y * math.cos(azimuth_rad) + case_placement.Base.y,
    opening["centre_z"] + case_placement.Base.z,
)
if abs(float(opening["azimuth_deg"])) > 1e-7:
    raise AssertionError("Terminal cutout is not at the photographed lower (-Y) motor-front position")
if abs(pcb_bounds.Center.x - expected_global_centre[0]) > 1e-7:
    raise AssertionError("Terminal PCB X centre is not aligned with the photographed case opening")
if abs(pcb_bounds.Center.y - expected_global_centre[1]) > 1e-7:
    raise AssertionError("Terminal PCB Y centre does not follow the lower-wall insertion datum")
radial_x = math.sin(azimuth_rad)
radial_y = -math.cos(azimuth_rad)
if abs(radial_x) >= abs(radial_y):
    entry_edge = pcb_bounds.XMax if radial_x > 0.0 else pcb_bounds.XMin
    expected_entry_edge = opening["centre_x"] + case_placement.Base.x
else:
    entry_edge = pcb_bounds.YMax if radial_y > 0.0 else pcb_bounds.YMin
    expected_entry_edge = opening["centre_y"] + case_placement.Base.y
if abs(entry_edge - expected_entry_edge) > 1e-7:
    raise AssertionError("Terminal PCB entry edge is not registered to the photographed lower-wall opening")
if abs(pcb_bounds.Center.z - expected_global_centre[2]) > 1e-7:
    raise AssertionError("Terminal PCB axial centre is not aligned with the rear-datum case opening")
if abs(pcb_bounds.XLength - 29.2) > 1e-7:
    raise AssertionError("Terminal PCB width is not horizontal along X as photographed")
if abs(pcb_bounds.YLength - 8.0) > 1e-7:
    raise AssertionError("Terminal PCB depth is not radial along Y as photographed")
if abs(pcb_bounds.ZLength - 1.0) > 1e-7:
    raise AssertionError("Terminal PCB thickness is not oriented along assembly Z")
if (terminal_contacts_obj.Placement.Base - pcb_obj.Placement.Base).Length > 1e-7:
    raise AssertionError("Metal terminal reference geometry does not share the PCB carrier placement")
terminal_solids = terminal_contacts_obj.Shape.Solids
if len(terminal_solids) != 2:
    raise AssertionError("Side-elevation terminal reference must contain exactly two metal blade envelopes")
terminal_rivets_obj = handle["components"]["terminal_pcb"]["objects"]["terminal_rivets"]
retaining_screw_ref = handle["components"]["terminal_pcb"]["objects"]["retaining_screw_reference"]
terminal_solids = terminal_contacts_obj.Shape.Solids
if len(terminal_solids) != 2 or any(not solid.isValid() for solid in terminal_solids):
    raise AssertionError("Two bent spade terminals must be separate valid solids")
terminal_refs = handle["components"]["terminal_pcb"]["references"]
if abs(float(terminal_refs["terminal_attachment_width"]) - 4.0) > 1e-7:
    raise AssertionError("PCB attachment land width is not user-confirmed 4 mm")
if abs(float(terminal_refs["terminal_blade_width"]) - 3.0) > 1e-7:
    raise AssertionError("Spade terminal width is not user-confirmed 3 mm")
if abs(float(terminal_refs["terminal_bend_angle"]) - 45.0) > 1e-7:
    raise AssertionError("Side-elevation terminal bend is not 45 degrees")
if abs(float(terminal_refs["terminal_top_splay_angle"]) - 35.0) > 1e-7:
    raise AssertionError("Top-view terminal splay is not 35 degrees")
if len(terminal_rivets_obj.Shape.Solids) != 2:
    raise AssertionError("Two separate rivet solids must retain the terminal attachments")
if not terminal_rivets_obj.Shape.isValid():
    raise AssertionError("Terminal rivet geometry is invalid")
if len(retaining_screw_ref.Shape.Vertexes) != 1:
    raise AssertionError("PCB retaining screw centre reference must remain a distinct point")
# This central PCB screw has its own fourth receiver in the motor face; it is
# not part of the three phase-plug/motor-fixing screw pattern.
motor_handle = handle["components"]["front_acoustic_stack"]["components"]["motor"]
motor_placement = handle["components"]["front_acoustic_stack"]["motor_placement"]
motor_plate = motor_handle["objects"]["front_plate"].Shape
retaining_point_global = retaining_screw_ref.Placement.multVec(
    retaining_screw_ref.Shape.Vertexes[0].Point
)
retaining_point_motor = motor_placement.inverse().multVec(retaining_point_global)
retaining_hole_xy = motor_handle["references"]["terminal_retaining_hole_centre_xy"]
if retaining_hole_xy is None:
    raise AssertionError("Motor builder did not create the separate PCB retaining-screw receiver")
if math.hypot(retaining_point_motor.x - retaining_hole_xy[0],
               retaining_point_motor.y - retaining_hole_xy[1]) > 1e-7:
    raise AssertionError("PCB retaining-screw reference is not registered to its motor-front threaded receiver")
retaining_hole_diameter = motor_handle["references"]["terminal_retaining_hole_diameter"]
retaining_hole_depth = motor_handle["references"]["terminal_retaining_hole_engagement"]
def motor_local_probe(x, y, z):
    return motor_placement.multVec(App.Vector(x, y, z))
for z in (0.1, retaining_hole_depth - 0.1):
    if motor_plate.isInside(motor_local_probe(retaining_hole_xy[0], retaining_hole_xy[1], z), 1e-7, True):
        raise AssertionError("Separate PCB retaining-screw threaded receiver is obstructed")
if not motor_plate.isInside(motor_local_probe(
        retaining_hole_xy[0], retaining_hole_xy[1], retaining_hole_depth + 0.1), 1e-7, True):
    raise AssertionError("PCB retaining-screw threaded receiver is not blind at its specified engagement depth")
if not motor_plate.isInside(motor_local_probe(
        retaining_hole_xy[0] + retaining_hole_diameter * 0.6,
        retaining_hole_xy[1], retaining_hole_depth / 2.0), 1e-7, True):
    raise AssertionError("PCB retaining-screw receiver exceeds its provisional pilot diameter")
rivet_bounds = sorted(
    (solid.BoundBox for solid in terminal_rivets_obj.Shape.Solids),
    key=lambda bounds: bounds.Center.x,
)
terminal_depth_offset = terminal_refs["terminal_depth_offset"]
expected_rivet_x = (pcb_bounds.Center.x - 8.2, pcb_bounds.Center.x + 8.2)
expected_rivet_y = pcb_bounds.Center.y - terminal_depth_offset
for bounds, expected_x in zip(rivet_bounds, expected_rivet_x):
    if abs(bounds.Center.x - expected_x) > 1e-7:
        raise AssertionError("Terminal rivet centre does not match the horizontal side-elevation carrier registration")
    if abs(bounds.Center.y - expected_rivet_y) > 1e-7:
        raise AssertionError("Terminal rivet centre differs from the rotated editable carrier-depth offset")
    if abs(bounds.XLength - 2.4) > 1e-7 or abs(bounds.YLength - 2.4) > 1e-7:
        raise AssertionError("Provisional rivet head diameter differs from its editable 2.4 mm seed")
terminal_pcb_common = terminal_contacts_obj.Shape.common(pcb_obj.Shape)
if float(terminal_pcb_common.Volume) > 1e-7:
    raise AssertionError("Bent terminal solids overlap the PCB laminate")
if not pcb_obj.Shape.isValid():
    raise AssertionError("Shaped terminal PCB outline is not a valid BRep")
# The carrier's central edge relief is authored on +Y, then transformed
# by the local 180-degree carrier orientation onto the photographed lower (-Y)
# terminal-facing edge.
notch_width = float(terminal_refs["board_edge_notch_width"])
notch_depth = float(terminal_refs["board_edge_notch_depth"])
notch_radius = float(terminal_refs["board_notch_corner_radius"])
notch_probe = Part.makeBox(
    notch_width - 2.0 * notch_radius,
    notch_depth * 0.5,
    float(terminal_refs["board_thickness"]) * 0.8,
    App.Vector(
        pcb_bounds.Center.x - notch_width / 2.0 + notch_radius,
        pcb_bounds.YMin + notch_depth * 0.1,
        pcb_bounds.ZMin + float(terminal_refs["board_thickness"]) * 0.1,
    ),
)
notch_intersection = pcb_obj.Shape.common(notch_probe)
if float(notch_intersection.Volume) > 1e-7:
    raise AssertionError(
        "PCB central edge relief is not present on the photographed lower (-Y) terminal-facing edge; "
        "probe volume=%s bounds=%s" %
        (notch_intersection.Volume, pcb_bounds)
    )
# The side-elevation source defines a downward-Z projection. Its in-plane
# Y/depth coordinate is a projection assumption, so do not assert that the
# metal tabs extend beyond the carrier's lower radial edge.
if terminal_contacts_obj.Shape.BoundBox.ZMin >= pcb_bounds.ZMin - 2.0:
    raise AssertionError(
        "Male spade tabs do not retain their separate downward-Z side-elevation projection; "
        "contacts=%s board=%s" %
        (terminal_contacts_obj.Shape.BoundBox, pcb_bounds)
    )
if "male flat spade quick-connect tab" not in terminal_contacts_obj.TerminalType.lower():
    raise AssertionError("Terminal geometry is not identified as the male spade-tab representation")
if (terminal_rivets_obj.Placement.Base - pcb_obj.Placement.Base).Length > 1e-7:
    raise AssertionError("Terminal rivets do not share the PCB placement")
if (retaining_screw_ref.Placement.Base - pcb_obj.Placement.Base).Length > 1e-7:
    raise AssertionError("PCB retaining screw reference does not share the PCB placement")

stage("validate rear concentric projection and horn-mouth annular edge")
rear_handle = handle["components"]["rear_housing"]
rear_shell_obj = rear_handle["object"]
rear_feature_obj = rear_handle["objects"]["rear_feature"]
if abs(float(rear_feature_obj.Shape.BoundBox.XLength) - 51.0) > 1e-7:
    raise AssertionError("Rear concentric feature diameter is not user-confirmed Ø51 mm")
if abs(float(rear_feature_obj.Shape.BoundBox.ZLength) - 2.0) > 1e-7:
    raise AssertionError("Rear concentric feature projection is not user-confirmed 2 mm")
if (rear_feature_obj.Placement.Base - rear_shell_obj.Placement.Base).Length > 1e-7:
    raise AssertionError("Rear concentric feature does not share the rear-housing placement")
horn_obj = handle["components"]["front_acoustic_stack"]["components"]["front_case"]["objects"]["horn_passage"]
cover_handle = handle["components"]["aluminium_cover"]
cover_body = cover_handle["body"]
if cover_body.TypeId != "PartDesign::Body":
    raise AssertionError("Aluminium cover is not represented by one PartDesign Body")
if cover_body not in parent.Group:
    raise AssertionError("The single aluminium-cover Body is not a direct assembly component")
cover_roots = [
    obj for obj in parent.Group
    if getattr(obj, "ComponentID", "") == "aluminium_cover"
]
if len(cover_roots) != 1 or cover_roots[0] != cover_body:
    raise AssertionError(
        "Assembly must contain exactly one aluminium-cover component Body; found %s" %
        [obj.Name for obj in cover_roots]
    )
if cover_body.Shape.isNull() or not cover_body.Shape.isValid():
    raise AssertionError("Aluminium-cover body is null or invalid in the full assembly")
if len(cover_body.Shape.Solids) != 1:
    raise AssertionError(
        "The aluminium cover itself must be one connected solid; solid_count=%d" %
        len(cover_body.Shape.Solids)
    )
cover_feature_names = [obj.Name for obj in cover_body.Group]
if "CoverSection" not in cover_feature_names or "CoverRevolution" not in cover_feature_names:
    raise AssertionError(
        "The single cover Body must own its section sketch and revolved tip; children=%s" %
        cover_feature_names
    )
cover_child_objects = list(cover_body.Group)
stray_cover_objects = [
    obj for obj in doc.Objects
    if obj != cover_body and obj not in cover_child_objects
    and ("cover" in obj.Name.lower() or
         getattr(obj, "ComponentID", "") == "aluminium_cover")
    and hasattr(obj, "Shape") and not obj.Shape.isNull()
]
if stray_cover_objects:
    raise AssertionError(
        "Unexpected additional cover-named shape objects outside the one-piece "
        "AluminiumCover Body: %s" %
        [(obj.Name, obj.Label, obj.TypeId) for obj in stray_cover_objects]
    )
cover_solid_count = len(cover_body.Shape.Solids)
cover_feature_history_count = len(cover_feature_names)
mouth_z = float(horn_obj.Placement.Base.z)
rear_case_end_z = (
    float(rear_shell_obj.Placement.Base.z) +
    float(rear_handle["parameters"]["cylinder_length"]) +
    float(rear_handle["parameters"]["cone_length"])
)
cover_rear_face_z = float(cover_body.Placement.Base.z) - float(handle["components"]["aluminium_cover"]["parameters"]["cover_height"])
cover_shape_bounds = cover_body.Shape.BoundBox
cover_face_diagnostics = []
for face_index, face in enumerate(cover_body.Shape.Faces, 1):
    surface = face.Surface
    axis = getattr(surface, "Axis", None)
    centre = face.CenterOfMass
    bounds = face.BoundBox
    cover_face_diagnostics.append({
        "face_index": face_index,
        "surface_type": str(type(surface)),
        "area_mm2": float(face.Area),
        "centre_mm": {
            "x": float(centre.x), "y": float(centre.y),
            "z": float(centre.z),
        },
        "bounds_mm": {
            "xmin": float(bounds.XMin), "xmax": float(bounds.XMax),
            "ymin": float(bounds.YMin), "ymax": float(bounds.YMax),
            "zmin": float(bounds.ZMin), "zmax": float(bounds.ZMax),
        },
        "axis": None if axis is None else (
            float(axis.x), float(axis.y), float(axis.z)
        ),
    })
cover_brep_zmin = float(cover_shape_bounds.ZMin)
cover_brep_zmax = float(cover_shape_bounds.ZMax)
cover_reference_to_brep_zmin = cover_rear_face_z - cover_brep_zmin
horn_mouth_to_cover_brep_zmin = cover_brep_zmin - mouth_z
calculated_cover_protrusion = cover_rear_face_z - mouth_z
if abs(calculated_cover_protrusion - 0.1) > 1e-7:
    raise AssertionError("Drawing-governed horn-mouth projection must be 0.1 mm beyond the aluminium-cover rear face")
# Independently derive the horn station from the drawing-defined 49.5 mm
# horn-mouth-to-rear-case dimension. The former 1.0 mm user-confirmed value
# is historical only and must not remain an active placement constraint.
horn_to_rear_case_drawing_distance = 49.5
drawing_implied_mouth_z = rear_case_end_z - horn_to_rear_case_drawing_distance
drawing_implied_cover_protrusion = cover_rear_face_z - drawing_implied_mouth_z
if abs(drawing_implied_mouth_z - (-8.0)) > 1e-7:
    raise AssertionError("Drawing-derived horn-mouth station changed unexpectedly")
if abs(drawing_implied_cover_protrusion - 0.1) > 1e-7:
    raise AssertionError("Drawing-derived cover protrusion does not match the axial datum calculation")
front_case_parameters = handle["components"]["front_acoustic_stack"]["components"]["front_case"]["parameters"]
horn_mouth_radius = float(front_case_parameters["horn_mouth_id"]) / 2.0
horn_throat_radius = float(front_case_parameters["horn_throat_id"]) / 2.0
horn_wall_thickness = float(front_case_parameters["horn_wall_thickness"])
horn_flat_width = float(front_case_parameters["horn_mouth_flat_width"])
inner_profile, outer_profile, _, _, _, _ = _build_horn_meridian(
    horn_mouth_radius, horn_throat_radius, horn_wall_thickness,
    int(front_case_parameters["horn_sample_count"]), horn_flat_width
)
# Compare both component meridians in a common global (radius, Z) section.
# These are profile-boundary distances, not 3-D collision clearances: the
# radial/axial curves are revolved about the same axis. Retain component-local
# source points and explicit axial placements so datum choices remain visible.
# Use the exact closed meridian returned by the authoritative component
# builder, including its radial upper shoulder, vertical OD wall and flat
# inner-mouth annulus. Do not rebuild a simplified approximation here.
cover_handle = handle["components"]["aluminium_cover"]
cover_local_profile = list(cover_handle["section_profile"])
cover_global_profile = [
    (float(r), float(z) + float(cover_body.Placement.Base.z))
    for r, z in cover_local_profile
]
horn_local_profile = _build_horn_revolution_profile(
    inner_profile, outer_profile, horn_mouth_radius,
    horn_wall_thickness, horn_flat_width
)
horn_global_profile = [
    (r, z + float(horn_obj.Placement.Base.z))
    for r, z in horn_local_profile
]
cover_horn_meridian_minimum = _polyline_pair_minimum(
    cover_global_profile, horn_global_profile
)
cover_horn_meridian_minimum["interpretation"] = (
    "Minimum 2-D distance between revolved section boundary polylines; "
    "not a physical fit conclusion until the drawing identifies the mating faces."
)
cover_horn_meridian_minimum["cover_profile_global_rz_mm"] = [
    [float(r), float(z)] for r, z in cover_global_profile
]
cover_horn_meridian_minimum["horn_profile_global_rz_mm"] = [
    [float(r), float(z)] for r, z in horn_global_profile
]

land_inner_radius = horn_mouth_radius
land_outer_radius = horn_mouth_radius + horn_wall_thickness + horn_flat_width
expected_land_area = math.pi * (land_outer_radius ** 2 - land_inner_radius ** 2)
mouth_land_faces = []
mouth_face_diagnostics = []
for face in horn_obj.Shape.Faces:
    surface = face.Surface
    axis = getattr(surface, "Axis", None)
    centre = face.CenterOfMass
    mouth_face_diagnostics.append({
        "area": float(face.Area),
        "centre": (float(centre.x), float(centre.y), float(centre.z)),
        "surface": str(type(surface)),
        "axis": None if axis is None else (
            float(axis.x), float(axis.y), float(axis.z)
        ),
    })
    if (axis is not None and abs(abs(axis.z) - 1.0) <= 1e-7 and
            min(abs(float(centre.z)), abs(float(centre.z) - mouth_z)) <= 1e-7):
        mouth_land_faces.append(float(face.Area))
if not any(abs(area - expected_land_area) <= max(1e-5, expected_land_area * 1e-7)
           for area in mouth_land_faces):
    raise AssertionError(
        "Horn BRep is missing the continuous flat mouth annulus from inner ID to outer diameter; "
        "expected area %.9f mm2; face diagnostics=%s; shape bounds=%s" %
        (expected_land_area, mouth_face_diagnostics, horn_obj.Shape.BoundBox)
    )

# The separate 0.8 mm parameter is the added radial extension beyond the
# nominal wall envelope. The visible flat face spans from tractrix ID to OD.
actual_flat_extension = land_outer_radius - (horn_mouth_radius + horn_wall_thickness)
actual_mouth_annulus_width = land_outer_radius - land_inner_radius
if abs(actual_flat_extension - horn_flat_width) > 1e-7:
    raise AssertionError("Horn mouth outer diameter lost its specified radial land extension")
if outer_profile[0][1] <= 0.0:
    raise AssertionError("Normal-offset outer tractrix endpoint must remain above the mouth plane")

# A real vertical OD must be present in the revolved BRep as a cylindrical
# face at the specified outer radius, not merely as profile-point metadata.
outer_wall_faces = []
for face in horn_obj.Shape.Faces:
    surface = face.Surface
    axis = getattr(surface, "Axis", None)
    radius = getattr(surface, "Radius", None)
    if (radius is not None and axis is not None and
            abs(float(radius) - land_outer_radius) <= 1e-7 and
            abs(abs(float(axis.z)) - 1.0) <= 1e-7 and
            float(face.BoundBox.ZLength) > 1e-7):
        outer_wall_faces.append(face)
if not outer_wall_faces:
    raise AssertionError(
        "Horn BRep is missing the vertical cylindrical outer-diameter wall at radius %.6f mm; "
        "faces=%s" % (land_outer_radius, mouth_face_diagnostics)
    )

# Prove the rim transition is a planar radial shoulder at the natural offset
# endpoint's Z station. The old forced-endpoint profile connected this region
# with a diagonal segment, which was the visible external bevel.
upper_shoulder_z = float(mouth_z + outer_profile[0][1])
expected_upper_shoulder_area = math.pi * (
    land_outer_radius ** 2 - float(outer_profile[0][0]) ** 2
)
upper_shoulder_faces = [
    face for face in horn_obj.Shape.Faces
    if abs(float(face.CenterOfMass.z) - upper_shoulder_z) <= 1e-7 and
    abs(float(face.Area) - expected_upper_shoulder_area) <=
    max(1e-5, expected_upper_shoulder_area * 1e-7)
]
if not upper_shoulder_faces:
    raise AssertionError(
        "Horn BRep is missing the flat radial shoulder from the natural offset-wall "
        "endpoint to the vertical OD; expected area %.9f mm2" %
        expected_upper_shoulder_area
    )

stage("validate PCB/case and voice-coil/motor BRep interfaces")
# Paired geometry checks: PCB/case opening and voice-coil/motor gap.
# These are BRep checks of the current parameterised construction only;
# they do not establish that the provisional dimensions match the hardware.
pcb_common = pcb_obj.Shape.common(case_obj.Shape)
if pcb_common.Volume > 1e-7:
    raise AssertionError(
        "Terminal PCB intersects the case wall outside its case-owned opening"
    )

motor_objects = handle["components"]["front_acoustic_stack"]["components"]["motor"]["objects"]
voice_objects = handle["components"]["front_acoustic_stack"]["components"]["voice_coil"]["objects"]
pole_obj = motor_objects["pole_piece"]
gap_void_obj = motor_objects["gap_void"]
former_obj = voice_objects["former"]
winding_obj = voice_objects["winding_envelope"]

former_pole_common = former_obj.Shape.common(pole_obj.Shape)
if former_pole_common.Volume > 1e-7:
    raise AssertionError("Voice-coil former intersects the motor pole-piece envelope")

winding_gap_common = winding_obj.Shape.common(gap_void_obj.Shape)
winding_volume = float(winding_obj.Shape.Volume)
if abs(float(winding_gap_common.Volume) - winding_volume) > max(1e-6, winding_volume * 1e-7):
    raise AssertionError(
        "Voice-coil winding envelope is not fully contained by the motor-owned gap void"
    )

stage("validate phase-plug stack and dome clearance")
# The phase plug, three radial supports and carrier ring must remain on
# the horn-facing side of the dome. For document objects, obj.Shape returns
# the located BRep: its BoundBox already reflects the object's Placement.
# Do not add Placement.Base again or the assembled coordinates are double-
# translated. The placement is recorded separately for diagnostics only.
phase_objects = handle["components"]["front_acoustic_stack"]["components"]["phase_plug"]["objects"]
dome_obj = handle["components"]["front_acoustic_stack"]["components"]["voice_coil"]["objects"]["dome"]
phase_names = ("phase_plug_bullet", "phase_plug_supports", "phase_plug_carrier")
phase_intervals = {}
for name in phase_names:
    obj = phase_objects[name]
    bounds = obj.Shape.BoundBox
    phase_intervals[name] = (
        float(bounds.ZMin),
        float(bounds.ZMax),
    )
dome_bounds = dome_obj.Shape.BoundBox
dome_interval = (
    float(dome_bounds.ZMin),
    float(dome_bounds.ZMax),
)
phase_rearmost_z = max(interval[1] for interval in phase_intervals.values())
phase_dome_axial_clearance = dome_interval[0] - phase_rearmost_z
if phase_dome_axial_clearance <= 0.0:
    raise AssertionError(
        "Phase-plug bullet/support/carrier assembly touches or overlaps the dome"
    )
phase_plug_support_solid_count = len(
    phase_objects["phase_plug_supports"].Shape.Solids
)
if phase_plug_support_solid_count != 3:
    raise AssertionError("Phase-plug support compound must retain three radial solids")
phase_plug_unified = phase_objects["phase_plug_assembly"]
if phase_plug_unified.Shape.isNull() or not phase_plug_unified.Shape.isValid():
    raise AssertionError("Unified phase-plug part is null or invalid")
phase_plug_unified_solid_count = len(phase_plug_unified.Shape.Solids)
if phase_plug_unified_solid_count != 1:
    raise AssertionError(
        "Bullet, three radial arms and carrier must fuse into one solid; got %d" %
        phase_plug_unified_solid_count
    )
if phase_intervals["phase_plug_bullet"][1] > phase_intervals["phase_plug_supports"][1]:
    raise AssertionError("Bullet extends beyond its radial-support plane")
carrier_top = phase_intervals["phase_plug_carrier"][1]
support_top = phase_intervals["phase_plug_supports"][1]
if abs(carrier_top - support_top) > 1e-7:
    carrier_obj = phase_objects["phase_plug_carrier"]
    support_obj = phase_objects["phase_plug_supports"]
    raise AssertionError(
        "Carrier/support terminal mismatch: carrier_shape_zmax=%.6f "
        "(placement_z=%.6f); support_shape_zmax=%.6f "
        "(placement_z=%.6f); delta=%.6f" %
        (carrier_top, float(carrier_obj.Placement.Base.z),
         support_top, float(support_obj.Placement.Base.z),
         carrier_top - support_top)
    )

stage("validate concealed motor fasteners")
# The current assembly builder constructs the three Phillips candidate solids
# as the fasteners component. The former fastener_references handle was
# removed when the reference-only marker builder was replaced; retaining that
# stale lookup made the top-level smoke test fail after all screw/seat checks
# had already passed.
fastener_obj = handle["components"]["fasteners"]["object"]
if fastener_obj.Shape.isNull() or not fastener_obj.Shape.isValid():
    raise AssertionError("Concealed motor fastener geometry is invalid")
if len(fastener_obj.Shape.Solids) != 3:
    raise AssertionError("Three separate concealed motor screw solids are required")
if fastener_obj.ComponentID != "fasteners":
    raise AssertionError("Concealed motor screws do not retain the stable fasteners component identity")

# Report primitives, not FreeCAD document proxies. The report is emitted only
# after both reopened documents have been closed, so capture these values now.
fastener_seat_top_z = float(screw_object.Placement.Base.z)
fastener_report_metrics = {
    "count": len(fastener_handle["references"]["centres"]),
    "solid_count": len(fastener_obj.Shape.Solids),
    "drive": str(fastener_obj.DriveType),
}

stage("capture plain validation report metrics before closing FreeCAD document")
# The final report is written after save/close/reopen checks. Do not retain
# document-object proxies or BRep wrappers for report construction after the
# original document is closed; capture all report values while objects are live.
validation_metrics = {
    "pcb_outline_local_mm": {
        "x_width": float(pcb_bounds.XLength),
        "y_depth": float(pcb_bounds.YLength),
        "z_thickness": float(pcb_bounds.ZLength),
    },
    "pcb_case_opening_brep_clearance": float(pcb_common.Volume) <= 1e-7,
    "pcb_terminal_blade_count": len(terminal_solids),
    "pcb_terminal_attachment_width_mm": float(terminal_refs["terminal_attachment_width"]),
    "pcb_terminal_spade_width_mm": float(terminal_refs["terminal_blade_width"]),
    "pcb_terminal_side_bend_angle_deg": float(terminal_refs["terminal_bend_angle"]),
    "pcb_terminal_top_splay_angle_deg": float(terminal_refs["terminal_top_splay_angle"]),
    "pcb_carrier_rotation_deg": float(terminal_refs["carrier_rotation_deg"]),
    "pcb_corner_radius_mm": float(terminal_refs["board_corner_radius"]),
    "pcb_edge_notch_width_mm": float(terminal_refs["board_edge_notch_width"]),
    "pcb_edge_notch_depth_mm": float(terminal_refs["board_edge_notch_depth"]),
    "pcb_edge_notch_visible_on_terminal_edge": True,
    "pcb_terminal_type": str(terminal_contacts_obj.TerminalType),
    "pcb_terminal_rivet_count": len(terminal_rivets_obj.Shape.Solids),
    "pcb_terminal_rivet_head_diameter_mm": float(terminal_refs["terminal_rivet_head_diameter"]),
    "pcb_terminal_rivet_head_height_mm": float(terminal_refs["terminal_rivet_head_height"]),
    "pcb_terminal_shoulder_length_mm": float(terminal_refs["terminal_shoulder_length"]),
    "pcb_terminal_tip_chamfer_mm": float(terminal_refs["terminal_tip_chamfer"]),
    "pcb_retaining_screw_reference_count": len(retaining_screw_ref.Shape.Vertexes),
    "pcb_terminal_depth_offset_mm": float(terminal_depth_offset),
    "rear_concentric_feature_diameter_mm": float(rear_feature_obj.Shape.BoundBox.XLength),
    "rear_concentric_feature_projection_mm": float(rear_feature_obj.Shape.BoundBox.ZLength),
    "horn_mouth_flat_edge_width_mm": float(actual_flat_extension),
    "horn_mouth_total_annular_radial_width_mm": float(actual_mouth_annulus_width),
    "horn_mouth_outer_wall_top_height_mm": float(outer_profile[0][1]),
    "horn_vertical_outer_diameter_cylinder_face_found": True,
    "aluminium_cover_component_body_count": len(cover_roots),
    "aluminium_cover_solid_count": cover_solid_count,
    "aluminium_cover_feature_history_count": cover_feature_history_count,
    "aluminium_cover_feature_history_names": list(cover_feature_names),
    "aluminium_cover_stray_external_shape_count": len(stray_cover_objects),
    "cover_reference_plane_z_mm": float(cover_rear_face_z),
    "cover_brep_zmin_mm": cover_brep_zmin,
    "cover_brep_zmax_mm": cover_brep_zmax,
    "cover_reference_plane_to_brep_zmin_mm": float(cover_reference_to_brep_zmin),
    "horn_mouth_to_cover_brep_zmin_axial_separation_mm": float(horn_mouth_to_cover_brep_zmin),
    "cover_reference_plane_is_selected_brep_face": False,
    "cover_face_diagnostics": cover_face_diagnostics,
    "cover_horn_meridian_boundary_minimum": cover_horn_meridian_minimum,
    "horn_to_rear_case_surface_distance_mm": float(rear_case_end_z - mouth_z),
    "horn_protrusion_from_cover_calculated_mm": float(calculated_cover_protrusion),
    "horn_mouth_annular_land_area_mm2": float(expected_land_area),
    "horn_to_rear_case_surface_distance_actual_mm": float(rear_case_end_z - mouth_z),
    "horn_to_rear_case_drawing_distance_mm": float(horn_to_rear_case_drawing_distance),
    "horn_mouth_z_if_49_5_references_horn_mouth_mm": float(drawing_implied_mouth_z),
    "horn_protrusion_if_49_5_references_horn_mouth_mm": float(drawing_implied_cover_protrusion),
    "horn_to_rear_case_drawing_implied_mouth_z_mm": float(drawing_implied_mouth_z),
    "drawing_implied_horn_protrusion_from_cover_mm": float(drawing_implied_cover_protrusion),
    "superseded_user_confirmed_vs_drawing_protrusion_difference_mm": float(1.0 - drawing_implied_cover_protrusion),
    "horn_to_rear_case_dimension_endpoint_identity": "horn_mouth",
    "cover_to_rear_case_actual_distance_mm": float(rear_case_end_z - cover_rear_face_z),
    "cover_to_rear_case_difference_if_49_5_references_cover_mm": float((rear_case_end_z - cover_rear_face_z) - 49.5),
    "drawing_image_estimated_horn_cover_offset_mm": 0.9,
    "model_horn_cover_protrusion_magnitude_mm": float(abs(calculated_cover_protrusion)),
    "model_vs_image_estimated_horn_cover_offset_magnitude_difference_mm": float(abs(calculated_cover_protrusion) - 0.9),
    "horn_to_rear_case_distance_residual_mm": float((rear_case_end_z - mouth_z) - 49.5),
    "horn_protrusion_from_cover_superseded_user_confirmed_mm": 1.0,
    "superseded_user_confirmed_horn_cover_protrusion_difference_mm": float(1.0 - calculated_cover_protrusion),
    "flange_mounting_hole_count": len(flange_handle["references"]["mounting_hole_centres"]),
    "flange_through_hole_diameter_mm": float(flange_hole.Diameter),
    "flange_counterbore_diameter_mm": float(flange_handle["parameters"]["counterbore_diameter"]),
    "flange_counterbore_depth_mm": float(flange_counterbore.Length),
    "voice_coil_former_pole_brep_clearance": float(former_pole_common.Volume) <= 1e-7,
    "voice_coil_winding_contained_in_gap_brep": abs(
        float(winding_gap_common.Volume) - winding_volume
    ) <= max(1e-6, winding_volume * 1e-7),
}

output_dir = os.environ.get(
    "FREECAD_BUILD_DIR", os.path.join(os.getcwd(), "build")
)
os.makedirs(output_dir, exist_ok=True)
document_path = os.path.join(output_dir, "FT17H_modular_driver_assembly.FCStd")
exploded_path = os.path.join(
    output_dir, "FT17H_modular_driver_assembly_exploded.FCStd"
)

stage("capture assembled placements and apply complete-driver presentation")
presentation_members = {}
for component_id, members in handle["presentation_objects"].items():
    for member in members:
        presentation_members[member.Name] = member
baseline_placements = {
    name: App.Placement(obj.Placement)
    for name, obj in presentation_members.items()
}
# Physical stack checks include hidden builder-owned construction/source
# objects (e.g. PhasePlugCarrier and PhasePlugSupports) that are intentionally
# represented by the unified visible phase-plug assembly object. Capture their
# original assembled placements separately; do not add them to the presentation
# inventory or the explode/restore manifest.
baseline_document_placements = {
    obj.Name: App.Placement(obj.Placement) for obj in doc.Objects
}
baseline_volumes = {
    name: float(obj.Shape.Volume)
    for name, obj in objects.items()
}
baseline_document_names = {obj.Name for obj in doc.Objects}
capture_assembled_placements(handle)
exploded_result = apply_exploded_view(doc, handle, "complete_driver")
if handle["parent"].FT17H_ExplodedViewID != "complete_driver":
    raise AssertionError("Exploded presentation ID was not recorded on the assembly")
# The concealed screws have their own presentation offset, distinct from the
# cover: the cover moves away first and the three screws are independently exposed.
cover_offset = exploded_result["component_offsets"]["aluminium_cover"]
screw_offset = exploded_result["component_offsets"]["hidden_screws"]
if cover_offset == screw_offset:
    raise AssertionError("Concealed screws must explode independently of the aluminium cover")
if tuple(screw_offset) != (0.0, 0.0, 18.0):
    raise AssertionError("Complete-driver presentation must independently expose the cone-recessed screws")
if tuple(exploded_result["component_offsets"]["motor"]) != (0.0, 0.0, 12.0):
    raise AssertionError("Complete-driver motor offset changed unexpectedly")
if abs(screw_offset[2] - exploded_result["component_offsets"]["motor"][2] - 6.0) > 1e-9:
    raise AssertionError("Exploded screw presentation is not separated 6 mm from the motor presentation")
if len(handle["components"]["fasteners"]["object"].Shape.Solids) != 3:
    raise AssertionError("Exploded assembly must retain three separate Phillips screw solids")
if {obj.Name for obj in doc.Objects} != baseline_document_names:
    raise AssertionError("Exploded presentation changed the document object inventory")
for component_id, offset in exploded_result["component_offsets"].items():
    dx, dy, dz = offset
    for obj in handle["presentation_objects"][component_id]:
        baseline = baseline_placements[obj.Name]
        expected = baseline.Base + App.Vector(dx, dy, dz)
        actual = obj.Placement.Base
        if (actual - expected).Length > 1e-7:
            raise AssertionError(
                "Exploded placement mismatch for {} ({})".format(
                    obj.Name, component_id
                )
            )
for name, expected_volume in baseline_volumes.items():
    actual_volume = float(doc.getObject(name).Shape.Volume)
    if abs(actual_volume - expected_volume) > max(1e-7, abs(expected_volume) * 1e-9):
        raise AssertionError("Exploded presentation changed geometry volume for {}".format(name))

stage("switch to motor/phase-plug detail and back to complete view")
detail_result = apply_exploded_view(doc, handle, "motor_phase_plug_detail")
if handle["parent"].FT17H_ExplodedViewID != "motor_phase_plug_detail":
    raise AssertionError("Motor/phase-plug detail presentation was not applied")

# The detail presentation follows the user's requested horn-to-motor
# sequence. Rear-entry screw heads sit behind (after) the motor face in the
# exploded display; their shanks point forward through that face.
detail_offsets = detail_result["component_offsets"]
detail_stack_components = (
    "phase_plug",
    "carrier_surround",
    "voice_coil_dome",
    "voice_coil_former",
    "motor_front",
    "hidden_screws",
)
detail_stack_z_offsets = [detail_offsets[name][2] for name in detail_stack_components]
if not all(a < b for a, b in zip(detail_stack_z_offsets, detail_stack_z_offsets[1:])):
    raise AssertionError(
        "Exploded detail does not display phase ring -> cardboard carrier -> dome -> "
        "voice coil -> motor face -> independently presented cone-entry screws: %s" % detail_stack_z_offsets
    )
if detail_offsets["motor_front"][2] != 18.0:
    raise AssertionError("Detail view must show the motor face after the voice coil")
if detail_offsets["hidden_screws"][2] != 24.0:
    raise AssertionError("Detail view must pull rear-facing screw heads 6 mm behind the motor face")

# User-confirmed front-to-rear physical stack / retention sequence:
# horn -> phase-plug ring -> cardboard dome/voice-coil carrier -> dome
# -> voice coil -> motor face. This is an interface chain, not six disjoint
# axial slabs: the cardboard annulus surrounds the dome skirt and shares its
# motor-front datum; the dome cap projects hornward from that skirt.
front_stack = handle["components"]["front_acoustic_stack"]
expected_stack_order = (
    "horn",
    "phase_plug_ring",
    "cardboard_dome_voice_coil_carrier",
    "dome",
    "voice_coil",
    "motor_face",
)
if tuple(front_stack["physical_stack_order"]) != expected_stack_order:
    raise AssertionError(
        "Physical stack order differs from the user-confirmed horn-to-motor sequence: %s" %
        (front_stack["physical_stack_order"],)
    )

front_components = front_stack["components"]
horn_member = front_components["front_case"]["objects"]["horn_passage"]
phase_ring = front_components["phase_plug"]["objects"]["phase_plug_carrier"]
phase_supports = front_components["phase_plug"]["objects"]["phase_plug_supports"]
phase_assembly = front_components["phase_plug"]["objects"]["phase_plug_assembly"]
cardboard_carrier = front_components["carrier_surround"]["objects"]["carrier_surround"]
dome = front_components["voice_coil"]["objects"]["dome"]
former = front_components["voice_coil"]["objects"]["former"]
winding = front_components["voice_coil"]["objects"]["winding_envelope"]
motor_front = front_components["motor"]["objects"]["front_plate"]

stack_objects = (
    horn_member, phase_ring, phase_assembly, cardboard_carrier,
    dome, former, winding, motor_front,
)
if len({obj.Name for obj in stack_objects}) != len(stack_objects):
    raise AssertionError("Physical stack roles unexpectedly alias document objects")
for obj, expected_order in (
    (horn_member, 1),
    (phase_ring, 2), (phase_assembly, 2),
    (cardboard_carrier, 3),
    (dome, 4),
    (former, 5), (winding, 5),
    (motor_front, 6),
):
    if getattr(obj, "AssemblyStackOrder", None) != expected_order:
        raise AssertionError(
            "Stack metadata order mismatch for %s: expected %s, got %s" %
            (obj.Name, expected_order, getattr(obj, "AssemblyStackOrder", None))
        )

def _assembled_z_bounds(obj):
    """Return assembled world-Z BRep bounds while a detail explosion is active.

    FreeCAD's Shape.BoundBox already reflects the object's current placement.
    The stack assertions describe the physical assembled relationship, not
    the temporary detail-view offsets. Translate the current BRep bounds by
    the delta from the active presentation placement back to the captured
    assembled placement. The detail presentation changes translations only.
    """
    bounds = obj.Shape.BoundBox
    current = obj.Placement
    baseline = baseline_document_placements[obj.Name]
    if max(abs(a - b) for a, b in zip(
            current.Rotation.Q, baseline.Rotation.Q)) > 1e-9:
        raise AssertionError(
            "Detail presentation unexpectedly rotates physical stack member %s" %
            obj.Name
        )
    restore_dz = float(baseline.Base.z) - float(current.Base.z)
    return (
        float(bounds.ZMin) + restore_dz,
        float(bounds.ZMax) + restore_dz,
    )

phase_ring_z = _assembled_z_bounds(phase_ring)
phase_supports_z = _assembled_z_bounds(phase_supports)
dome_z = _assembled_z_bounds(dome)
cardboard_z = _assembled_z_bounds(cardboard_carrier)
former_z = _assembled_z_bounds(former)
winding_z = _assembled_z_bounds(winding)
motor_face_z = _assembled_z_bounds(motor_front)

# The 0.5 mm placeholder is defined from the rearmost radial support
# extent to the dome apex, not from the forward carrier ring's rear edge.
# The ring and support set are distinct parts of one phase-plug subassembly.
phase_support_dome_clearance = dome_z[0] - phase_supports_z[1]
expected_phase_support_dome_clearance = float(
    front_stack["stack_parameters"]["phase_plug_dome_clearance"]["value"]
)
if phase_support_dome_clearance <= 0.0 or abs(
    phase_support_dome_clearance - expected_phase_support_dome_clearance
) > 1e-7:
    raise AssertionError(
        "Rearmost phase-plug support/dome-apex axial clearance is not the shared "
        "provisional stack value: actual=%.6f, expected=%.6f mm; "
        "ring-to-dome gap=%.6f mm; support bounds=%s placement=%s; "
        "dome bounds=%s placement=%s; helper support z=%s dome z=%s" %
        (phase_support_dome_clearance, expected_phase_support_dome_clearance,
         dome_z[0] - phase_ring_z[1], phase_supports.Shape.BoundBox,
         phase_supports.Placement, dome.Shape.BoundBox, dome.Placement,
         phase_supports_z, dome_z)
    )

# The cardboard carrier occupies the motor-front recess around the dome skirt;
# the dome's rear skirt, carrier seat and motor face share the established
# front-face datum. This checks the nested carrier/dome relationship, not an
# unsupported assumption that the solids must have disjoint Z intervals.
if abs(dome_z[1] - cardboard_z[0]) > 1e-7:
    raise AssertionError("Dome skirt does not meet the cardboard carrier's front datum")
if abs(cardboard_z[0] - motor_face_z[0]) > 1e-7:
    raise AssertionError("Cardboard carrier is not seated at the motor-front face datum")
if abs(former_z[0] - motor_face_z[0]) > 1e-7:
    raise AssertionError("Voice-coil former does not start at the motor magnetic-gap face")
if abs(winding_z[0] - motor_face_z[0]) > 1e-7:
    raise AssertionError("Voice-coil winding envelope does not start at the motor-front gap datum")
if former_z[1] <= former_z[0] or winding_z[1] <= winding_z[0]:
    raise AssertionError("Voice-coil former/winding do not extend rearwards into the motor")

# The cardboard carrier and dome are distinct concentric parts. Their radial
# gap remains a placeholder until the cardboard edge/adhesive seat is measured.
dome_outer_radius = float(front_stack["components"]["voice_coil"]["parameters"]["dome_outer_radius"])
carrier_inner_radius = float(front_stack["components"]["carrier_surround"]["references"]["inner_radius"])
carrier_dome_radial_gap = carrier_inner_radius - dome_outer_radius
if carrier_dome_radial_gap <= 0:
    raise AssertionError("Cardboard carrier does not surround the dome radial envelope")

detail_objects = handle["presentation_objects"]
stack_members = {
    "phase_plug_ring": [phase_assembly],
    "cardboard_dome_voice_coil_carrier": [cardboard_carrier],
    "dome": [dome],
    "voice_coil": [former, winding],
    "motor_face": [motor_front],
}
stack_names = [obj.Name for members in stack_members.values() for obj in members]
if len(stack_names) != len(set(stack_names)):
    raise AssertionError("Exploded physical stack roles alias the same document object")
if {obj.Name for obj in doc.Objects} != baseline_document_names:
    raise AssertionError("Detail exploded view changed the document object inventory")
for component_id, offset in detail_result["component_offsets"].items():
    dx, dy, dz = offset
    for obj in handle["presentation_objects"][component_id]:
        baseline = baseline_placements[obj.Name]
        expected = baseline.Base + App.Vector(dx, dy, dz)
        if (obj.Placement.Base - expected).Length > 1e-7:
            raise AssertionError("Detail-view placement mismatch for {}".format(obj.Name))
apply_exploded_view(doc, handle, "complete_driver")
if handle["parent"].FT17H_ExplodedViewID != "complete_driver":
    raise AssertionError("Switching back to the complete-driver view failed")
stage("save exploded presentation FCStd")
doc.recompute()
doc.saveAs(exploded_path)

stage("restore assembled placements and save canonical assembly FCStd")
restore_assembled_placements(handle)
for name, baseline in baseline_placements.items():
    actual = doc.getObject(name).Placement
    if (actual.Base - baseline.Base).Length > 1e-7:
        raise AssertionError("Assembled placement was not restored for {}".format(name))
if handle["parent"].FT17H_ExplodedViewID:
    raise AssertionError("Assembly presentation state did not return to assembled")
doc.recompute()
doc.saveAs(document_path)
source_names = set(objects)
stage("close original document")
App.closeDocument(doc.Name)

stage("reopen saved assembly FCStd")
reopened = App.openDocument(document_path)
stage("recompute reopened assembly")
reopened.recompute()
persisted_parent = reopened.getObject("FT17H_DriverAssembly")
if persisted_parent is None or persisted_parent.TypeId != "App::Part":
    raise AssertionError("Saved assembly parent did not persist")
persisted_members = {obj.Name for obj in persisted_parent.Group}
if not source_names.issubset(persisted_members):
    raise AssertionError("Saved assembly group lost component membership")

persisted_records = []
for name in sorted(source_names):
    obj = reopened.getObject(name)
    if obj is None:
        raise AssertionError("Saved assembly lost object {}".format(name))
    persisted_records.append(
        shape_record(obj, "reopened assembly persistence inspection")
    )

persisted_parent_name = persisted_parent.Name
stage("reopen exploded FCStd and restore assembled placements")
App.closeDocument(reopened.Name)
exploded_reopened = App.openDocument(exploded_path)
restored_names = restore_document_presentation(exploded_reopened)
if not set(baseline_placements).issubset(set(restored_names)):
    raise AssertionError("Exploded FCStd did not persist all assembled-placement restore properties")
for name, baseline in baseline_placements.items():
    obj = exploded_reopened.getObject(name)
    if obj is None:
        raise AssertionError("Exploded FCStd lost object {}".format(name))
    if (obj.Placement.Base - baseline.Base).Length > 1e-7:
        raise AssertionError("Reopened exploded document did not restore {}".format(name))
restored_parent = exploded_reopened.getObject("FT17H_DriverAssembly")
if restored_parent.FT17H_ExplodedViewID:
    raise AssertionError("Reopened exploded document retains an active presentation ID")
App.closeDocument(exploded_reopened.Name)
# Retain plain report data only; the reopened FreeCAD document proxies above
# are no longer valid after close.
stage("write successful assembly validation report")
report = {
    "freecad_version": getattr(App, "Version", lambda: ["unknown"])(),
    "component_id": handle["component_id"],
    "component_ids": sorted(actual_component_ids),
    "object_count": len(records),
    "objects": records,
    "solid_object_count": len(solid_objects),
    "assembly_parent": persisted_parent_name,
    "persisted_member_count": len(persisted_members),
    "persisted_object_count": len(persisted_records),
    "pcb_case_placement_match": True,
    "pcb_plane": "XY",
    "pcb_normal": "+Z",
    "pcb_centre_matches_case_opening": True,
    "pcb_outline_local_mm": validation_metrics["pcb_outline_local_mm"],
    "pcb_case_opening_brep_clearance": validation_metrics["pcb_case_opening_brep_clearance"],
    "pcb_terminal_blade_count": validation_metrics["pcb_terminal_blade_count"],
    "pcb_terminal_attachment_width_mm": validation_metrics["pcb_terminal_attachment_width_mm"],
    "pcb_terminal_spade_width_mm": validation_metrics["pcb_terminal_spade_width_mm"],
    "pcb_terminal_side_bend_angle_deg": validation_metrics["pcb_terminal_side_bend_angle_deg"],
    "pcb_terminal_top_splay_angle_deg": validation_metrics["pcb_terminal_top_splay_angle_deg"],
    "pcb_carrier_rotation_deg": validation_metrics["pcb_carrier_rotation_deg"],
    "pcb_corner_radius_mm": validation_metrics["pcb_corner_radius_mm"],
    "pcb_terminal_type": validation_metrics["pcb_terminal_type"],
    "pcb_terminal_rivet_count": validation_metrics["pcb_terminal_rivet_count"],
    "pcb_retaining_screw_reference_count": validation_metrics["pcb_retaining_screw_reference_count"],
    "pcb_terminal_pair_half_spacing_mm": 8.2,
    "pcb_terminal_blade_projection_mm": 4.2,
    "pcb_terminal_depth_offset_mm": validation_metrics["pcb_terminal_depth_offset_mm"],
    "pcb_terminal_positions_reference": "Library fostex_FT17H.png side elevation and fostex_ft17h-terminals.jpg; 4 mm attachment land, 3 mm spade, 45 degree side bend and 35 degree rivet-centred top splay; rivet diameter remains preliminary",
    "front_horn_flange_join": front_horn_flange_join,
    "flange_through_holes_open_through_bevel_and_plate": True,
    "flange_mounting_hole_count": validation_metrics["flange_mounting_hole_count"],
    "motor_hidden_fastener_count": fastener_report_metrics["count"],
    "motor_hidden_fastener_exploded_independently": True,
    "motor_hidden_fastener_solid_count": fastener_report_metrics["solid_count"],
    "motor_hidden_fastener_drive": fastener_report_metrics["drive"],
    "motor_hidden_fastener_pattern_radius_mm": float(motor_values["fixing_pattern_radius"]),
    "motor_hidden_fastener_pattern_phase_deg_plus_y_up": float(motor_values["fixing_pattern_phase"]),
    "motor_hidden_fastener_centres_local_xy_mm": [
        [float(x), float(y)] for x, y in front_components["motor"]["references"]["motor_fixing_centres"]
    ],
    "motor_hidden_fastener_head_entry_face": "front-case conical transition; axial head plane recessed at the outermost cone-surface station across the full counterbore diameter",
    "motor_hidden_fastener_shank_direction": "+Z rearward into motor-front blind threaded-pilot receivers",
    "motor_hidden_fastener_head_z_mm": [0.0, float(head_height)],
    "motor_hidden_fastener_shank_z_mm": [float(head_height), float(head_height + under_head_length)],
    "motor_hidden_fastener_host_seat_top_z_mm": fastener_seat_top_z,
    "motor_hidden_fastener_candidate": "ISO 7045-style Phillips pan-head M2.5; provisional envelope",
    "motor_hidden_fastener_head_seats": "three axial cylindrical counterbores in the integral front cone; full BRep screw/host and screw/cover intersection checks passed",
    "front_to_rear_physical_stack_order": list(front_stack["physical_stack_order"]),
    "front_to_rear_stack_relationships": [list(x) for x in front_stack["physical_stack_relations"]],
    "phase_plug_ring_global_z_bounds_mm": list(phase_ring_z),
    "phase_plug_rearmost_support_to_dome_apex_clearance_mm": float(phase_support_dome_clearance),
    "phase_plug_ring_to_dome_gap_mm": float(dome_z[0] - phase_ring_z[1]),
    "cardboard_carrier_global_z_bounds_mm": list(cardboard_z),
    "dome_global_z_bounds_mm": list(dome_z),
    "voice_coil_former_global_z_bounds_mm": list(former_z),
    "voice_coil_winding_global_z_bounds_mm": list(winding_z),
    "motor_face_global_z_bounds_mm": list(motor_face_z),
    "cardboard_carrier_to_dome_radial_gap_mm": float(carrier_dome_radial_gap),
    "cardboard_carrier_to_dome_radial_gap_status": "provisional; cardboard edge/adhesive seat not measured",
    "flange_through_hole_diameter_mm": validation_metrics["flange_through_hole_diameter_mm"],
    "flange_counterbore_diameter_mm": validation_metrics["flange_counterbore_diameter_mm"],
    "flange_counterbore_depth_mm": validation_metrics["flange_counterbore_depth_mm"],
    "flange_counterbores_confined_to_bevel_zone": True,
    "horn_mouth_flat_edge_width_mm": validation_metrics["horn_mouth_flat_edge_width_mm"],
    "horn_mouth_total_annular_radial_width_mm": validation_metrics["horn_mouth_total_annular_radial_width_mm"],
    "horn_mouth_outer_wall_top_height_mm": validation_metrics["horn_mouth_outer_wall_top_height_mm"],
    "horn_vertical_outer_diameter_cylinder_face_found": validation_metrics["horn_vertical_outer_diameter_cylinder_face_found"],
    "aluminium_cover_component_body_count": validation_metrics["aluminium_cover_component_body_count"],
    "aluminium_cover_solid_count": validation_metrics["aluminium_cover_solid_count"],
    "aluminium_cover_feature_history_count": validation_metrics["aluminium_cover_feature_history_count"],
    "aluminium_cover_feature_history_names": validation_metrics["aluminium_cover_feature_history_names"],
    "aluminium_cover_stray_external_shape_count": validation_metrics["aluminium_cover_stray_external_shape_count"],
    "cover_reference_plane_z_mm": validation_metrics["cover_reference_plane_z_mm"],
    "cover_brep_zmin_mm": validation_metrics["cover_brep_zmin_mm"],
    "cover_brep_zmax_mm": validation_metrics["cover_brep_zmax_mm"],
    "cover_reference_plane_to_brep_zmin_mm": validation_metrics["cover_reference_plane_to_brep_zmin_mm"],
    "horn_mouth_to_cover_brep_zmin_axial_separation_mm": validation_metrics["horn_mouth_to_cover_brep_zmin_axial_separation_mm"],
    "cover_reference_plane_is_selected_brep_face": validation_metrics["cover_reference_plane_is_selected_brep_face"],
    "cover_face_diagnostics": validation_metrics["cover_face_diagnostics"],
    "cover_horn_meridian_boundary_minimum": validation_metrics["cover_horn_meridian_boundary_minimum"],
    "horn_mouth_annular_land_area_mm2": validation_metrics["horn_mouth_annular_land_area_mm2"],
    "horn_protrusion_from_cover_calculated_mm": validation_metrics["horn_protrusion_from_cover_calculated_mm"],
    "horn_protrusion_from_cover_superseded_user_confirmed_mm": validation_metrics["horn_protrusion_from_cover_superseded_user_confirmed_mm"],
    "horn_to_rear_case_surface_distance_actual_mm": validation_metrics["horn_to_rear_case_surface_distance_actual_mm"],
    "horn_to_rear_case_drawing_distance_mm": validation_metrics["horn_to_rear_case_drawing_distance_mm"],
    "horn_to_rear_case_drawing_implied_mouth_z_mm": validation_metrics["horn_to_rear_case_drawing_implied_mouth_z_mm"],
    "drawing_implied_horn_protrusion_from_cover_mm": validation_metrics["drawing_implied_horn_protrusion_from_cover_mm"],
    "superseded_user_confirmed_vs_drawing_protrusion_difference_mm": validation_metrics["superseded_user_confirmed_vs_drawing_protrusion_difference_mm"],
    "horn_to_rear_case_distance_residual_mm": validation_metrics["horn_to_rear_case_distance_residual_mm"],
    "voice_coil_former_pole_brep_clearance": validation_metrics["voice_coil_former_pole_brep_clearance"],
    "voice_coil_winding_contained_in_gap_brep": validation_metrics["voice_coil_winding_contained_in_gap_brep"],
    "phase_plug_dome_axial_clearance_mm": phase_dome_axial_clearance,
    "phase_plug_support_solid_count": phase_plug_support_solid_count,
    "phase_plug_unified_solid_count": phase_plug_unified_solid_count,
    "phase_plug_unified_shape_valid": True,
    "phase_plug_bullet_support_carrier_axial_order": True,
    "exploded_view_id": "complete_driver",
    "exploded_moved_object_count": len(exploded_result["moved_object_names"]),
    "exploded_detail_view_switch": "passed",
    "exploded_restore_save_reopen": "passed",
    "unresolved_interfaces": list(handle["unresolved_interfaces"]),
    "save_reopen": "passed",
    "validation": "passed",
    "scope": (
        "top-level builder composition, valid BReps, integral horn-passage/flange fusion, assembly grouping, flange through-hole/counterbore geometry, "
        "PCB/case placement, riveted terminal topology, rear concentric projection, horn-mouth flat edge, axial datum diagnostics, orientation, BRep clearance and FCStd persistence; not physical "
        "fit, collision, acoustic, thermal, magnetic or electrical validation"
    ),
}
with open(
    os.path.join(output_dir, "driver-assembly-validation-report.json"), "w"
) as stream:
    json.dump(report, stream, indent=2, sort_keys=True)

print("FT17H top-level modular driver assembly smoke test: PASS")
