"""Tests for the top-level FT17H driver composition contract."""
import sys
import unittest
from contextlib import ExitStack
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.assembly import driver
from ft17h.exploded_views import (
    component_explosion_offsets,
    get_exploded_view,
)


class FakeVector:
    def __init__(self, x=0.0, y=0.0, z=0.0):
        self.x, self.y, self.z = x, y, z


class FakeRotation:
    def __init__(self, *args):
        self.args = args


class FakePlacement:
    def __init__(self, base=None, rotation=None):
        self.Base = base or FakeVector()
        self.Rotation = rotation

    def multVec(self, vector):
        return FakeVector(
            self.Base.x + vector.x,
            self.Base.y + vector.y,
            self.Base.z + vector.z,
        )


class FakeShape:
    def __init__(self):
        self.Solids = [object()]
        self.Volume = 1.0

    def isNull(self):
        return False

    def isValid(self):
        return True

    def common(self, other):
        return FakeShape()

    def fuse(self, other):
        return FakeShape()


class FakeFeature:
    def __init__(self, name, type_id="Part::Feature"):
        self.Name = name
        self.TypeId = type_id
        self.Shape = FakeShape()
        self.Placement = None
        self.Label = ""
        self.ViewObject = SimpleNamespace(Visibility=True)
        self.PropertiesList = []

    def addProperty(self, property_type, name, group):
        self.PropertiesList.append(name)


class FakeParent:
    def __init__(self):
        self.Group = []
        self.Label = ""

    def addObject(self, obj):
        if obj not in self.Group:
            self.Group.append(obj)


class FakeDocument:
    def __init__(self):
        self.parent = None
        self.objects = {}
        self.recompute_count = 0

    def getObject(self, name):
        if name == "FT17H_DriverAssembly":
            return self.parent
        return self.objects.get(name)

    def addObject(self, type_id, name):
        if type_id == "App::Part":
            self.parent = FakeParent()
            return self.parent
        obj = FakeFeature(name, type_id)
        self.objects[name] = obj
        return obj

    def recompute(self):
        self.recompute_count += 1


