"""FreeCAD-independent checks for the flange-registered concealed motor screws."""
import math
import sys
from pathlib import Path

import pytest

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.components.fasteners import resolve_parameters
from ft17h.components.motor import (
    fixing_pattern_centres,
    hidden_screw_centres,
    registration_feature_centres,
)


def _angle(x, y):
    return math.degrees(math.atan2(y, x)) % 360.0


def test_three_motor_screws_use_four_flange_hole_registered_pattern():
    result = resolve_parameters()
    p = result["motor_parameters"]
    assert result["location_count"] == 3
    assert result["geometry_state"] == "provisional_parametric_screw_solids"
    assert result["drive"] == "Phillips crosshead"
    assert result["candidate_standard"] == "ISO 7045-style pan head, M2.5 candidate"

    assert result["pattern_radius"] == pytest.approx(24.7, abs=1e-9)
    # Original 2026-12-11 registration: 126.8 px / 195.1 px times
    # the drawing-defined Ø76 mm flange PCD radius (38 mm).
    assert result["pattern_radius"] == pytest.approx(126.8 / 195.1 * 38.0, abs=0.01)
    assert result["pattern_phase"] == pytest.approx(90.0, abs=1e-9)
    assert p["fixing_pattern_count"] == 3
    assert p["hidden_screw_pattern_radius"] == pytest.approx(p["fixing_pattern_radius"])
    assert result["centres"] == fixing_pattern_centres(p)
    assert result["centres"] == hidden_screw_centres(p)

    radii = [math.hypot(x, y) for x, y in result["centres"]]
    angles = sorted(_angle(x, y) for x, y in result["centres"])
    assert radii == pytest.approx([24.7] * 3, abs=1e-9)
    assert angles == pytest.approx([90.0, 210.0, 330.0], abs=1e-6)
    expected_centres = (
        (0.0, 24.7),
        (-21.3908274735, -12.35),
        (21.3908274735, -12.35),
    )
    for actual, expected in zip(result["centres"], expected_centres):
        assert actual == pytest.approx(expected, abs=1e-5)

    # The separate central three-point drawing datum is still present, but it
    # is not used as a screw-seat pattern.
    central = registration_feature_centres(p)
    assert len(central) == 3
    assert math.hypot(*central[0]) == pytest.approx(7.1)
    assert math.hypot(*result["centres"][0]) > 3.0 * math.hypot(*central[0])

    # Candidate head seats fit within the motor plate; the four flange screws
    # remain a separate pattern on the flange's Ø76 PCD.
    outer_head_radius = (
        result["pattern_radius"] + result["motor_parameters"]["hidden_screw_counterbore_diameter"] / 2.0
    )
    assert outer_head_radius < p["front_plate_radius"]
    assert p["fixing_pattern_radius"] < 38.0


def test_motor_screws_follow_authoritative_pattern_overrides():
    result = resolve_parameters({
        "motor_parameters": {
            "registration_feature_radius": 7.1,
            "fixing_pattern_radius": 26.0,
            "fixing_pattern_phase": 100.0,
            "hidden_screw_head_diameter": 4.8,
        }
    })
    assert result["location_count"] == 3
    assert result["pattern_radius"] == 26.0
    assert result["pattern_phase"] == 100.0
    assert result["head_diameter"] == 4.8
    assert result["motor_parameters"]["hidden_screw_pattern_radius"] == 26.0
    assert result["centres"][0] == pytest.approx((
        26.0 * math.cos(math.radians(100.0)),
        26.0 * math.sin(math.radians(100.0)),
    ))


def test_hidden_screw_radius_alias_cannot_diverge_from_flange_registered_pattern():
    with pytest.raises(ValueError, match="compatibility alias"):
        resolve_parameters({"motor_parameters": {
            "fixing_pattern_radius": 25.0,
            "hidden_screw_pattern_radius": 10.8,
        }})


