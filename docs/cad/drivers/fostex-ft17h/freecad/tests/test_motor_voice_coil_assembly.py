"""Tests for shared motor / voice-coil assembly interface propagation."""
import unittest

from ft17h.assembly.motor_voice_coil import interface_context


class MotorVoiceCoilAssemblyTests(unittest.TestCase):
    def test_defaults_are_resolved_from_authoritative_motor_parameters(self):
        context = interface_context()
        self.assertEqual(context, {
            "pole_piece_od": 13.3,
            "gap_outer_id": 16.2,
            "gap_axial_start": -1.0,
            "gap_axial_end": 3.0,
            "magnetic_gap_radial_clearance": 1.45,
            "pole_piece_top_z": 3.0,
        })

    def test_radial_bore_is_derived_from_single_clearance_parameter(self):
        context = interface_context({
            "pole_piece_od": {"value": 13.4},
            "magnetic_gap_radial_clearance": {"value": 1.3},
            "front_plate_depth": {"value": 3.2},
            "gap_axial_start": {"value": -0.8},
        })
        self.assertEqual(context["pole_piece_od"], 13.4)
        self.assertAlmostEqual(context["gap_outer_id"], 16.0)
        self.assertEqual(context["gap_axial_start"], -0.8)
        self.assertEqual(context["gap_axial_end"], 3.2)
        self.assertEqual(context["pole_piece_top_z"], 3.2)

    def test_legacy_outer_diameter_override_does_not_break_gap_contract(self):
        context = interface_context({
            "pole_piece_od": 13.4,
            "magnetic_gap_radial_clearance": 1.3,
            "gap_outer_id": 99.0,
        })
        self.assertAlmostEqual(context["gap_outer_id"], 16.0)

    def test_gap_axial_end_cannot_override_front_plate_datum(self):
        with self.assertRaisesRegex(ValueError, "derived from front_plate_depth"):
            interface_context({"gap_axial_end": {"value": 4.0}})


if __name__ == "__main__":
    unittest.main()
