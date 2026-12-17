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
    assert result["pattern_phase"] == pytest.approx(84.2, abs=1e-9)
    assert p["fixing_pattern_count"] == 3
    assert p["hidden_screw_pattern_radius"] == pytest.approx(p["fixing_pattern_radius"])
    assert result["centres"] == fixing_pattern_centres(p)
    assert result["centres"] == hidden_screw_centres(p)

    radii = [math.hypot(x, y) for x, y in result["centres"]]
    angles = sorted(_angle(x, y) for x, y in result["centres"])
    assert radii == pytest.approx([24.7] * 3, abs=1e-9)
    assert angles == pytest.approx([84.2, 204.2, 324.2], abs=1e-6)
    expected_centres = (
        (2.4960905404, 24.5735535081),
        (-22.5293668695, -10.1250989359),
        (20.0332763290, -14.4484545722),
    )
    for actual, expected in zip(result["centres"], expected_centres):
        assert actual == pytest.approx(expected, abs=1e-8)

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


def test_candidate_head_fits_front_face_counterbore_and_plate_envelope():
    result = resolve_parameters()
    p = result["motor_parameters"]
    assert p["hidden_screw_head_diameter"] < p["hidden_screw_counterbore_diameter"]
    assert p["hidden_screw_head_height"] <= p["hidden_screw_counterbore_depth"]
    assert p["hidden_screw_clearance_bore_diameter"] < p["hidden_screw_counterbore_diameter"]
    assert result["pattern_radius"] + p["hidden_screw_counterbore_diameter"] / 2.0 < p["front_plate_radius"]
    assert result["length"] == 8.0  # Under-head length, independent of head height.
    assert result["head_entry_face"] == "rear-facing motor-plate plane, local Z=front_plate_depth"
    assert result["shank_axis_direction"] == "-Z forward through motor face toward horn/front-case stack"
    assert result["head_z_interval"] == pytest.approx((1.2, 3.0))
    assert result["counterbore_z_interval"] == pytest.approx((1.2, 3.0))
    assert result["shank_z_interval"] == pytest.approx((-6.8, 1.2))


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
