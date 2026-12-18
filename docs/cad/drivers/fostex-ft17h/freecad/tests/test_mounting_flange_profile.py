"""Pure-Python tests for the FT17H horn-coupled flange meridian."""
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

    def test_cone_visible_rim_is_derived_from_horn_outer_land(self):
        interface = mounting_flange.resolve_conical_interface()
        self.assertAlmostEqual(interface["horn_mouth_outer_rim_radius"], 21.6)
        self.assertAlmostEqual(
            interface["horn_mouth_outer_rim_station_z"], -7.20014303768963
        )
        self.assertAlmostEqual(interface["front_cone_height"], 7.20014303768963)
        self.assertAlmostEqual(interface["image_derived_height_reference"], 7.5)

    def test_profile_contains_hidden_overlap_then_direct_external_slope(self):
        interface = mounting_flange.resolve_conical_interface()
        points = mounting_flange.conical_transition_profile()
        self.assertEqual(len(points), 5)
        self.assertAlmostEqual(points[0][0], 20.75)  # central interface/root
        self.assertAlmostEqual(points[0][1], -7.50014303768963)
        self.assertAlmostEqual(points[1][0], 21.6)   # actual horn outer rim
        self.assertAlmostEqual(points[1][1], -7.20014303768963)
        self.assertEqual(points[2], (32.5, 0.0))
        self.assertEqual(points[3], (32.5, 3.0))
        self.assertEqual(points[4], (20.75, 3.0))
        # The visible slope starts at the horn land's outer edge; the first
        # segment is a construction overlap buried inside the horn BRep.
        self.assertEqual(
            points[1],
            (interface["horn_mouth_outer_rim_radius"],
             interface["horn_mouth_outer_rim_station_z"]),
        )

    def test_horn_and_placement_parameter_changes_propagate_to_rim(self):
        parameters = {"cover_id": {"value": 44.0, "unit": "mm"}}
        horn_parameters = {
            "horn_mouth_id": {"value": 42.0, "unit": "mm"},
            "horn_wall_thickness": {"value": 0.9, "unit": "mm"},
            "horn_mouth_flat_width": {"value": 1.0, "unit": "mm"},
        }
        interface = mounting_flange.resolve_conical_interface(
            parameters, horn_parameters, horn_placement_z=-8.1
        )
        self.assertAlmostEqual(interface["front_cone_root_radius"], 22.0)
        self.assertAlmostEqual(interface["front_cone_rim_radius"], 22.9)
        self.assertAlmostEqual(
            interface["front_cone_rim_station_z"],
            -8.1 + interface["horn_mouth_outer_rim_local_z"],
        )
        self.assertAlmostEqual(
            interface["front_cone_height"],
            -interface["front_cone_rim_station_z"],
        )

    def test_derived_rim_cannot_be_overridden_independently(self):
        with self.assertRaisesRegex(ValueError, "cannot be overridden independently"):
            mounting_flange.conical_transition_profile({
                "front_cone_rim_radius": {"value": 21.0, "unit": "mm"}
            })

    def test_screw_seat_uses_the_same_resolved_horn_rim_and_slope(self):
        horn_parameters = {
            "horn_mouth_id": {"value": 42.0, "unit": "mm"},
            "horn_wall_thickness": {"value": 0.9, "unit": "mm"},
            "horn_mouth_flat_width": {"value": 1.0, "unit": "mm"},
        }
        parameters = {"cover_id": {"value": 44.0, "unit": "mm"}}
        interface = mounting_flange.resolve_conical_interface(
            parameters, horn_parameters, -8.1
        )
        datum = mounting_flange.motor_screw_seat_datum(
            parameters, {}, horn_parameters, -8.1
        )
        expected_slope = (
            interface["front_cone_base_station_z"]
            - interface["front_cone_rim_station_z"]
        ) / (
            interface["front_cone_base_radius"]
            - interface["front_cone_rim_radius"]
        )
        self.assertAlmostEqual(datum["cone_radial_slope"], expected_slope)
        self.assertAlmostEqual(
            datum["cone_rim_radius"], interface["front_cone_rim_radius"]
        )
        self.assertAlmostEqual(
            datum["cone_rim_station_z"], interface["front_cone_rim_station_z"]
        )

    def test_motor_screw_seat_is_below_full_sloped_head_envelope(self):
        datum = mounting_flange.motor_screw_seat_datum()
        self.assertAlmostEqual(datum["cone_surface_z_at_centre"], -5.1523959352)
        self.assertAlmostEqual(datum["seat_outer_radius"], 27.15)
        self.assertAlmostEqual(datum["seat_top_z"], -3.5340151607)
        self.assertGreater(
            datum["seat_top_z"], datum["cone_surface_z_at_centre"]
        )

    def test_motor_screw_seat_rejects_central_root_outside_transition(self):
        with self.assertRaisesRegex(ValueError, "mouth ID radius"):
            mounting_flange.motor_screw_seat_datum({"cover_id": 60.0})

    def test_join_overlap_must_remain_inside_horn_mouth_land(self):
        with self.assertRaisesRegex(ValueError, "remain inside the horn"):
            mounting_flange.conical_transition_profile({
                "front_cone_join_overlap_depth": {"value": 1.0, "unit": "mm"}
            })

    def test_rejects_non_positive_cone_height(self):
        with self.assertRaisesRegex(ValueError, "must be positive"):
            mounting_flange.resolve_conical_interface(horn_placement_z=1.0)


if __name__ == "__main__":
    unittest.main()
