"""Regression tests for the FT17H horn-mouth lateral profile."""
import unittest

from ft17h.components.front_case import (
    _build_horn_meridian,
    _build_horn_revolution_profile,
)


class HornMouthProfileTests(unittest.TestCase):
    def test_tractrix_reaches_inner_diameter_and_mouth_is_flat_with_vertical_od(self):
        mouth_radius = 20.0
        wall = 0.8
        flat_width = 0.8
        inner, outer, *_ = _build_horn_meridian(
            mouth_radius, 8.45, wall, 81, flat_width
        )
        profile = _build_horn_revolution_profile(
            inner, outer, mouth_radius, wall, flat_width
        )

        # The tractrix itself reaches the specified inner mouth diameter.
        self.assertAlmostEqual(inner[0][0], mouth_radius, places=9)
        self.assertAlmostEqual(inner[0][1], 0.0, places=9)

        # At the mouth, the normal-offset wall meets a radial flat land.
        outer_mouth = profile[len(inner) + len(outer) - 1]
        land_outer = profile[-2]
        outer_wall_foot = profile[-1]
        self.assertAlmostEqual(outer_mouth[1], land_outer[1], places=9)
        self.assertGreater(land_outer[0], outer_mouth[0])

        # The outside diameter descends vertically: no diagonal bevel edge.
        self.assertAlmostEqual(land_outer[0], outer_wall_foot[0], places=9)
        self.assertGreater(land_outer[1], outer_wall_foot[1])
        self.assertAlmostEqual(
            land_outer[0], mouth_radius + wall + flat_width, places=9
        )


if __name__ == "__main__":
    unittest.main()
