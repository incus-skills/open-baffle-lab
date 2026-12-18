"""Regression tests for the FT17H phase-plug profile and shared angular datum."""
import math
import sys
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "python"
sys.path.insert(0, str(PACKAGE_ROOT))

from ft17h.components import motor, phase_plug
from ft17h.assembly.front_acoustic_stack import resolve_angular_registration


class PhasePlugAngularRegistrationTests(unittest.TestCase):
    def test_three_arms_and_motor_screws_share_12_oclock_datum(self):
        phase, resolved_motor = resolve_angular_registration({}, {})
        self.assertAlmostEqual(phase, 90.0)
        self.assertAlmostEqual(
            resolved_motor["fixing_pattern_phase"]["value"], phase
        )
        arms = phase_plug.support_centres({})
        screws = motor.fixing_pattern_centres(
            motor.resolve_parameters(resolved_motor)
        )
        self.assertEqual(len(arms), 3)
        self.assertEqual(len(screws), 3)
        for arm, screw in zip(arms, screws):
            arm_angle = math.degrees(math.atan2(arm[1], arm[0])) % 360.0
            screw_angle = math.degrees(math.atan2(screw[1], screw[0])) % 360.0
            self.assertAlmostEqual(arm_angle, screw_angle, places=9)
        self.assertAlmostEqual(arms[0][0], 0.0, places=9)
        self.assertGreater(arms[0][1], 0.0)
        self.assertAlmostEqual(
            math.degrees(math.atan2(arms[0][1], arms[0][0])), 90.0
        )

    def test_motor_pattern_cannot_override_phase_plug_arm_phase(self):
        with self.assertRaisesRegex(ValueError, "derived from phase_plug.support_phase"):
            resolve_angular_registration({}, {"fixing_pattern_phase": 0.0})

    def test_bullet_has_short_rounded_tip_conical_transition_and_cylindrical_barrel(self):
        stations = phase_plug._value({}, "bullet_stations")
        tip_length = float(phase_plug._value({}, "bullet_tip_length"))
        max_radius = float(phase_plug._value({}, "bullet_max_radius"))
        self.assertAlmostEqual(stations[0][1], 0.0)
        self.assertAlmostEqual(stations[-2][1], tip_length)
        self.assertAlmostEqual(stations[-2][0], max_radius)
        self.assertAlmostEqual(stations[-1][0], max_radius)
        self.assertGreater(stations[-1][1], stations[-2][1])
        radii = [point[0] for point in stations]
        self.assertTrue(all(a < b for a, b in zip(radii[:-1], radii[1:-1])))
        # The revised nose transitions from a small rounded tip into a
        # substantially straighter conical flank; the rear barrel is constant.
        early_slope = (stations[2][0] - stations[1][0]) / (stations[2][1] - stations[1][1])
        mid_slope = (stations[5][0] - stations[4][0]) / (stations[5][1] - stations[4][1])
        self.assertGreater(early_slope, 0.0)
        self.assertGreater(mid_slope, 0.0)
        self.assertAlmostEqual(stations[-1][0], stations[-2][0])


if __name__ == "__main__":
    unittest.main()
