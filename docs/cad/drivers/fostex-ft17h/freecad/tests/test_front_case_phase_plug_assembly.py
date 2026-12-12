"""FreeCAD-independent tests for front-case / phase-plug composition planning."""
import sys
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.assembly.front_case_phase_plug import placement_plan


class FrontCasePhasePlugAssemblyTests(unittest.TestCase):
    def test_front_case_reference_datums_are_preserved(self):
        front = {
            "reference_placements": {
                "front_case": "case-placement",
                "horn_passage": "horn-placement",
            }
        }
        plan = placement_plan(front)
        self.assertEqual(plan["placements"]["front_case"], "case-placement")
        self.assertEqual(plan["placements"]["horn_passage"], "horn-placement")
        self.assertFalse(plan["phase_plug_positioned"])
        self.assertEqual(
            plan["unresolved_phase_plug_outputs"],
            ("phase_plug_bullet", "phase_plug_supports", "phase_plug_carrier"),
        )

    def test_explicit_phase_plug_placements_complete_only_the_pose_contract(self):
        front = {"reference_placements": {"front_case": "case"}}
        supplied = {
            "phase_plug_bullet": "bullet",
            "phase_plug_supports": "supports",
            "phase_plug_carrier": "carrier",
        }
        plan = placement_plan(front, supplied)
        self.assertTrue(plan["phase_plug_positioned"])
        self.assertEqual(plan["placements"]["phase_plug_bullet"], "bullet")
        self.assertEqual(plan["unresolved_phase_plug_outputs"], ())


if __name__ == "__main__":
    unittest.main()