def test_candidate_head_faces_cone_and_shank_runs_rearward_through_motor():
    result = resolve_parameters()
    p = result["motor_parameters"]
    assert p["hidden_screw_head_diameter"] < p["hidden_screw_counterbore_diameter"]
    assert p["hidden_screw_head_height"] <= p["hidden_screw_counterbore_depth"]
    assert p["hidden_screw_thread_minor_diameter"] < p["hidden_screw_shank_diameter"]
    assert p["hidden_screw_thread_engagement"] <= p["front_plate_depth"]
    assert p["hidden_screw_clearance_bore_diameter"] < p["hidden_screw_counterbore_diameter"]
    assert result["pattern_radius"] + p["hidden_screw_counterbore_diameter"] / 2.0 < p["front_plate_radius"]
    assert result["length"] == 8.0  # Standalone seed; assembly derives installed length.
    assert result["head_entry_face"] == "front-case conical surface, local cone Z datum"
    assert result["shank_axis_direction"] == "+Z rearward from cone into motor face"
    assert result["head_z_interval"] == pytest.approx((0.0, 1.8))
    assert result["counterbore_z_interval"] == pytest.approx((0.0, 1.8))
    assert result["shank_z_interval"] == pytest.approx((1.8, 9.8))


def test_inconsistent_candidate_seat_parameters_are_rejected():
    with pytest.raises(ValueError):
        resolve_parameters({"motor_parameters": {"hidden_screw_head_diameter": 5.2}})
    with pytest.raises(ValueError):
        resolve_parameters({"motor_parameters": {"hidden_screw_counterbore_depth": 3.1}})
    with pytest.raises(ValueError):
        resolve_parameters({"motor_parameters": {"fixing_pattern_count": 4}})


def test_motor_case_joint_records_provisional_registered_fastener_geometry():
    from ft17h.interfaces import INTERFACES
    joint = next(i for i in INTERFACES if i.interface_id == "motor_hidden_fastener_joint")
    assert joint.status == "provisional_candidate_geometry_constructed"
    assert "thread form and substrate engagement" in joint.unresolved


if __name__ == "__main__":
    import unittest
    unittest.main()



def test_motor_thread_pilot_is_blind_and_smaller_than_candidate_shank():
    from ft17h.components.motor import resolve_parameters as resolve_motor
    p = resolve_motor()
    assert p["hidden_screw_thread_minor_diameter"] == pytest.approx(2.05)
    assert p["hidden_screw_thread_engagement"] == pytest.approx(2.5)
    assert p["hidden_screw_thread_engagement"] < p["front_plate_depth"]
    assert p["hidden_screw_thread_minor_diameter"] < p["hidden_screw_shank_diameter"]


def test_conical_head_seat_datum_and_assembled_underhead_length():
    motor = resolve_parameters()["motor_parameters"]
    inner_radius, outer_radius, cone_height = 20.75, 32.5, 7.5
    radius = motor["fixing_pattern_radius"]
    cone_z = -cone_height + ((radius - inner_radius) / (outer_radius - inner_radius)) * cone_height
    assert cone_z == pytest.approx(-4.9787234043)
    # The axial counterbore opens at the highest conical station across its
    # full recess radius, not at the cone centreline where the sloped surface
    # would leave part of the cylindrical opening capped.
    seat_outer_radius = radius + motor["hidden_screw_counterbore_diameter"] / 2.0
    seat_inner_radius = radius - motor["hidden_screw_counterbore_diameter"] / 2.0
    seat_top_z = -cone_height + ((seat_outer_radius - inner_radius) / (outer_radius - inner_radius)) * cone_height
    seat_opening_surface_z = -cone_height + ((seat_inner_radius - inner_radius) / (outer_radius - inner_radius)) * cone_height
    seat_opening_z = seat_opening_surface_z - 0.1
    seat_floor_z = seat_top_z + motor["hidden_screw_counterbore_depth"]
    assert seat_top_z == pytest.approx(-3.4148936170)
    assert seat_opening_surface_z == pytest.approx(-6.5425531915)
    assert seat_opening_z == pytest.approx(-6.6425531915)
    assert seat_floor_z == pytest.approx(-1.6148936170)
    assert seat_floor_z - seat_opening_z > motor["hidden_screw_counterbore_depth"]
    motor_front_z = 10.8
    head_bearing_z = seat_top_z + motor["hidden_screw_head_height"]
    length = motor_front_z + motor["hidden_screw_thread_engagement"] - head_bearing_z
    assert length == pytest.approx(14.9148936170)
    assert length > motor["hidden_screw_length"]
