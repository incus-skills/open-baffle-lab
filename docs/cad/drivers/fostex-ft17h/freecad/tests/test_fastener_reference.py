"""FreeCAD-independent checks for concealed Phillips motor fasteners."""
import sys
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.components.fasteners import resolve_parameters


def test_three_phillips_candidates_use_motor_registration_pattern_not_outer_pattern():
    result = resolve_parameters()
    assert result["location_count"] == 3
    assert result["geometry_state"] == "provisional_parametric_screw_solids"
    assert result["drive"] == "Phillips crosshead"
    assert result["candidate_standard"] == "ISO 7045-style pan head, M2.5 candidate"
    assert abs(result["pattern_radius"] - 10.8) < 1e-9
    assert abs((result["centres"][0][0] ** 2 + result["centres"][0][1] ** 2) ** 0.5 - 10.8) < 1e-9
    assert result["pattern_radius"] - result["motor_parameters"]["hidden_screw_counterbore_diameter"] / 2 > result["motor_parameters"]["gap_outer_id"] / 2


def test_hidden_screw_parameters_are_independent_of_outer_flange_fixing_pattern():
    result = resolve_parameters({
        "motor_parameters": {
            "registration_feature_radius": 7.1,
            "hidden_screw_pattern_radius": 11.0,
            "fixing_pattern_radius": 25.0,
            "fixing_pattern_phase": 0.0,
            "hidden_screw_head_diameter": 4.8,
        }
    })
    assert result["location_count"] == 3
    assert abs(max(x for x, y in result["centres"]) - 9.526279441628825) < 1e-8
    assert result["pattern_radius"] == 11.0
    assert result["head_diameter"] == 4.8
    assert result["motor_parameters"]["fixing_pattern_radius"] == 25.0


def test_candidate_head_fits_independently_parameterized_counterbore():
    result = resolve_parameters()
    p = result["motor_parameters"]
    assert p["hidden_screw_head_diameter"] < p["hidden_screw_counterbore_diameter"]
    assert p["hidden_screw_head_height"] <= p["hidden_screw_counterbore_depth"]
    assert p["hidden_screw_clearance_bore_diameter"] < p["hidden_screw_counterbore_diameter"]
    assert p["hidden_screw_pattern_radius"] - p["hidden_screw_counterbore_diameter"] / 2 > p["gap_outer_id"] / 2
    assert p["hidden_screw_length"] > p["hidden_screw_head_height"]


def test_inconsistent_candidate_seat_parameters_are_rejected():
    import pytest
    with pytest.raises(ValueError):
        resolve_parameters({"motor_parameters": {"hidden_screw_head_diameter": 5.2}})
    with pytest.raises(ValueError):
        resolve_parameters({"motor_parameters": {"hidden_screw_counterbore_depth": 3.1}})


def test_motor_case_joint_records_constructed_provisional_fastener_geometry():
    from ft17h.interfaces import INTERFACES
    joint = next(i for i in INTERFACES if i.interface_id == "motor_hidden_fastener_joint")
    assert joint.status == "provisional_candidate_geometry_constructed"
    assert "hole diameter/depth and counterbore/seat geometry" not in joint.unresolved
    assert "thread form and substrate engagement" in joint.unresolved