class DriverAssemblyTests(unittest.TestCase):
    def test_detail_explosion_uses_user_stack_order_and_rear_entry_screws(self):
        view = get_exploded_view("motor_phase_plug_detail")
        step_ids = tuple(step.step_id for step in view.steps)
        self.assertEqual(step_ids, (
            "phase_plug_ring",
            "cardboard_dome_voice_coil_carrier",
            "dome",
            "voice_coil",
            "motor_front_plate",
            "motor_front_screws",
            "terminal_pcb",
        ))
        offsets = component_explosion_offsets(view)
        ordered_components = (
            "phase_plug",
            "carrier_surround",
            "voice_coil_dome",
            "voice_coil_former",
            "motor_front",
            "hidden_screws",
        )
        z_offsets = [offsets[name][2] for name in ordered_components]
        self.assertTrue(all(a < b for a, b in zip(z_offsets, z_offsets[1:])))
        # Heads are pulled rearward beyond the motor face; their intrinsic
        # shanks point forward (-Z) and are not rotated by presentation.
        self.assertEqual(offsets["motor_front"][2], 18.0)
        self.assertEqual(offsets["hidden_screws"][2], 24.0)

        complete = component_explosion_offsets(get_exploded_view("complete_driver"))
        self.assertEqual(complete["hidden_screws"][2], 18.0)

    def _install_builders(self, stack, calls, case_object, pcb_object,
                          cover_object, rear_object, motor_placement,
                          cover_reference, rear_reference):
        def flange_build(doc, parameters=None, context=None):
            calls["flange"] = (parameters, context)
            return {"component_id": "mounting_flange", "body": SimpleNamespace(
                Name="MountingFlange", Placement=object(), Shape=FakeShape(),
                ViewObject=SimpleNamespace(Visibility=True)),
                    "parameters": {"cover_id": 41.5, "cover_od": 65.0, "front_cone_height": 7.200143},
                    "references": {"front_cone_interface": {
                        "front_cone_rim_radius": 21.6,
                        "front_cone_rim_station_z": -7.200143,
                    }}}

        def cover_build(doc, parameters=None, context=None):
            calls["cover"] = (parameters, context)
            return {"body": cover_object,
                    "reference_placement": cover_reference,
                    "parameters": {"cover_height": 7.1}}

        def acoustic_build(doc, front_case_parameters=None,
                           phase_plug_parameters=None, stack_parameters=None,
                           context=None):
            calls["acoustic"] = {
                "front_case_parameters": front_case_parameters,
                "phase_plug_parameters": phase_plug_parameters,
                "stack_parameters": stack_parameters,
                "context": context,
            }
            phase_objects = {
                key: SimpleNamespace(Name=name, Placement=object())
                for key, name in (
                    ("phase_plug_bullet", "PhasePlugBullet"),
                    ("phase_plug_supports", "PhasePlugSupports"),
                    ("phase_plug_carrier", "PhasePlugCarrier"),
                    ("phase_plug_assembly", "PhasePlugUnified"),
                )
            }
            motor_objects = {
                key: SimpleNamespace(Name=name, Placement=object())
                for key, name in (
                    ("front_plate", "MotorFrontPlate"),
                    ("central_land", "MotorCentralAnnularLand"),
                    ("pole_piece", "MotorPolePieceEnvelope"),
                    ("gap_void", "MotorMagneticGapVoid"),
                    ("gap_outer_boundary", "MotorGapOuterBoundary"),
                    ("lead_relief_tangent_datums", "MotorCDTangentDatumPoints"),
                    ("registration_features", "MotorCentralRegistrationFeatures"),
                )
            }
            surround_object = SimpleNamespace(Name="CardboardCarrierSurround", Placement=object())
            voice_objects = {
                key: SimpleNamespace(Name=name, Placement=object())
                for key, name in (
                    ("former", "VoiceCoilFormer"),
                    ("dome", "VoiceCoilDome"),
                    ("winding_envelope", "VoiceCoilWindingEnvelope"),
                )
            }
            horn_object = SimpleNamespace(
                Name="TractrixHorn", Placement=object(), Shape=FakeShape(),
                ViewObject=SimpleNamespace(Visibility=True)
            )
            return {
                "components": {
                    "front_case": {"objects": {
                        "front_case": case_object, "horn_passage": horn_object}},
                    "phase_plug": {"objects": phase_objects},
                    "motor": {"objects": motor_objects,
                              "parameters": {"fixing_pattern_phase": 90.0}},
                    "carrier_surround": {"objects": {"carrier_surround": surround_object}},
                    "voice_coil": {"objects": voice_objects},
                },
                "motor_placement": motor_placement,
            }

        def rear_build(doc, parameters=None, context=None):
            calls["rear"] = (parameters, context)
            return {"object": rear_object,
                    "reference_placement": rear_reference}

        def pcb_build(doc, parameters=None, case_parameters=None, context=None):
            calls["pcb"] = (parameters, case_parameters, context)
            pcb_object.Placement = context["placement"]
            contacts_object = SimpleNamespace(
                Name="TerminalMetalContacts", Placement=context["placement"]
            )
            return {"objects": {
                "terminal_pcb": pcb_object,
                "terminal_contacts": contacts_object,
            }, "references": {"opening": {"azimuth_deg": 90.0}}}

        def fastener_build(doc, parameters=None, context=None):
            calls["fasteners"] = (parameters, context)
            return {"component_id": "fasteners", "object": SimpleNamespace(
                Name="MotorHiddenFastenerLocations", Placement=object())}

        for module, function in (
            (driver.flange_builder, flange_build),
            (driver.cover_builder, cover_build),
            (driver.acoustic_builder, acoustic_build),
            (driver.rear_builder, rear_build),
            (driver.pcb_builder, pcb_build),
            (driver.fastener_builder, fastener_build),
        ):
            stack.enter_context(patch.object(module, "build", side_effect=function))

    def test_composes_builders_and_reuses_the_single_front_case(self):
        doc = FakeDocument()
        case_placement = object()
        motor_placement = FakePlacement(FakeVector(0, 0, 10.8), FakeRotation())
        cover_reference = FakePlacement(FakeVector(0, 0, -0.8), FakeRotation())
        rear_reference = object()
        case_object = SimpleNamespace(Name="FrontCaseOuterEnvelope", Placement=case_placement)
        pcb_object = SimpleNamespace(Name="TerminalCarrierPCB", Placement=None)
        cover_object = SimpleNamespace(Name="AluminiumCover", Placement=None)
        rear_object = SimpleNamespace(Name="RearHousingOuterEnvelope", Placement=None)
        calls = {}
        parameters = {
            "mounting_flange": {"flange_od": 87.0},
            "aluminium_cover": {"outer_diameter": 65.0},
            "front_case": {"terminal_cutout_width": 29.6},
            "phase_plug": {"carrier_height": 2.0},
            "front_acoustic_stack": {"bullet_behind_throat": 0.8},
            "motor": {"pole_piece_od": 13.3},
            "carrier_surround": {"surround_thickness": 0.8},
            "voice_coil": {"former_id": 13.7},
            "rear_housing": {"wall_thickness": 1.0},
            "terminal_pcb": {"board_thickness": 1.0},
        }

        with ExitStack() as stack:
            stack.enter_context(patch.dict(sys.modules, {
                "FreeCAD": SimpleNamespace(
                    Vector=FakeVector, Rotation=FakeRotation,
                    Placement=FakePlacement,
                )
            }))
            self._install_builders(
                stack, calls, case_object, pcb_object, cover_object,
                rear_object, motor_placement, cover_reference, rear_reference,
            )
            result = driver.build(doc, parameters=parameters)

        self.assertIs(result["parent"], doc.parent)
        self.assertIs(cover_object.Placement, cover_reference)
        self.assertIs(rear_object.Placement, rear_reference)
        self.assertIs(pcb_object.Placement, case_placement)
        self.assertIs(result["placements"]["terminal_contacts"], case_placement)
        self.assertEqual(
            [obj.Name for obj in result["presentation_objects"]["terminal_pcb"]],
            ["TerminalCarrierPCB", "TerminalMetalContacts"],
        )
        self.assertIs(calls["pcb"][1], parameters["front_case"])
        self.assertIs(calls["pcb"][2]["placement"], case_placement)
        self.assertIs(calls["acoustic"]["context"]["motor_parameters"],
                      parameters["motor"])
        self.assertIs(calls["acoustic"]["context"]["surround_parameters"],
                      parameters["carrier_surround"])
        self.assertIs(calls["acoustic"]["context"]["voice_coil_parameters"],
                      parameters["voice_coil"])
        horn_placement = calls["acoustic"]["context"]["front_case_placements"]["horn_passage"]
        self.assertAlmostEqual(horn_placement.Base.z, -8.0)
        self.assertAlmostEqual(
            calls["acoustic"]["context"]["front_case_placements"]["front_case"].Base.z,
            3.0,
        )
        screw_placement = calls["fasteners"][1]["placement"]
        self.assertAlmostEqual(screw_placement.Base.z, -3.5340151607)
        self.assertAlmostEqual(calls["fasteners"][0]["motor_parameters"]["hidden_screw_length"], 15.0340151607)
        self.assertAlmostEqual(
            calls["fasteners"][0]["motor_parameters"]["fixing_pattern_phase"], 90.0
        )
        self.assertAlmostEqual(calls["flange"][1]["horn_placement_z"], -8.0)
        self.assertIs(calls["flange"][1]["horn_parameters"], parameters["front_case"])
        joined = result["components"]["front_horn_flange"]["body"]
        self.assertEqual(joined.Name, "FrontHornFlangeIntegral")
        self.assertEqual(
            result["components"]["front_horn_flange"]["geometry_state"],
            "derived_assembly_representation",
        )
        self.assertIn("front_horn_flange", result["presentation_objects"])
        self.assertEqual(len(joined.Shape.Solids), 1)
        self.assertTrue(joined.ViewObject.Visibility)
        self.assertAlmostEqual(result["placements"]["terminal_cutout_azimuth_deg"], 90.0)
        self.assertEqual(result["component_id"], "ft17h_driver_assembly")
        self.assertIn("rear_motor_magnet_backplate_and_magnetic_circuit",
                      result["unresolved_interfaces"])
        self.assertEqual(doc.recompute_count, 1)

    def test_explicit_cover_and_rear_placements_override_builder_references(self):
        doc = FakeDocument()
        explicit_cover = FakePlacement(FakeVector(0, 0, -0.8), FakeRotation())
        explicit_rear = object()
        case_object = SimpleNamespace(Name="FrontCaseOuterEnvelope", Placement=object())
        pcb_object = SimpleNamespace(Name="TerminalCarrierPCB", Placement=None)
        cover_object = SimpleNamespace(Name="AluminiumCover", Placement=None)
        rear_object = SimpleNamespace(Name="RearHousingOuterEnvelope", Placement=None)
        calls = {}

        with ExitStack() as stack:
            stack.enter_context(patch.dict(sys.modules, {
                "FreeCAD": SimpleNamespace(
                    Vector=FakeVector, Rotation=FakeRotation,
                    Placement=FakePlacement,
                )
            }))
            self._install_builders(
                stack, calls, case_object, pcb_object, cover_object,
                rear_object, FakePlacement(FakeVector(0, 0, 10.8), FakeRotation()), object(), object(),
            )
            result = driver.build(doc, context={"placements": {
                "aluminium_cover": explicit_cover,
                "rear_housing": explicit_rear,
            }})

        self.assertIs(cover_object.Placement, explicit_cover)
        self.assertIs(rear_object.Placement, explicit_rear)
        self.assertIs(result["placements"]["aluminium_cover"], explicit_cover)
        self.assertIs(result["placements"]["rear_housing"], explicit_rear)


if __name__ == "__main__":
    unittest.main()
