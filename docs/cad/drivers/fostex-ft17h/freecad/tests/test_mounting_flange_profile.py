"""Pure-Python tests for the FT17H flange and conical-transition meridian."""
import sys
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.components import mounting_flange


class MountingFlangeProfileTests(unittest.TestCase):
    def test_integral_conical_transition_uses_drawing_interfaces(self):
        points = mounting_flange.section_profile()
        self.assertEqual(points[0], (20.75, -7.5))
        self.assertEqual(points[1], (32.5, 0.0))
        self.assertEqual(points[2], (32.5, -0.8))
        self.assertEqual(points[3], (43.5, 0.0))
        self.assertEqual(points[4], (43.5, 3.0))
        self.assertEqual(points[5], (20.75, 3.0))

    def test_cone_height_can_be_overridden_without_changing_interfaces(self):
        points = mounting_flange.section_profile({
            "front_cone_height": {
                "value": 8.0,
                "unit": "mm",
                "status": "provisional_parameter",
                "provenance": "test override",
            }
        })
        self.assertEqual(points[0], (20.75, -8.0))
        self.assertEqual(points[1], (32.5, 0.0))
        self.assertEqual(points[2], (32.5, -0.8))

    def test_rejects_non_positive_cone_height(self):
        with self.assertRaisesRegex(ValueError, "must be positive"):
            mounting_flange.section_profile({"front_cone_height": 0.0})


if __name__ == "__main__":
    unittest.main()
