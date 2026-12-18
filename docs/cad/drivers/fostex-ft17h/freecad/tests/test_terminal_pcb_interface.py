"""FreeCAD-independent tests for the paired case-opening / terminal-PCB contract."""
import math
import sys
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.components.front_case import terminal_cutout_interface
from ft17h.components.terminal_pcb import (
    COMPONENT_ID, DEFAULT_PARAMETERS, board_outline_points, resolve_parameters,
    terminal_plan_angle,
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
        self.assertEqual(resolved["board_corner_radius"], 1.0)
        self.assertEqual(resolved["board_edge_notch_width"], 8.5)
        self.assertEqual(resolved["board_edge_notch_depth"], 1.4)
        self.assertEqual(resolved["board_notch_corner_radius"], 0.35)
        self.assertEqual(resolved["carrier_rotation_deg"], 180.0)
        self.assertAlmostEqual(resolved["opening"]["azimuth_deg"], 270.0)
        self.assertAlmostEqual(resolved["opening"]["centre_x"], -30.0)
        self.assertAlmostEqual(resolved["opening"]["centre_y"], 0.0)
        self.assertAlmostEqual(resolved["board_centre"][0], -26.0)
        self.assertAlmostEqual(resolved["board_centre"][1], 0.0)
        self.assertEqual(resolved["board_centre"][2], 16.5)
        self.assertAlmostEqual(resolved["board_entry_edge_y"], 0.0)
        self.assertAlmostEqual(resolved["combined_rotation_deg"], 450.0)
        # The opening is on -X. The PCB width axis is tangent (+Y), and its
        # depth axis is radial (-X). This is the paired 180-degree correction
        # from the previous +X registration, not an independent board move.
        width_axis = (
            math.cos(math.radians(resolved["combined_rotation_deg"])),
            math.sin(math.radians(resolved["combined_rotation_deg"])),
        )
        depth_axis = (-width_axis[1], width_axis[0])
        self.assertAlmostEqual(abs(width_axis[1]), 1.0)
        self.assertAlmostEqual(width_axis[0], 0.0, places=7)
        self.assertAlmostEqual(depth_axis[0], -1.0)
        self.assertAlmostEqual(depth_axis[1], 0.0, places=7)
        self.assertEqual(resolved["terminal_depth_offset"], 0.0)
        self.assertEqual(DEFAULT_PARAMETERS["terminal_depth_offset"]["status"], "preliminary")
        self.assertEqual(resolved["terminal_attachment_width"], 4.0)
        self.assertEqual(resolved["terminal_blade_width"], 3.0)
        self.assertEqual(resolved["terminal_shoulder_length"], 0.8)
        self.assertEqual(resolved["terminal_tip_chamfer"], 0.5)
        self.assertEqual(resolved["terminal_rivet_head_diameter"], 2.4)
        self.assertEqual(resolved["terminal_rivet_head_height"], 0.3)
        self.assertEqual(resolved["terminal_bend_angle"], 45.0)
        self.assertEqual(resolved["terminal_top_splay_angle"], 35.0)
        self.assertEqual(DEFAULT_PARAMETERS["terminal_attachment_width"]["status"], "user_confirmed")
        self.assertEqual(DEFAULT_PARAMETERS["terminal_blade_width"]["status"], "user_confirmed")
        self.assertEqual(DEFAULT_PARAMETERS["terminal_shoulder_length"]["status"], "preliminary")
        self.assertEqual(DEFAULT_PARAMETERS["terminal_tip_chamfer"]["status"], "preliminary")
        self.assertEqual(DEFAULT_PARAMETERS["terminal_rivet_head_diameter"]["status"], "preliminary")
        self.assertEqual(DEFAULT_PARAMETERS["terminal_bend_angle"]["status"], "user_confirmed")
        self.assertEqual(DEFAULT_PARAMETERS["terminal_top_splay_angle"]["status"], "user_confirmed")
        self.assertIn("fostex_ft17h-terminals.jpg", DEFAULT_PARAMETERS["terminal_top_splay_angle"]["provenance"])
        self.assertEqual(DEFAULT_PARAMETERS["board_depth"]["status"],
                         "preliminary")
        self.assertEqual(DEFAULT_PARAMETERS["board_thickness"]["status"],
                         "preliminary")

    def test_carrier_outline_has_a_central_terminal_edge_relief(self):
        points = board_outline_points(29.2, 8.0, 8.5, 1.4)
        self.assertEqual(len(points), 8)
        self.assertEqual(points[3], (4.25, 4.0))
        self.assertEqual(points[4], (4.25, 2.6))
        self.assertEqual(points[5], (-4.25, 2.6))
        self.assertEqual(points[6], (-4.25, 4.0))
        # The 180-degree local carrier turn plus the shared +90-degree
        # case azimuth places the relief on the +X case-entry edge.
        rotated = tuple((y, -x) for x, y in points)
        self.assertEqual(rotated[3], (4.0, -4.25))
        self.assertEqual(rotated[4], (2.6, -4.25))
        self.assertEqual(rotated[5], (2.6, 4.25))

    def test_board_outline_rejects_notch_outside_carrier(self):
        with self.assertRaises(ValueError):
            board_outline_points(29.2, 8.0, 30.0, 1.4)
        with self.assertRaises(ValueError):
            board_outline_points(29.2, 8.0, 8.5, 8.0)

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

    def test_top_view_splay_is_measured_from_each_rivet_radial_line(self):
        self.assertAlmostEqual(terminal_plan_angle(8.2, 35.0), 35.0)
        self.assertAlmostEqual(terminal_plan_angle(-8.2, 35.0), 145.0)
        with self.assertRaises(ValueError):
            terminal_plan_angle(0.0, 35.0)

    def test_180_degree_carrier_rotation_points_both_tabs_outward(self):
        right_angle = (terminal_plan_angle(8.2, 35.0) + 180.0) % 360.0
        left_angle = (terminal_plan_angle(-8.2, 35.0) + 180.0) % 360.0
        self.assertAlmostEqual(right_angle, 215.0)
        self.assertAlmostEqual(left_angle, 325.0)
        self.assertLess(math.sin(math.radians(right_angle)), 0.0)
        self.assertLess(math.sin(math.radians(left_angle)), 0.0)

    def test_terminal_angles_and_widths_are_editable_and_validated(self):
        resolved = resolve_parameters({
            "terminal_attachment_width": 4.2,
            "terminal_blade_width": 3.1,
            "terminal_bend_angle": 42.0,
            "terminal_top_splay_angle": 33.0,
        })
        self.assertEqual(resolved["terminal_attachment_width"], 4.2)
        self.assertEqual(resolved["terminal_blade_width"], 3.1)
        self.assertEqual(resolved["terminal_bend_angle"], 42.0)
        self.assertEqual(resolved["terminal_top_splay_angle"], 33.0)
        with self.assertRaises(ValueError):
            resolve_parameters({"terminal_attachment_width": 2.0})
        with self.assertRaises(ValueError):
            resolve_parameters({"terminal_bend_angle": 0.0})
        with self.assertRaises(ValueError):
            resolve_parameters({"terminal_top_splay_angle": 90.0})

    def test_case_opening_azimuth_is_shared_and_overrideable(self):
        opening = terminal_cutout_interface({
            "terminal_cutout_azimuth_deg": 0.0
        })
        self.assertAlmostEqual(opening["centre_x"], 0.0)
        self.assertAlmostEqual(opening["centre_y"], -30.0)
        self.assertAlmostEqual(opening["azimuth_deg"], 0.0)
        rotated = terminal_cutout_interface({
            "terminal_cutout_azimuth_deg": 90.0
        })
        self.assertAlmostEqual(rotated["centre_x"], 30.0)
        self.assertAlmostEqual(rotated["centre_y"], 0.0)
        opposite = terminal_cutout_interface({
            "terminal_cutout_azimuth_deg": 270.0
        })
        self.assertAlmostEqual(opposite["centre_x"], -30.0)
        self.assertAlmostEqual(opposite["centre_y"], 0.0)

    def test_case_opening_remains_case_owned(self):
        opening = terminal_cutout_interface()
        self.assertAlmostEqual(opening["centre_x"], -30.0)
        self.assertAlmostEqual(opening["centre_y"], 0.0)
        self.assertEqual(opening["centre_z"], 16.5)
        self.assertAlmostEqual(opening["azimuth_deg"], 270.0)
        self.assertAlmostEqual((opening["azimuth_deg"] - 90.0) % 360.0, 180.0)
        self.assertEqual(opening["centre_from_rear"], 22.0)


if __name__ == "__main__":
    unittest.main()
