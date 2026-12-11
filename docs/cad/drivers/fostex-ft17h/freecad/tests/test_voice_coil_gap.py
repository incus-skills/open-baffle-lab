"""FreeCAD-independent tests for the coupled voice-coil / magnetic-gap fit."""
import sys
import unittest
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
        self.assertAlmostEqual(report["outer_radial_clearance"], 0.3)
        self.assertAlmostEqual(report["winding_axial_overlap"], 2.5)

    def test_former_and_winding_are_distinct_envelopes(self):
        self.assertEqual(COMPONENT_ID, "voice_coil")
        self.assertLess(DEFAULT_PARAMETERS["former_od"]["value"],
                        DEFAULT_PARAMETERS["winding_od"]["value"])
        self.assertEqual(DEFAULT_PARAMETERS["former_od"]["status"], "preliminary")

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
