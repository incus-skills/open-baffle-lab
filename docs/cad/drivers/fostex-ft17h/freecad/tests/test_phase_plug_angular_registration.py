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

    def test_bullet_is_a_pointed_revolved_taper_with_full_length_barrel(self):
        stations = phase_plug._value({}, "bullet_stations")
        tip_length = float(phase_plug._value({}, "bullet_tip_length"))
        barrel_height = float(phase_plug._value({}, "bullet_barrel_height"))
        total_length = float(phase_plug._value({}, "bullet_length"))
        max_radius = float(phase_plug._value({}, "bullet_max_radius"))

        self.assertEqual(len(stations), 3)
        self.assertEqual(stations[0], (0.0, 0.0))
        self.assertEqual(stations[1], (max_radius, tip_length))
        self.assertEqual(stations[2], (max_radius, total_length))
        self.assertAlmostEqual(tip_length + barrel_height, total_length)

        # The nose is one straight meridian from the axis apex to the
        # full-radius station; the rear barrel retains the same radius.
        mid_station = tip_length / 2.0
        self.assertAlmostEqual(
            phase_plug.profile_radius_at_station(stations, mid_station),
            max_radius / 2.0,
        )
        self.assertAlmostEqual(
            phase_plug.profile_radius_at_station(stations, tip_length),
            max_radius,
        )
        self.assertAlmostEqual(
            phase_plug.profile_radius_at_station(stations, total_length),
            max_radius,
        )


if __name__ == "__main__":
    unittest.main()
