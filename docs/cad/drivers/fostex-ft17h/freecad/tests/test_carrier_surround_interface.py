"""Source-level tests for the motor / carrier-surround interface."""
import unittest

from ft17h.components import carrier_surround, motor


class CarrierSurroundInterfaceTests(unittest.TestCase):
    def test_surround_consumes_motor_recess_dimensions(self):
        resolved = carrier_surround.resolve_parameters()
        interface = resolved["motor_interface"]
        self.assertEqual(interface["carrier_recess_inner_radius"], 11.5)
        self.assertEqual(interface["carrier_recess_outer_radius"], 12.5)
        self.assertEqual(interface["carrier_recess_depth"], 1.0)
        self.assertEqual(resolved["axial_thickness"], 0.8)
        self.assertLess(resolved["axial_thickness"], interface["carrier_recess_depth"])

    def test_motor_and_surround_share_two_independent_relief_angles(self):
        interface = motor.resolve_parameters()
        self.assertEqual(motor.lead_relief_angles(interface), (281.0, 101.0))
        surround = carrier_surround.resolve_parameters(motor_parameters={
            "lead_relief_angle_c": {"value": 275.0, "status": "preliminary",
                                    "provenance": "test override"},
            "lead_relief_angle_d": {"value": 42.0, "status": "preliminary",
                                    "provenance": "test override"},
        })
        self.assertEqual(
            motor.lead_relief_angles(surround["motor_interface"]),
            (275.0, 42.0),
        )
        self.assertNotEqual(
            (motor.lead_relief_angles(surround["motor_interface"])[1]
             - motor.lead_relief_angles(surround["motor_interface"])[0]) % 360,
            180.0,
        )

    def test_relief_geometry_parameters_are_shared(self):
        values = motor.resolve_parameters()
        self.assertEqual(values["lead_relief_count"], 2)
        self.assertEqual(values["lead_relief_depth"], 0.5)
        self.assertEqual(values["lead_relief_semicircle_radius"], 0.5)
        self.assertEqual(values["lead_relief_width"], 1.0)
        points = motor.lead_relief_tangent_points(values)
        self.assertEqual(len(points), 2)
        radius = values["gap_outer_id"] / 2.0
        for x, y in points:
            self.assertAlmostEqual((x * x + y * y) ** 0.5, radius)

    def test_motor_fixing_pattern_is_reference_only(self):
        values = motor.resolve_parameters()
        centres = motor.fixing_pattern_centres(values)
        self.assertEqual(len(centres), 3)
        for x, y in centres:
            self.assertAlmostEqual((x * x + y * y) ** 0.5, 24.7)
        # The builder exposes coordinates, not inferred screw solids or bores.
        self.assertIn("fixing_pattern_radius", motor.DEFAULT_PARAMETERS)

    def test_surround_cannot_exceed_recess_depth(self):
        with self.assertRaises(ValueError):
            carrier_surround.resolve_parameters({"axial_thickness": 1.1})

    def test_motor_rejects_non_nested_recess(self):
        with self.assertRaises(ValueError):
            motor.resolve_parameters({"carrier_recess_outer_radius": 10.0})


if __name__ == "__main__":
    unittest.main()
