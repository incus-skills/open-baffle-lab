"""FreeCAD-independent tests for the paired case-opening / terminal-PCB contract."""
import sys
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.components.front_case import terminal_cutout_interface
from ft17h.components.terminal_pcb import (
    COMPONENT_ID, DEFAULT_PARAMETERS, resolve_parameters,
)


class TerminalPCBInterfaceTests(unittest.TestCase):
    def test_pcb_width_and_centre_are_derived_from_case_opening(self):
        resolved = resolve_parameters()
        opening = resolved["opening"]
        self.assertEqual(COMPONENT_ID, "terminal_pcb")
        self.assertEqual(opening["opening_width"], 29.6)
        self.assertEqual(opening["opening_height"], 5.3)
        self.assertEqual(opening["centre_from_rear"], 22.0)
        self.assertEqual(opening["centre_z"], 16.5)
        self.assertAlmostEqual(resolved["board_width"], 29.2)
        self.assertAlmostEqual(resolved["board_depth"], 8.0)
        self.assertEqual(resolved["board_thickness"], 1.0)
        self.assertEqual(resolved["board_centre"], (0.0, -26.0, 16.5))
        self.assertEqual(resolved["board_entry_edge_y"], -30.0)
        self.assertEqual(resolved["terminal_depth_offset"], 0.0)
        self.assertEqual(DEFAULT_PARAMETERS["terminal_depth_offset"]["status"], "preliminary")
        self.assertEqual(DEFAULT_PARAMETERS["board_depth"]["status"],
                         "preliminary")
        self.assertEqual(DEFAULT_PARAMETERS["board_thickness"]["status"],
                         "preliminary")

    def test_board_depth_is_independent_of_opening_height(self):
        resolved = resolve_parameters(case_parameters={
            "terminal_cutout_height": {"value": 6.0, "unit": "mm",
                                       "status": "user_confirmed",
                                       "provenance": "test override"}
        })
        self.assertEqual(resolved["board_depth"], 8.0)
        self.assertEqual(resolved["board_thickness"], 1.0)
        self.assertEqual(resolved["opening"]["opening_height"], 6.0)

    def test_case_parameter_change_propagates_to_board_width(self):
        resolved = resolve_parameters(case_parameters={
            "terminal_cutout_width": {"value": 30.0, "unit": "mm",
                                      "status": "user_confirmed",
                                      "provenance": "test override"}
        })
        self.assertAlmostEqual(resolved["board_width"], 29.6)
        self.assertEqual(resolved["opening"]["opening_width"], 30.0)

    def test_pcb_clearance_must_leave_positive_outline(self):
        with self.assertRaises(ValueError):
            resolve_parameters({"edge_clearance": 15.0})

    def test_board_thickness_must_fit_opening_height(self):
        with self.assertRaises(ValueError):
            resolve_parameters({"board_thickness": 5.3})

    def test_terminal_depth_offset_remains_inside_carrier_and_editable(self):
        resolved = resolve_parameters({"terminal_depth_offset": 1.0})
        self.assertEqual(resolved["terminal_depth_offset"], 1.0)
        with self.assertRaises(ValueError):
            resolve_parameters({"terminal_depth_offset": 4.0})

    def test_case_opening_remains_case_owned(self):
        opening = terminal_cutout_interface()
        self.assertEqual(opening["centre_x"], 0.0)
        self.assertEqual(opening["centre_y"], -30.0)
        self.assertEqual(opening["centre_z"], 16.5)
        self.assertEqual(opening["centre_from_rear"], 22.0)


if __name__ == "__main__":
    unittest.main()
