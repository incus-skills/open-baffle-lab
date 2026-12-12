"""Tests for shared motor / voice-coil assembly interface propagation."""
import unittest

from ft17h.assembly.motor_voice_coil import interface_context


class MotorVoiceCoilAssemblyTests(unittest.TestCase):
    def test_defaults_are_taken_from_motor_builder_parameters(self):
        context = interface_context()
        self.assertEqual(context, {
            "pole_piece_od": 13.3,
            "gap_outer_id": 16.2,
            "gap_axial_start": -1.0,
            "gap_axial_end": 3.5,
        })

    def test_overrides_propagate_as_values_or_parameter_records(self):
        context = interface_context({
            "pole_piece_od": {"value": 13.4},
            "gap_outer_id": 16.4,
            "gap_axial_start": -0.8,
            "gap_axial_end": 3.8,
        })
        self.assertEqual(context["pole_piece_od"], 13.4)
        self.assertEqual(context["gap_outer_id"], 16.4)
        self.assertEqual(context["gap_axial_start"], -0.8)
        self.assertEqual(context["gap_axial_end"], 3.8)


if __name__ == "__main__":
    unittest.main()
