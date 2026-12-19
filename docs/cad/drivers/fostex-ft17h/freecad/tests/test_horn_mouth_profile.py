"""Regression tests for the FT17H horn-mouth lateral profile."""
import unittest

from ft17h.components.front_case import (
    _build_horn_meridian,
    _build_horn_revolution_profile,
)


class HornMouthProfileTests(unittest.TestCase):
    def test_tractrix_flat_top_and_unbevelled_vertical_outer_diameter(self):
        mouth_radius = 20.0
        wall = 0.8
        flat_extension = 0.8
        inner, outer, *_ = _build_horn_meridian(
            mouth_radius, 8.45, wall, 81, flat_extension
        )
        profile = _build_horn_revolution_profile(
            inner, outer, mouth_radius, wall, flat_extension
        )
        outer_diameter_radius = mouth_radius + wall + flat_extension

        # Tractrix reaches the inner mouth diameter at the mouth plane.
        self.assertAlmostEqual(inner[0][0], mouth_radius, places=9)
        self.assertAlmostEqual(inner[0][1], 0.0, places=9)

        # Preserve the true normal-offset outer-wall endpoint. It is above
        # the mouth plane; it must not be forced radially to the OD.
        outer_wall_mouth = outer[0]
        self.assertGreater(outer_wall_mouth[1], 0.0)
        self.assertLess(outer_wall_mouth[0], outer_diameter_radius)

        # The transition from the outer tractrix wall to the OD is radial
        # (horizontal), not diagonal: this is the flat upper shoulder.
        upper_land_outer = profile[-2]
        self.assertAlmostEqual(
            upper_land_outer[0], outer_diameter_radius, places=9
        )
        self.assertAlmostEqual(
            upper_land_outer[1], outer_wall_mouth[1], places=9
        )
        self.assertGreater(upper_land_outer[0], outer_wall_mouth[0])

        # OD descends at constant radius to the mouth plane: vertical,
        # not a bevel/chamfer.
        mouth_outer_edge = profile[-1]
        self.assertAlmostEqual(
            mouth_outer_edge[0], upper_land_outer[0], places=9
        )
        self.assertAlmostEqual(mouth_outer_edge[1], 0.0, places=9)

        # The lower mouth land is flat from the OD back to the inner ID.
        inner_mouth = profile[0]
        self.assertAlmostEqual(inner_mouth[0], mouth_radius, places=9)
        self.assertAlmostEqual(inner_mouth[1], 0.0, places=9)
        self.assertAlmostEqual(mouth_outer_edge[1], inner_mouth[1], places=9)
        self.assertGreater(mouth_outer_edge[0], inner_mouth[0])

        # No zero-length meridian edge was introduced by the square shoulder.
        for a, b in zip(profile, profile[1:] + profile[:1]):
            self.assertGreater(
                (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2, 1e-16
            )


if __name__ == "__main__":
    unittest.main()
