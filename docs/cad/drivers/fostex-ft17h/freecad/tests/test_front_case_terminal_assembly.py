"""Tests for paired front-case / terminal-PCB composition."""
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.assembly import front_case_terminal


class FakeDocument:
    def recompute(self):
        pass


class FrontCaseTerminalAssemblyTests(unittest.TestCase):
    def test_case_and_pcb_share_case_owned_placement_and_parameters(self):
        placement = object()
        case_object = SimpleNamespace(Placement=placement)
        pcb_object = SimpleNamespace(Placement=placement)
        terminal_contacts_object = SimpleNamespace(Placement=placement)
        terminal_rivets_object = SimpleNamespace(Placement=placement)
        retaining_screw_reference = SimpleNamespace(Placement=placement)
        case_handle = {
            "objects": {"front_case": case_object},
            "reference_placements": {},
        }
        pcb_handle = {
            "objects": {
                "terminal_pcb": pcb_object,
                "terminal_contacts": terminal_contacts_object,
                "terminal_rivets": terminal_rivets_object,
                "retaining_screw_reference": retaining_screw_reference,
            },
            "references": {
                "opening": {"opening_width": 29.6, "opening_height": 5.3,
                            "centre_from_rear": 22.0},
                "board_width": 29.2, "board_depth": 8.0,
                "board_thickness": 1.0,
                "board_entry_edge_y": -30.0,
                "board_centre": (0.0, -26.0, 16.5),
                "terminal_count": 2,
                "terminal_pair_half_spacing": 8.2,
                "terminal_blade_width": 3.0,
                "terminal_attachment_width": 4.0,
                "terminal_bend_angle": 45.0,
                "terminal_top_splay_angle": 35.0,
                "terminal_rivet_diameter": 1.6,
                "terminal_blade_projection": 4.2,
                "terminal_blade_thickness": 0.5,
                "terminal_depth_offset": 0.0,
            },
        }
        captured = {}

        def fake_case(doc, parameters=None, context=None):
            captured["case_parameters"] = parameters
            return case_handle

        def fake_pcb(doc, parameters=None, case_parameters=None, context=None):
            captured["pcb_case_parameters"] = case_parameters
            captured["pcb_context"] = context
            return pcb_handle

        case_parameters = {"terminal_cutout_width": 29.6}
        with patch.object(front_case_terminal.front_case_builder, "build",
                          side_effect=fake_case), patch.object(
                front_case_terminal.terminal_pcb_builder, "build",
                side_effect=fake_pcb):
            result = front_case_terminal.build(
                FakeDocument(), front_case_parameters=case_parameters
            )

        self.assertIs(captured["case_parameters"], case_parameters)
        self.assertIs(captured["pcb_case_parameters"], case_parameters)
        self.assertIs(captured["pcb_context"]["placement"], placement)
        self.assertIs(result["placements"]["front_case"], placement)
        self.assertIs(result["placements"]["terminal_pcb"], placement)
        self.assertIs(result["placements"]["terminal_contacts"], placement)
        self.assertIs(result["placements"]["terminal_rivets"], placement)
        self.assertIs(result["placements"]["retaining_screw_reference"], placement)
        self.assertEqual(result["references"]["terminal_positions"]["count"], 2)
        self.assertEqual(result["references"]["terminal_positions"]["pair_half_spacing"], 8.2)
        self.assertEqual(result["references"]["terminal_positions"]["blade_projection"], 4.2)
        self.assertEqual(result["references"]["terminal_positions"]["depth_offset"], 0.0)
        self.assertIn("fostex_FT17H.png", result["evidence_boundary"])
        self.assertEqual(result["references"]["pcb_outline"]["width"], 29.2)
        self.assertEqual(result["references"]["pcb_outline"]["depth"], 8.0)


if __name__ == "__main__":
    unittest.main()
