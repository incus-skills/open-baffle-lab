"""Tests for the FreeCAD-independent FT17H assembly architecture.

Run with the Python interpreter bundled with FreeCAD 1.1.3:
    python test_assembly_architecture.py
"""
import sys
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.component_registry import COMPONENTS, validate_registry
from ft17h.interfaces import INTERFACES, validate_interfaces
from ft17h.parameters import ParameterSpec, validate_parameter, validate_parameters
from ft17h.components.mounting_flange import COMPONENT_ID as FLANGE_BUILDER_ID, DEFAULT_PARAMETERS as FLANGE_DEFAULTS, _record as flange_parameter_record, _value as flange_parameter_value
from ft17h.components.phase_plug import COMPONENT_ID as PHASE_PLUG_BUILDER_ID, DEFAULT_PARAMETERS as PHASE_PLUG_DEFAULTS, profile_radius_at_station, progressive_bullet_stations
from ft17h.components.aluminium_cover import COMPONENT_ID as COVER_BUILDER_ID, DEFAULT_PARAMETERS as COVER_DEFAULTS
from ft17h.components.rear_housing import COMPONENT_ID as REAR_BUILDER_ID, DEFAULT_PARAMETERS as REAR_DEFAULTS
from ft17h.components.front_case import COMPONENT_ID as FRONT_BUILDER_ID, DEFAULT_PARAMETERS as FRONT_DEFAULTS
from ft17h.components.voice_coil import COMPONENT_ID as VOICE_COIL_BUILDER_ID, DEFAULT_PARAMETERS as VOICE_COIL_DEFAULTS
from ft17h.components.motor import COMPONENT_ID as MOTOR_BUILDER_ID, DEFAULT_PARAMETERS as MOTOR_DEFAULTS, resolve_parameters as resolve_motor_parameters
from ft17h.components.terminal_pcb import COMPONENT_ID as TERMINAL_PCB_BUILDER_ID, DEFAULT_PARAMETERS as TERMINAL_PCB_DEFAULTS
from ft17h.components.fasteners import COMPONENT_ID as FASTENERS_BUILDER_ID
from ft17h.interfaces.voice_coil_gap import DEFAULT_FIT, fit_report
from ft17h.exploded_views import (
    ExplodedStep, ExplodedView, component_explosion_offsets,
    validate_exploded_view, get_exploded_view,
)


