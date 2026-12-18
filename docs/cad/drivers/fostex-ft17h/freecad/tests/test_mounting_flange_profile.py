"""Pure-Python tests for the FT17H flange and conical-transition meridian."""
import sys
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.components import mounting_flange


class MountingFlangeProfileTests(unittest.TestCase):
    def test_existing_flange_and_shoulder_profile_is_preserved(self):
        points = mounting_flange.section_profile()
        self.assertEqual(points, [
            (20.75, 0.0), (32.5, 0.0), (32.5, -0.8),
            (43.5, 0.0), (43.5, 3.0), (20.75, 3.0),
        ])

    def test_integral_conical_transition_is_a_solid_annular_frustum(self):
        points = mounting_flange.conical_transition_profile()
        self.assertEqual(points, [
            (20.75, -7.5), (32.5, 0.0),
            (32.5, 3.0), (20.75, 3.0),
        ])

    def test_cone_height_can_be_overridden_without_changing_interfaces(self):
        points = mounting_flange.conical_transition_profile({
            "front_cone_height": {
                "value": 8.0,
                "unit": "mm",
                "status": "provisional_parameter",
                "provenance": "test override",
            }
        })
        self.assertEqual(points[0], (20.75, -8.0))
        self.assertEqual(points[1], (32.5, 0.0))

    def test_external_slope_starts_at_upper_horn_rim_without_intermediate_lip(self):
        points = mounting_flange.conical_transition_profile()
        # One sloping segment starts at the rim and reaches the Ø65 base.
        # No separate radial step or projecting lip is inserted at the rim.
        self.assertEqual(points[0], (20.75, -7.5))
        self.assertEqual(points[1], (32.5, 0.0))
        self.assertEqual(points[2], (32.5, 3.0))
        self.assertEqual(len(points), 4)

    def test_rim_radius_and_base_station_are_editable_parameters(self):
        parameters = {
            "cover_id": {"value": 42.0, "unit": "mm"},
            "front_cone_rim_radius": {
                "value": 21.0, "unit": "mm",
                "status": "provisional_parameter",
                "provenance": "test perturbation",
            },
            "front_cone_base_station_z": {
                "value": 0.25, "unit": "mm",
                "status": "provisional_parameter",
                "provenance": "test perturbation",
            },
        }
        points = mounting_flange.conical_transition_profile(parameters)
        self.assertEqual(points[0], (21.0, -7.25))
        self.assertEqual(points[1], (32.5, 0.25))
        self.assertEqual(points[2], (32.5, 3.0))

    def test_screw_seat_uses_the_named_upper_horn_rim_radius(self):
        parameters = {
            "cover_id": {"value": 42.0, "unit": "mm"},
            "front_cone_rim_radius": {
                "value": 21.0, "unit": "mm",
                "status": "provisional_parameter",
                "provenance": "test perturbation",
            }
        }
        datum = mounting_flange.motor_screw_seat_datum(parameters)
        expected_slope = 7.5 / (32.5 - 21.0)
        self.assertAlmostEqual(datum["cone_radial_slope"], expected_slope)

    def test_motor_screw_seat_is_below_full_sloped_head_envelope(self):
        datum = mounting_flange.motor_screw_seat_datum()
        self.assertAlmostEqual(datum["cone_surface_z_at_centre"], -4.9787234043)
        self.assertAlmostEqual(datum["seat_outer_radius"], 27.15)
        self.assertAlmostEqual(datum["seat_top_z"], -3.4148936170)
        self.assertGreater(
            datum["seat_top_z"], datum["cone_surface_z_at_centre"]
        )

    def test_motor_screw_seat_rejects_counterbore_outside_conical_transition(self):
        with self.assertRaisesRegex(ValueError, "conical transition"):
            mounting_flange.motor_screw_seat_datum(
                {"cover_id": 60.0},
                {"fixing_pattern_radius": 24.7,
                 "hidden_screw_head_diameter": 4.7},
            )

    def test_rejects_non_positive_cone_height(self):
        with self.assertRaisesRegex(ValueError, "must be positive"):
            mounting_flange.conical_transition_profile({"front_cone_height": 0.0})


if __name__ == "__main__":
    unittest.main()
