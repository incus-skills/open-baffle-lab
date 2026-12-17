"""Regression tests for the FT17H horn-mouth lateral profile."""
import unittest

from ft17h.components.front_case import (
    _build_horn_meridian,
    _build_horn_revolution_profile,
)


class HornMouthProfileTests(unittest.TestCase):
    def test_tractrix_inner_id_flat_annulus_and_vertical_outer_diameter(self):
        mouth_radius = 20.0
        wall = 0.8
        flat_width = 0.8
        inner, outer, *_ = _build_horn_meridian(
            mouth_radius, 8.45, wall, 81, flat_width
        )
        profile = _build_horn_revolution_profile(
            inner, outer, mouth_radius, wall, flat_width
        )
        outer_diameter_radius = mouth_radius + wall + flat_width

        # Tractrix reaches the inner mouth diameter at the mouth plane.
        self.assertAlmostEqual(inner[0][0], mouth_radius, places=9)
        self.assertAlmostEqual(inner[0][1], 0.0, places=9)

        # Offset exterior terminates at the OD, above the flat mouth plane.
        outer_wall_top = profile[-2]
        outer_wall_foot = profile[-1]
        self.assertAlmostEqual(outer_wall_top[0], outer_diameter_radius, places=9)
        self.assertGreater(outer_wall_top[1], 0.0)

        # OD is vertical, with no diagonal segment at the outside edge.
        self.assertAlmostEqual(outer_wall_foot[0], outer_wall_top[0], places=9)
        self.assertAlmostEqual(outer_wall_foot[1], 0.0, places=9)

        # The final closing edge is the flat annular top from inner ID to OD.
        inner_mouth = profile[0]
        self.assertAlmostEqual(inner_mouth[0], mouth_radius, places=9)
        self.assertAlmostEqual(inner_mouth[1], 0.0, places=9)
        self.assertAlmostEqual(outer_wall_foot[1], inner_mouth[1], places=9)
        self.assertGreater(outer_wall_foot[0], inner_mouth[0])

        # The meridian contains no zero-length edge introduced by the closure.
        for a, b in zip(profile, profile[1:] + profile[:1]):
            self.assertGreater(
                (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2, 1e-16
            )


if __name__ == "__main__":
    unittest.main()
