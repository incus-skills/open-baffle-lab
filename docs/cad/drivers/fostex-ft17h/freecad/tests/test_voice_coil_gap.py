"""FreeCAD-independent tests for the coupled voice-coil / magnetic-gap fit."""
import sys
import unittest
from dataclasses import replace
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.interfaces.voice_coil_gap import DEFAULT_FIT, VoiceCoilGapFit, fit_report
from ft17h.components.voice_coil import COMPONENT_ID, DEFAULT_PARAMETERS


class VoiceCoilGapTests(unittest.TestCase):
    def test_preliminary_fit_is_coherent_and_explicit(self):
        self.assertTrue(DEFAULT_FIT.validate())
        report = fit_report()
        self.assertAlmostEqual(report["inner_radial_clearance"], 0.2)
        self.assertAlmostEqual(report["outer_radial_clearance"], 0.2)
        self.assertAlmostEqual(report["winding_axial_overlap"], 2.5)

    def test_former_and_winding_are_distinct_envelopes(self):
        self.assertEqual(COMPONENT_ID, "voice_coil")
        self.assertLess(DEFAULT_PARAMETERS["former_od"]["value"],
                        DEFAULT_PARAMETERS["winding_od"]["value"])
        self.assertEqual(DEFAULT_PARAMETERS["former_od"]["status"], "preliminary")


    def test_dome_profile_is_explicit_and_example_dimensions_are_not_transferred(self):
        from ft17h.components.voice_coil import dome_profile_summary, spherical_cap_radius
        profile = dome_profile_summary()
        self.assertEqual(profile["model"], "spherical_cap")
        self.assertAlmostEqual(profile["chord"], 20.0)
        self.assertAlmostEqual(profile["sagitta"], 4.5)
        self.assertAlmostEqual(profile["sphere_radius"], 13.3611111111)
        self.assertIn("not used as FT17H dimensions", profile["reference_image_role"])
        self.assertAlmostEqual(spherical_cap_radius(8.0, 4.0), 10.0)

    def test_dome_profile_rejects_nonpositive_geometry(self):
        from ft17h.components.voice_coil import spherical_cap_radius
        with self.assertRaises(ValueError):
            spherical_cap_radius(0.0, 4.0)

    def test_station_defined_dome_meridian_is_editable_and_independent(self):
        from ft17h.components.voice_coil import resolve_dome_meridian, dome_profile_summary
        parameters = {
            "dome_profile_model": "meridian_spline",
            "dome_meridian_stations": (
                (1.0, 0.0), (0.75, 0.30), (0.5, 0.62),
                (0.25, 0.88), (0.0, 1.0),
            ),
            "dome_outer_radius": 10.0,
            "dome_inner_radius": 9.5,
            "dome_cap_height": 4.5,
        }
        result = resolve_dome_meridian(parameters)
        self.assertEqual(result["model"], "meridian_spline")
        self.assertEqual(result["stations"], parameters["dome_meridian_stations"])
        self.assertEqual(result["outer_meridian"][0], (10.0, 0.0))
        self.assertEqual(result["outer_meridian"][-1], (0.0, -4.5))
        self.assertEqual(result["inner_meridian"][0], (0.0, -4.5))
        self.assertEqual(result["inner_meridian"][-1], (9.5, 0.0))
        self.assertIsNone(dome_profile_summary(parameters)["sphere_radius"])
        self.assertIn("not a constant-thickness offset",
                      result["inner_profile_relationship"])

    def test_station_defined_dome_meridian_rejects_bad_order_or_endpoints(self):
        from ft17h.components.voice_coil import resolve_dome_meridian
        bad_tables = (
            ((0.9, 0.0), (0.5, 0.5), (0.0, 1.0)),
            ((1.0, 0.0), (0.5, 0.7), (0.6, 0.8), (0.0, 1.0)),
            ((1.0, 0.0), (0.5, 0.5), (0.0, 0.9)),
            ((1.0, 0.0), (0.5, 1.1), (0.0, 1.0)),
        )
        for stations in bad_tables:
            with self.subTest(stations=stations):
                with self.assertRaises(ValueError):
                    resolve_dome_meridian({
                        "dome_profile_model": "meridian_spline",
                        "dome_meridian_stations": stations,
                    })

    def test_spherical_cap_remains_default_profile_model(self):
        from ft17h.components.voice_coil import dome_profile_summary
        profile = dome_profile_summary()
        self.assertEqual(profile["model"], "spherical_cap")
        self.assertAlmostEqual(profile["sphere_radius"], 13.3611111111)

    def test_authoritative_pole_to_bore_relationship(self):
        self.assertAlmostEqual(
            DEFAULT_FIT.bore_id,
            DEFAULT_FIT.pole_piece_od + 2 * DEFAULT_FIT.radial_gap_clearance,
        )
        self.assertTrue(DEFAULT_FIT.validate())

    def test_inconsistent_bore_id_is_rejected(self):
        fit = replace(DEFAULT_FIT, bore_id=16.3, gap_outer_id=16.3)
        with self.assertRaisesRegex(ValueError, "bore_ID must equal"):
            fit.validate()

    def test_zero_or_negative_magnetic_gap_clearance_is_rejected(self):
        for clearance in (0.0, -0.1):
            with self.subTest(clearance=clearance):
                fit = replace(
                    DEFAULT_FIT,
                    radial_gap_clearance=clearance,
                    bore_id=13.3 + 2 * clearance,
                    gap_outer_id=13.3 + 2 * clearance,
                )
                with self.assertRaisesRegex(ValueError, "must be positive"):
                    fit.validate()

    def test_winding_that_exceeds_gap_is_rejected(self):
        fit = replace(DEFAULT_FIT, winding_od=16.3)
        with self.assertRaisesRegex(ValueError, "Radial envelopes must nest"):
            fit.validate()

    def test_zero_axial_overlap_is_rejected(self):
        fit = replace(DEFAULT_FIT, winding_axial_start=3.0, winding_axial_end=4.0)
        with self.assertRaisesRegex(ValueError, "does not overlap"):
            fit.validate()

    def test_minimum_clearance_boundary_is_enforced(self):
        self.assertTrue(DEFAULT_FIT.validate(minimum_clearance=0.19))
        with self.assertRaisesRegex(ValueError, "Insufficient inner radial clearance"):
            DEFAULT_FIT.validate(minimum_clearance=0.21)

    def test_interference_is_rejected(self):
        fit = VoiceCoilGapFit(
            15.0, 15.2, 15.8, 17.5, 17.2, 0.0, 2.5, -1.0, 3.5
        )
        with self.assertRaises(ValueError):
            fit.validate()

    def test_axial_mismatch_is_rejected(self):
        fit = VoiceCoilGapFit(
            15.0, 15.4, 15.8, 16.6, 17.2, 5.0, 7.5, -1.0, 3.5
        )
        with self.assertRaises(ValueError):
            fit.validate()


if __name__ == "__main__":
    unittest.main()
