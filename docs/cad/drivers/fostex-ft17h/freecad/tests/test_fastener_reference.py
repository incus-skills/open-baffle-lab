"""FreeCAD-independent checks for hidden-fastener reference ownership."""
import sys
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.components.fasteners import resolve_parameters


def test_fastener_locations_are_inherited_from_motor_pattern():
    result = resolve_parameters()
    assert result["location_count"] == 3
    assert result["geometry_state"] == "reference_locations_only"
    assert result["fastener_identity"] is None
    assert result["hole_geometry"] is None


def test_fastener_location_pattern_tracks_motor_parameter_changes():
    result = resolve_parameters({
        "motor_parameters": {
            "fixing_pattern_radius": {
                "value": 25.0, "unit": "mm", "status": "preliminary",
                "provenance": "Test-only override",
            },
            "fixing_pattern_phase": 0.0,
        }
    })
    assert result["centres"][0] == (25.0, 0.0)
    assert result["centres"][1][0] < 0.0
    assert result["centres"][2][0] < 0.0


def test_fastener_identity_and_host_holes_remain_unresolved():
    result = resolve_parameters()
    assert result["fastener_identity"] is None
    assert result["hole_geometry"] is None
