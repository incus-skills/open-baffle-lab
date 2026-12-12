"""Source-level tests for front acoustic stack composition ownership."""
import unittest
from unittest.mock import patch

from ft17h.assembly import front_acoustic_stack


class FakeObject:
    def __init__(self, name):
        self.Name = name
        self.Placement = None


class FakeDocument:
    def __init__(self):
        self.objects = {}

    def getObject(self, name):
        return self.objects.get(name)

    def addObject(self, type_id, name):
        obj = FakeObject(name)
        obj.Group = []
        obj.Label = name
        self.objects[name] = obj
        return obj

    def recompute(self):
        return None


class FrontAcousticStackTests(unittest.TestCase):
    def test_case_reference_placements_applied_but_phase_offsets_not_inferred(self):
        doc = FakeDocument()
        case_obj = FakeObject("FrontCaseOuterEnvelope")
        horn_obj = FakeObject("TractrixHorn")
        bullet = FakeObject("PhasePlugBullet")
        supports = FakeObject("PhasePlugSupports")
        carrier = FakeObject("PhasePlugCarrier")
        case_placements = {"front_case": object(), "horn_passage": object()}

        case_handle = {
            "objects": {"front_case": case_obj, "horn_passage": horn_obj},
            "reference_placements": case_placements,
            "interfaces": (),
        }
        phase_handle = {
            "objects": {
                "phase_plug_bullet": bullet,
                "phase_plug_supports": supports,
                "phase_plug_carrier": carrier,
            },
            "interfaces": ("phase_plug_support_stack",),
        }
        with patch.object(front_acoustic_stack.front_case_builder, "build",
                          return_value=case_handle), patch.object(
                front_acoustic_stack.phase_plug_builder, "build",
                return_value=phase_handle):
            result = front_acoustic_stack.build(doc)

        self.assertIs(case_obj.Placement, case_placements["front_case"])
        self.assertIs(horn_obj.Placement, case_placements["horn_passage"])
        self.assertIsNone(bullet.Placement)
        self.assertIsNone(supports.Placement)
        self.assertIsNone(carrier.Placement)
        self.assertEqual(result["placement_status"], "phase_plug_offsets_unresolved")
        self.assertFalse(result["phase_plug_placements_applied"])


if __name__ == "__main__":
    unittest.main()
