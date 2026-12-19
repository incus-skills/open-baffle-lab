"""Source-level tests for front acoustic stack composition and placement."""
import sys
import types
import unittest
from unittest.mock import patch

from ft17h.assembly import front_acoustic_stack
from ft17h.components import phase_plug


class FakeVector:
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z


class FakePlacement:
    def __init__(self, base, rotation):
        self.Base, self.Rotation = base, rotation

    def multVec(self, vector):
        return FakeVector(vector.x + self.Base.x,
                          vector.y + self.Base.y,
                          vector.z + self.Base.z)

    def inverse(self):
        return FakePlacement(FakeVector(-self.Base.x, -self.Base.y, -self.Base.z),
                             self.Rotation)


class FakeObject:
    def __init__(self, name):
        self.Name = name
        self.Placement = None
        self.Group = []
        self.Label = name

    def addObject(self, obj):
        self.Group.append(obj)


class FakeDocument:
    def __init__(self):
        self.objects = {}

    def getObject(self, name):
        return self.objects.get(name)

    def addObject(self, type_id, name):
        obj = FakeObject(name)
        self.objects[name] = obj
        return obj

    def recompute(self):
        return None


class FrontAcousticStackTests(unittest.TestCase):
    def test_radial_support_contact_is_on_cylindrical_barrel(self):
        parameters = phase_plug.DEFAULT_PARAMETERS
        stations = parameters["bullet_stations"]["value"]
        contact = parameters["support_contact_station"]["value"]
        span = parameters["support_thickness"]["value"]
        self.assertEqual(contact, 6.0)
        self.assertEqual(span, 1.0)
        self.assertEqual(contact + span, parameters["bullet_length"]["value"])
        self.assertEqual(
            phase_plug.profile_radius_at_station(stations, contact),
            phase_plug.profile_radius_at_station(stations, contact + span),
        )
    def test_forward_phase_plug_placement_clears_dome(self):
        doc = FakeDocument()
        case_obj = FakeObject("FrontCaseOuterEnvelope")
        horn_obj = FakeObject("TractrixHorn")
        captured = {}
        case_placements = {
            "front_case": FakePlacement(FakeVector(0, 0, 3), None),
            "horn_passage": FakePlacement(FakeVector(0, 0, -8), None),
        }
        case_handle = {
            "objects": {"front_case": case_obj, "horn_passage": horn_obj},
            "reference_placements": case_placements,
            "references": {"horn_throat_depth": 12.0,
                           "terminal_cutout_local_z": 16.5},
            "parameters": {"horn_throat_id": 16.9, "horn_mouth_id": 40.0},
        }
        phase_handle = {"objects": {}, "interfaces": ("phase_plug_support_stack",),
                        "parameters": {"carrier_height": 2.0}}

        def fake_phase_build(doc, parameters=None, context=None):
            captured.update(context["placements"])
            return phase_handle

        fake_freecad = types.SimpleNamespace(
            Vector=FakeVector, Rotation=lambda: "identity", Placement=FakePlacement
        )
        with patch.dict(sys.modules, {"FreeCAD": fake_freecad}), patch.object(
                front_acoustic_stack.front_case_builder, "build",
                return_value=case_handle), patch.object(
                front_acoustic_stack.phase_plug_builder, "build",
                side_effect=fake_phase_build), patch.object(
                front_acoustic_stack.motor_builder, "build",
                side_effect=lambda doc, parameters=None, context=None:
                    captured.update({"motor": context}) or {"objects": {}, "parameters": {"pole_piece_od": 13.3, "gap_outer_id": 16.2, "gap_axial_start": -1.0, "gap_axial_end": 3.5}}), patch.object(
                front_acoustic_stack.surround_builder, "build",
                side_effect=lambda doc, parameters=None, motor_parameters=None, context=None:
                    captured.update({"surround": context}) or {"objects": {}}), patch.object(
                front_acoustic_stack.voice_coil_builder, "build",
                side_effect=lambda doc, parameters=None, context=None:
                    captured.update({"voice_coil": context}) or {
                        "objects": {}, "fit": {},
                        "parameters": {"dome_cap_height": 4.5},
                    }):
            result = front_acoustic_stack.build(doc)

        # Throat = horn mouth Z (-8) + tractrix depth (12) = Z 4.
        self.assertEqual(captured["phase_plug_bullet"].Base.z, -1.5)
        self.assertEqual(captured["phase_plug_supports"].Base.z, 5.5)
        self.assertEqual(captured["phase_plug_carrier"].Base.z, 3.8)
        self.assertEqual(result["stack_parameters"]["bullet_behind_throat"]["status"], "preliminary")
        self.assertEqual(result["throat_global_z"], 4.0)
        self.assertAlmostEqual(result["acoustic_model"]["horn_throat_id"], 16.9)
        self.assertAlmostEqual(result["acoustic_model"]["horn_mouth_id"], 40.0)
        self.assertEqual(result["motor_front_global_z"], 10.8)
        self.assertEqual(captured["motor"]["placement"].Base.z, 10.8)
        self.assertAlmostEqual(
            captured["phase_plug_supports"].Base.z + 0.3,
            result["motor_front_global_z"] - 4.5 - 0.5,
        )
        self.assertAlmostEqual(
            captured["phase_plug_carrier"].Base.z + 2.0,
            captured["phase_plug_supports"].Base.z + 0.3,
        )
        self.assertEqual(
            result["stack_parameters"]["phase_plug_dome_clearance"]["value"], 0.5
        )
        self.assertEqual(
            result["stack_parameters"]["phase_plug_dome_clearance"]["status"],
            "provisional_placeholder",
        )
        self.assertIs(captured["motor"]["placement"], captured["surround"]["placement"])
        self.assertAlmostEqual(captured["motor"]["terminal_retaining_screw_centre_xy"][0], 0.0)
        self.assertAlmostEqual(captured["motor"]["terminal_retaining_screw_centre_xy"][1], -26.0)
        self.assertEqual(captured["voice_coil"]["pole_piece_od"], 13.3)
        self.assertEqual(captured["voice_coil"]["gap_outer_id"], 16.2)
        self.assertEqual(captured["voice_coil"]["gap_axial_start"], -1.0)
        self.assertEqual(captured["voice_coil"]["gap_axial_end"], 3.5)
        self.assertIs(captured["voice_coil"]["placement"], captured["motor"]["placement"])
        self.assertEqual(result["placement_status"], "derived_connected_joint_placements")
        self.assertEqual(result["physical_stack_order"], (
            "horn",
            "phase_plug_ring",
            "cardboard_dome_voice_coil_carrier",
            "dome",
            "voice_coil",
            "motor_face",
        ))
        self.assertEqual(
            result["parent"].FT17H_PhysicalStackOrder,
            "horn -> phase_plug_ring -> cardboard_dome_voice_coil_carrier -> dome -> voice_coil -> motor_face",
        )
        self.assertEqual(
            result["physical_stack_relations"][2][0:2],
            ("cardboard_dome_voice_coil_carrier", "dome"),
        )
        front_entry_screw_relation = result["physical_stack_relations"][1][2]
        self.assertIn("front-case cone side (-Z)", front_entry_screw_relation)
        self.assertIn("rearward (+Z)", front_entry_screw_relation)
        self.assertIn("flange-hole-registered", front_entry_screw_relation)
        self.assertEqual(result["stack_parameters"]["bullet_behind_throat"]["status"],
                         "preliminary")

    def test_explicit_phase_plug_placements_take_precedence(self):
        doc = FakeDocument()
        case_handle = {
            "objects": {},
            "reference_placements": {
                "front_case": FakePlacement(FakeVector(0, 0, 3), None),
                "horn_passage": FakePlacement(FakeVector(0, 0, -8), None),
            },
            "references": {"horn_throat_depth": 12.0,
                           "terminal_cutout_local_z": 16.5},
        }
        explicit = {
            "phase_plug_bullet": FakePlacement(FakeVector(0, 0, 99), None),
            "phase_plug_supports": FakePlacement(FakeVector(0, 0, 106), None),
            "phase_plug_carrier": FakePlacement(FakeVector(0, 0, 104.3), None),
        }
        captured = {}
        with patch.dict(sys.modules, {"FreeCAD": types.SimpleNamespace(
                Vector=FakeVector, Rotation=lambda: "identity", Placement=FakePlacement
        )}), patch.object(front_acoustic_stack.front_case_builder, "build",
                          return_value=case_handle), patch.object(
                front_acoustic_stack.phase_plug_builder, "build",
                side_effect=lambda doc, parameters=None, context=None:
                    captured.update(context["placements"]) or
                    {"objects": {}, "parameters": {"carrier_height": 2.0}}), patch.object(
                front_acoustic_stack.motor_builder, "build",
                side_effect=lambda doc, parameters=None, context=None:
                    captured.update({"motor": context}) or {
                        "objects": {},
                        "parameters": {
                            "pole_piece_od": 13.3, "gap_outer_id": 16.2,
                            "gap_axial_start": -1.0, "gap_axial_end": 3.5,
                        },
                    }), patch.object(
                front_acoustic_stack.surround_builder, "build",
                side_effect=lambda doc, parameters=None, motor_parameters=None, context=None:
                    captured.update({"surround": context}) or {"objects": {}}), patch.object(
                front_acoustic_stack.voice_coil_builder, "build",
                side_effect=lambda doc, parameters=None, context=None:
                    captured.update({"voice_coil": context}) or {
                        "objects": {}, "fit": {},
                        "parameters": {"dome_cap_height": 4.5},
                    }):
            result = front_acoustic_stack.build(
                doc, context={
                    "phase_plug_placements": explicit,
                }
            )
        self.assertIs(captured["phase_plug_bullet"], explicit["phase_plug_bullet"])
        self.assertIs(captured["phase_plug_supports"], explicit["phase_plug_supports"])
        self.assertIs(captured["phase_plug_carrier"], explicit["phase_plug_carrier"])
        self.assertEqual(result["placement_status"], "explicit_caller_placements")

    def test_rejects_disconnected_explicit_phase_plug_placements(self):
        doc = FakeDocument()
        case_handle = {
            "objects": {},
            "reference_placements": {
                "front_case": FakePlacement(FakeVector(0, 0, 3), None),
                "horn_passage": FakePlacement(FakeVector(0, 0, -8), None),
            },
            "references": {"horn_throat_depth": 12.0,
                           "terminal_cutout_local_z": 16.5},
        }
        with patch.dict(sys.modules, {"FreeCAD": types.SimpleNamespace(
                Vector=FakeVector, Rotation=lambda: "identity", Placement=FakePlacement
        )}), patch.object(front_acoustic_stack.front_case_builder, "build",
                          return_value=case_handle):
            with self.assertRaisesRegex(ValueError, "support terminal plane must meet the bullet end"):
                front_acoustic_stack.build(doc, context={
                    "phase_plug_placements": {
                        "phase_plug_bullet": FakePlacement(FakeVector(0, 0, 99), None)
                    }
                })


if __name__ == "__main__":
    unittest.main()
