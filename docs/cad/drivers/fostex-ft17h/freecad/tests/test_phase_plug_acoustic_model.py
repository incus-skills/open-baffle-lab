"""Pure-Python tests for parameterised FT17H phase-plug acoustic relationships."""
import math
import sys
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.acoustics import phase_plug_model as model


class PhasePlugAcousticModelTests(unittest.TestCase):
    def setUp(self):
        self.horn = {"horn_throat_id": 16.9, "horn_mouth_id": 40.0}
        self.dome = {"dome_chord": 16.0, "dome_sagitta": 4.0}
        self.plug = {"bullet_max_radius": 4.2}

    def test_retained_tractrix_relationship_uses_current_inferred_diameters(self):
        result = model.resolve_model(self.horn, self.dome, self.plug)
        expected = model.tractrix_axial_from_mouth(20.0, 8.45)
        self.assertAlmostEqual(result["horn_throat_to_mouth_depth"], expected)
        self.assertAlmostEqual(result["horn_area_expansion_ratio"], (40.0 / 16.9) ** 2)
        self.assertAlmostEqual(result["horn_throat_area"], math.pi * 8.45 ** 2)

    def test_dome_example_is_calculated_but_remains_separately_parameterised(self):
        self.assertAlmostEqual(model.spherical_cap_radius(16.0, 4.0), 10.0)
        self.assertAlmostEqual(model.spherical_cap_profile_radius(4.0, 16.0, 4.0), 0.0)
        self.assertAlmostEqual(model.spherical_cap_profile_radius(0.0, 16.0, 4.0), 8.0)

    def test_axisymmetric_clear_area_is_not_claimed_as_three_channel_area(self):
        result = model.resolve_model(self.horn, self.dome, self.plug)
        expected = math.pi * (8.45 ** 2 - 4.2 ** 2)
        self.assertAlmostEqual(result["axisymmetric_throat_clear_area"], expected)
        self.assertIn("excludes support-arm blockage", result["evidence_boundary"])

    def test_replaceable_horn_profile_uses_same_interface(self):
        def linear_profile(mouth_radius, throat_radius):
            return 2.0 * (mouth_radius - throat_radius)
        result = model.resolve_model(self.horn, self.dome, self.plug, horn_profile=linear_profile)
        self.assertEqual(result["horn_profile_model"], "injected_replaceable_profile")
        self.assertAlmostEqual(result["horn_throat_to_mouth_depth"], 23.1)

    def test_parameter_changes_propagate_to_dependent_quantities(self):
        baseline = model.resolve_model(self.horn, self.dome, self.plug)
        changed = model.resolve_model(
            {"horn_throat_id": 18.0, "horn_mouth_id": 42.0},
            {"dome_chord": 18.0, "dome_sagitta": 4.5},
            {"bullet_max_radius": 5.0},
        )
        self.assertNotEqual(baseline["horn_throat_area"], changed["horn_throat_area"])
        self.assertNotEqual(baseline["horn_throat_to_mouth_depth"], changed["horn_throat_to_mouth_depth"])
        self.assertNotEqual(baseline["diaphragm_spherical_cap_radius"], changed["diaphragm_spherical_cap_radius"])
        self.assertNotEqual(baseline["axisymmetric_throat_clear_area"], changed["axisymmetric_throat_clear_area"])

    def test_annular_passage_area_profile_tracks_matched_horn_and_bullet_radii(self):
        profile = model.annular_passage_area_profile((
            (0.0, 8.45, 4.2), (1.0, 9.2, 4.2), (2.0, 10.1, 3.5),
        ))
        self.assertEqual(len(profile), 3)
        self.assertAlmostEqual(profile[0]["axisymmetric_clear_area"], math.pi * (8.45 ** 2 - 4.2 ** 2))
        self.assertGreater(profile[2]["axisymmetric_clear_area"], profile[1]["axisymmetric_clear_area"])

    def test_annular_passage_area_requires_positive_clearance_and_ordered_stations(self):
        with self.assertRaises(ValueError):
            model.annular_passage_area(4.0, 4.0)
        with self.assertRaises(ValueError):
            model.annular_passage_area_profile(((0.0, 8.0, 4.0),))
        with self.assertRaises(ValueError):
            model.annular_passage_area_profile(((1.0, 8.0, 4.0), (1.0, 9.0, 4.0)))

    def test_rejects_incompatible_throat_or_plug_envelope(self):
        with self.assertRaises(ValueError):
            model.resolve_model({"horn_throat_id": 40.0, "horn_mouth_id": 40.0}, self.dome, self.plug)
        with self.assertRaises(ValueError):
            model.resolve_model(self.horn, self.dome, {"bullet_max_radius": 9.0})

    def test_alpha_power_law_matches_corrected_station_values(self):
        # Compare to the exact equation rather than rounded table entries.
        # In particular, 1 - sqrt(0.1) = 0.683772..., not 0.682.
        for alpha in (0.3, 0.5, 0.7, 1.0, 2.0):
            radius = model.phase_plug_power_profile(0.1, 0.0, 1.0, 1.0, alpha)
            self.assertAlmostEqual(radius, 1.0 - 0.1 ** alpha, places=12)
        self.assertAlmostEqual(model.phase_plug_power_profile(0.0, 0.0, 1.0, 4.2, 0.5), 4.2)
        self.assertAlmostEqual(model.phase_plug_power_profile(1.0, 0.0, 1.0, 4.2, 0.5), 0.0)

    def test_alpha_profile_supports_reversed_global_axial_direction(self):
        self.assertAlmostEqual(
            model.phase_plug_power_profile(-0.5, 0.0, -1.0, 4.0, 1.0), 2.0
        )

    def test_alpha_profile_rejects_invalid_exponent_registration_and_station(self):
        for args in ((0.5, 0.0, 1.0, 4.0, 0.0), (0.5, 0.0, 0.0, 4.0, 1.0),
                     (1.1, 0.0, 1.0, 4.0, 1.0)):
            with self.assertRaises(ValueError):
                model.phase_plug_power_profile(*args)

    def test_tractrix_radius_inverse_is_consistent_at_throat_midpoint_and_mouth(self):
        mouth, throat = 20.0, 8.45
        depth = model.tractrix_axial_from_mouth(mouth, throat)
        for z, expected in ((0.0, throat), (depth, mouth)):
            self.assertAlmostEqual(model.tractrix_radius_at_throat_station(z, mouth, throat), expected)
        mid_radius = model.tractrix_radius_at_throat_station(depth / 2.0, mouth, throat)
        self.assertGreater(mid_radius, throat)
        self.assertLess(mid_radius, mouth)

    def test_registered_candidate_couples_alpha_to_tractrix_area_and_arm_blockage(self):
        depth = model.tractrix_axial_from_mouth(20.0, 8.45)
        params = {
            "bullet_max_radius": 4.2,
            "bullet_alpha": 0.5,
            "bullet_base_axial_from_throat": 0.0,
            "bullet_tip_axial_from_throat": depth * 0.8,
            "support_arm_count": 3,
            "support_arm_width": 0.4,
            "support_arm_height": 0.8,
            "support_arm_invalid_zones": ((depth * 0.35, depth * 0.45),),
        }
        result = model.registered_phase_plug_passage(self.horn, params, sample_count=11)
        self.assertEqual(len(result["stations"]), 11)
        first = result["stations"][0]
        self.assertAlmostEqual(first["phase_plug_outer_radius"], 4.2)
        self.assertAlmostEqual(first["support_arm_blockage_area"], 3 * 0.4 * 0.8)
        self.assertAlmostEqual(first["effective_passage_area"],
                               first["annular_passage_area"] - 3 * 0.4 * 0.8)
        invalid = [row for row in result["stations"] if row["arm_model_status"] == "invalid_zone"]
        self.assertTrue(invalid)
        self.assertTrue(all(row["effective_passage_area"] is None for row in invalid))

    def test_registered_candidate_leaves_effective_area_unresolved_without_arm_dimensions(self):
        depth = model.tractrix_axial_from_mouth(20.0, 8.45)
        params = {
            "bullet_max_radius": 4.2, "bullet_alpha": 0.5,
            "bullet_base_axial_from_throat": 0.0,
            "bullet_tip_axial_from_throat": depth * 0.8,
        }
        result = model.registered_phase_plug_passage(self.horn, params, sample_count=5)
        self.assertEqual(result["arm_dimensions_status"], "unresolved")
        self.assertTrue(all(row["effective_passage_area"] is None for row in result["stations"]))
        self.assertTrue(all(row["arm_model_status"] == "dimensions_unresolved" for row in result["stations"]))

    def test_registered_candidate_rejects_horn_intersection_and_out_of_range_registration(self):
        depth = model.tractrix_axial_from_mouth(20.0, 8.45)
        intersects = {
            "bullet_max_radius": 9.0, "bullet_alpha": 0.5,
            "bullet_base_axial_from_throat": 0.0,
            "bullet_tip_axial_from_throat": depth * 0.5,
        }
        with self.assertRaises(ValueError):
            model.registered_phase_plug_passage(self.horn, intersects)
        outside = {
            "bullet_max_radius": 4.2, "bullet_alpha": 0.5,
            "bullet_base_axial_from_throat": -0.1,
            "bullet_tip_axial_from_throat": depth * 0.5,
        }
        with self.assertRaises(ValueError):
            model.registered_phase_plug_passage(self.horn, outside)


if __name__ == "__main__":
    unittest.main()