class AssemblyArchitectureTests(unittest.TestCase):
    def test_component_registry_is_consistent(self):
        validate_registry()
        component_ids = {item.component_id for item in COMPONENTS}
        self.assertIn("motor_front", component_ids)
        self.assertIn("phase_plug_bullet", component_ids)
        self.assertIn("terminal_carrier_pcb", component_ids)
        self.assertEqual(
            next(c for c in COMPONENTS if c.component_id == "front_case").geometry_state,
            "constructed",
        )

    def test_mounting_flange_builder_is_importable_without_freecad(self):
        self.assertEqual(FLANGE_BUILDER_ID, "mounting_flange")
        self.assertEqual(flange_parameter_value({}, "flange_od"), 87.0)
        self.assertEqual(FLANGE_DEFAULTS["flange_thickness"]["status"], "preliminary")
        self.assertEqual(FLANGE_DEFAULTS["bevel_height"]["value"], 0.8)
        self.assertEqual(FLANGE_DEFAULTS["bevel_height"]["status"], "user_confirmed")
        self.assertAlmostEqual(FLANGE_DEFAULTS["counterbore_depth"]["value"], 0.8)
        self.assertEqual(FLANGE_DEFAULTS["counterbore_depth"]["status"], "user_confirmed")
        self.assertEqual(
            flange_parameter_record({}, "flange_thickness")["provenance"],
            "Raster-derived placeholder; not dimensioned",
        )
        self.assertEqual(PHASE_PLUG_BUILDER_ID, "phase_plug")
        self.assertEqual(PHASE_PLUG_DEFAULTS["support_count"]["value"], 3)
        self.assertEqual(PHASE_PLUG_DEFAULTS["support_count"]["status"], "observed")
        self.assertEqual(PHASE_PLUG_DEFAULTS["bullet_length"]["status"], "scaffold_only")
        self.assertEqual(PHASE_PLUG_DEFAULTS["bullet_barrel_height"]["value"], 4.0)
        self.assertEqual(PHASE_PLUG_DEFAULTS["bullet_tip_length"]["value"], 3.0)
        self.assertEqual(PHASE_PLUG_DEFAULTS["bullet_length"]["value"], 7.0)
        self.assertEqual(PHASE_PLUG_DEFAULTS["support_contact_station"]["value"], 6.0)
        self.assertEqual(PHASE_PLUG_DEFAULTS["support_outer_radius"]["value"], 9.3)
        stations = progressive_bullet_stations(
            PHASE_PLUG_DEFAULTS["bullet_max_radius"]["value"],
            PHASE_PLUG_DEFAULTS["bullet_tip_length"]["value"],
            PHASE_PLUG_DEFAULTS["bullet_alpha"]["value"],
            PHASE_PLUG_DEFAULTS["bullet_profile_samples"]["value"],
        )
        self.assertEqual(PHASE_PLUG_DEFAULTS["bullet_alpha"]["value"], 2.0)
        self.assertEqual(PHASE_PLUG_DEFAULTS["bullet_alpha"]["status"], "provisional_model_choice")
        self.assertEqual(len(stations), 33)
        radius = profile_radius_at_station(
            stations, PHASE_PLUG_DEFAULTS["support_contact_station"]["value"],
        )
        # Supports contact the rear of the 4 mm constant-radius barrel.
        self.assertAlmostEqual(radius, PHASE_PLUG_DEFAULTS["bullet_max_radius"]["value"])
        tip_radius = profile_radius_at_station(stations, 0.0)
        self.assertAlmostEqual(tip_radius, 0.0)
        self.assertAlmostEqual(
            profile_radius_at_station(stations, 3.0),
            PHASE_PLUG_DEFAULTS["bullet_max_radius"]["value"],
        )
        self.assertAlmostEqual(
            profile_radius_at_station(stations, 7.0),
            PHASE_PLUG_DEFAULTS["bullet_max_radius"]["value"],
        )
        terminal_radius = profile_radius_at_station(stations, PHASE_PLUG_DEFAULTS["bullet_length"]["value"])
        self.assertAlmostEqual(terminal_radius, PHASE_PLUG_DEFAULTS["bullet_max_radius"]["value"])
        self.assertAlmostEqual(radius - PHASE_PLUG_DEFAULTS["support_inner_radius"]["value"], 1.0)
        self.assertAlmostEqual(
            PHASE_PLUG_DEFAULTS["support_contact_station"]["value"] +
            PHASE_PLUG_DEFAULTS["support_thickness"]["value"],
            PHASE_PLUG_DEFAULTS["bullet_length"]["value"],
        )
        self.assertGreater(PHASE_PLUG_DEFAULTS["support_carrier_overlap"]["value"], 0.0)
        self.assertAlmostEqual(PHASE_PLUG_DEFAULTS["support_outer_radius"]["value"] - PHASE_PLUG_DEFAULTS["carrier_inner_radius"]["value"], 0.3)
        self.assertEqual(COVER_BUILDER_ID, "aluminium_cover")
        self.assertEqual(COVER_DEFAULTS["cover_height"]["value"], 7.1)
        self.assertEqual(COVER_DEFAULTS["top_land_radial_width"]["status"], "preliminary")
        self.assertEqual(COVER_DEFAULTS["cover_seat_offset"]["value"], -0.8)
        self.assertEqual(COVER_DEFAULTS["cover_seat_offset"]["status"], "derived")
        self.assertEqual(REAR_BUILDER_ID, "rear_housing")
        self.assertEqual(REAR_DEFAULTS["wall_thickness"]["value"], 1.0)
        self.assertEqual(REAR_DEFAULTS["wall_thickness"]["status"], "preliminary")
        self.assertEqual(REAR_DEFAULTS["rear_concentric_feature_diameter"]["value"], 51.0)
        self.assertEqual(REAR_DEFAULTS["rear_concentric_feature_diameter"]["status"], "user_confirmed")
        self.assertEqual(REAR_DEFAULTS["rear_concentric_feature_projection"]["value"], 2.0)
        self.assertEqual(REAR_DEFAULTS["rear_concentric_feature_projection"]["status"], "user_confirmed")
        self.assertEqual(FRONT_BUILDER_ID, "front_case")
        self.assertEqual(FRONT_DEFAULTS["terminal_cutout_centre_from_rear"]["value"], 22.0)
        self.assertEqual(FRONT_DEFAULTS["overall_depth_drawing"]["value"], 49.5)
        self.assertEqual(FRONT_DEFAULTS["horn_mouth_id"]["value"], 40.0)
        self.assertIn("innermost horn-mouth boundary", FRONT_DEFAULTS["horn_mouth_id"]["provenance"])
        self.assertEqual(FRONT_DEFAULTS["horn_mouth_flat_width"]["value"], 0.8)
        self.assertEqual(FRONT_DEFAULTS["horn_mouth_flat_width"]["status"], "user_confirmed")
        self.assertEqual(FRONT_DEFAULTS["horn_protrusion_from_cover"]["value"], 0.1)
        self.assertEqual(FRONT_DEFAULTS["horn_protrusion_from_cover"]["status"], "calculated")
        self.assertEqual(VOICE_COIL_BUILDER_ID, "voice_coil")
        self.assertEqual(MOTOR_BUILDER_ID, "motor")
        self.assertEqual(MOTOR_DEFAULTS["pole_piece_od"]["value"], 13.3)
        self.assertIn("Three small central drawing/front-view features", MOTOR_DEFAULTS["registration_feature_count"]["provenance"])
        self.assertIn("separate from the three larger photographed motor-front fixing screws", MOTOR_DEFAULTS["registration_feature_count"]["provenance"])
        self.assertIn("NOT the three photographed motor-front screw heads", MOTOR_DEFAULTS["registration_feature_radius"]["provenance"])
        self.assertEqual(MOTOR_DEFAULTS["fixing_pattern_radius"]["value"], 24.7)
        self.assertEqual(MOTOR_DEFAULTS["fixing_pattern_phase"]["value"], 90.0)
        self.assertAlmostEqual(resolve_motor_parameters()["gap_outer_id"], 16.2)
        self.assertEqual(TERMINAL_PCB_BUILDER_ID, "terminal_pcb")
        self.assertEqual(FASTENERS_BUILDER_ID, "fasteners")
        self.assertEqual(next(c for c in COMPONENTS if c.component_id == "fasteners").geometry_state, "constructed_provisional")
        self.assertEqual(next(c for c in COMPONENTS if c.component_id == "hidden_screws").geometry_state, "constructed_provisional_solids")
        self.assertEqual(TERMINAL_PCB_DEFAULTS["board_thickness"]["status"], "preliminary")
        self.assertEqual(TERMINAL_PCB_DEFAULTS["terminal_count"]["value"], 2)
        self.assertEqual(TERMINAL_PCB_DEFAULTS["terminal_count"]["status"], "observed")
        self.assertAlmostEqual(TERMINAL_PCB_DEFAULTS["terminal_pair_half_spacing"]["value"], 8.2)
        self.assertAlmostEqual(TERMINAL_PCB_DEFAULTS["terminal_blade_width"]["value"], 3.0)
        self.assertAlmostEqual(TERMINAL_PCB_DEFAULTS["terminal_attachment_width"]["value"], 4.0)
        self.assertAlmostEqual(TERMINAL_PCB_DEFAULTS["terminal_bend_angle"]["value"], 45.0)
        self.assertAlmostEqual(TERMINAL_PCB_DEFAULTS["terminal_top_splay_angle"]["value"], 35.0)
        self.assertAlmostEqual(TERMINAL_PCB_DEFAULTS["terminal_rivet_diameter"]["value"], 1.6)
        self.assertEqual(TERMINAL_PCB_DEFAULTS["terminal_rivet_diameter"]["status"], "preliminary")
        self.assertIn("fostex_ft17h-terminals.jpg", TERMINAL_PCB_DEFAULTS["terminal_blade_width"]["provenance"])
        self.assertAlmostEqual(TERMINAL_PCB_DEFAULTS["terminal_blade_projection"]["value"], 4.2)
        self.assertIn("fostex_FT17H.png", TERMINAL_PCB_DEFAULTS["terminal_pair_half_spacing"]["provenance"])
        self.assertIn("side elevation", TERMINAL_PCB_DEFAULTS["terminal_blade_projection"]["provenance"])
        self.assertIn("fostex_ft17h-terminals.jpg", TERMINAL_PCB_DEFAULTS["terminal_attachment_width"]["provenance"])
        self.assertEqual(TERMINAL_PCB_DEFAULTS["terminal_depth_offset"]["value"], 0.0)
        self.assertEqual(TERMINAL_PCB_DEFAULTS["terminal_depth_offset"]["status"], "preliminary")
        self.assertIn("fostex_FT17H.png", TERMINAL_PCB_DEFAULTS["terminal_depth_offset"]["provenance"])
        self.assertIn("fostex_FT17H.png", TERMINAL_PCB_DEFAULTS["terminal_blade_thickness"]["provenance"])
        self.assertEqual(VOICE_COIL_DEFAULTS["former_od"]["status"], "preliminary")
        self.assertLess(VOICE_COIL_DEFAULTS["former_od"]["value"], VOICE_COIL_DEFAULTS["winding_od"]["value"])
        self.assertIn("voice_coil_magnetic_gap_fit", {i.interface_id for i in INTERFACES})
        self.assertIn("front_case_terminal_cutout", {i.interface_id for i in INTERFACES})
        self.assertTrue(DEFAULT_FIT.validate())
        self.assertAlmostEqual(fit_report()["inner_radial_clearance"], 0.2)
        self.assertAlmostEqual(fit_report()["outer_radial_clearance"], 0.2)

    def test_interfaces_reference_known_components(self):
        validate_interfaces(INTERFACES, {item.component_id for item in COMPONENTS})

    def test_preliminary_parameter_is_valid_model_input(self):
        parameter = ParameterSpec(
            "front_case.wall_thickness", "front_case", 2.0, "mm",
            "preliminary", "initial CAD construction estimate",
        )
        validate_parameter(parameter)
        validate_parameters((parameter,), {item.component_id for item in COMPONENTS})

        confirmed = ParameterSpec(
            "flange.bevel_height", "mounting_flange", 0.8, "mm",
            "user_confirmed", "User explicitly confirmed axial bevel height",
        )
        validate_parameter(confirmed)
        observed = ParameterSpec(
            "phase_plug.support_count", "phase_plug", 3, "count",
            "observed", "Three supports visible in source photograph",
        )
        validate_parameter(observed)

    def test_unknown_parameter_is_not_zero(self):
        parameter = ParameterSpec(
            "dome.height", "dome_voice_coil_former", None, "mm",
            "unknown", "not yet established",
        )
        validate_parameter(parameter)
        with self.assertRaises(ValueError):
            validate_parameter(ParameterSpec(
                "bad.unknown", "front_case", 0.0, "mm",
                "unknown", "invalid zero placeholder",
            ))

    def test_parameter_dependency_must_resolve(self):
        parameter = ParameterSpec(
            "case.inner_diameter", "front_case", 50.0, "mm",
            "derived", "derived from outer diameter and wall thickness",
            depends_on=("front_case.outer_diameter",),
        )
        with self.assertRaises(ValueError):
            validate_parameters((parameter,), {item.component_id for item in COMPONENTS})

    def test_exploded_view_accumulates_presentation_steps(self):
        view = ExplodedView(
            "test", "Test exploded view",
            (
                ExplodedStep("group", ("phase_plug_bullet", "phase_plug_supports"),
                             (0.0, 0.0, 5.0)),
                ExplodedStep("bullet_detail", ("phase_plug_bullet",),
                             (1.0, 0.0, 0.0)),
            ), "test",
        )
        validate_exploded_view(view)
        offsets = component_explosion_offsets(view)
        self.assertEqual(offsets["phase_plug_bullet"], (1.0, 0.0, 5.0))
        self.assertEqual(offsets["phase_plug_supports"], (0.0, 0.0, 5.0))

    def test_named_exploded_views_are_executable_provisional_presentations(self):
        complete = get_exploded_view("complete_driver")
        detail = get_exploded_view("motor_phase_plug_detail")
        self.assertEqual(complete.status, "provisional_presentation")
        self.assertEqual(detail.status, "provisional_presentation")
        self.assertTrue(complete.steps)
        self.assertTrue(detail.steps)
        complete_offsets = component_explosion_offsets(complete)
        detail_offsets = component_explosion_offsets(detail)
        self.assertIn("aluminium_cover", complete_offsets)
        self.assertIn("hidden_screws", complete_offsets)
        self.assertIn("rear_housing", complete_offsets)
        self.assertIn("phase_plug", complete_offsets)
        self.assertIn("motor_front", detail_offsets)
        self.assertIn("phase_plug", detail_offsets)
        self.assertNotIn("phase_plug_bullet", detail_offsets)
        self.assertNotIn("phase_plug_supports", detail_offsets)
        self.assertNotIn("phase_plug_carrier", detail_offsets)
        self.assertIn("voice_coil_dome", detail_offsets)
        self.assertIn("carrier_surround", detail_offsets)
        self.assertIn("voice_coil_former", detail_offsets)
        self.assertLess(detail_offsets["carrier_surround"][2],
                        detail_offsets["voice_coil_dome"][2])
        self.assertLess(detail_offsets["carrier_surround"][2],
                        detail_offsets["voice_coil_former"][2])
        self.assertLess(detail_offsets["voice_coil_former"][2],
                        detail_offsets["motor_front"][2])
        self.assertLess(detail_offsets["motor_front"][2],
                        detail_offsets["hidden_screws"][2])

    def test_exploded_view_rejects_duplicate_component_within_step(self):
        view = ExplodedView(
            "duplicate", "Duplicate component",
            (ExplodedStep("bad", ("phase_plug_bullet", "phase_plug_bullet"),
                          (0.0, 0.0, 1.0)),), "test",
        )
        with self.assertRaises(ValueError):
            validate_exploded_view(view)

    def test_exploded_view_rejects_unknown_component(self):
        view = ExplodedView(
            "invalid", "Invalid test",
            (ExplodedStep("bad", ("not_a_component",), (0.0, 0.0, 1.0)),),
            "test",
        )
        with self.assertRaises(ValueError):
            validate_exploded_view(view)


if __name__ == "__main__":
    unittest.main()
