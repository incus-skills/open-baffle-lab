import math
import unittest

from model import (
    BaffleGeometry, BaffleRealisation, DriverMount, Panel, SourceReference,
    TargetSurface, transform_direction, transform_point,
)


class TargetSurfaceTests(unittest.TestCase):
    def test_flat_surface(self):
        self.assertEqual(TargetSurface.flat().point_and_normal(0.2, 0.4),
                         ((0.2, 0.4, 0.0), (0.0, 0.0, 1.0)))

    def test_curved_surface_point_and_normal(self):
        surface = TargetSurface((0, 0, 0, 0, 0, 0.5))
        point, normal = surface.point_and_normal(0, 0.2)
        self.assertAlmostEqual(point[2], 0.02)
        self.assertAlmostEqual(normal[1], -0.2/math.sqrt(1.04))
        self.assertAlmostEqual(sum(v*v for v in normal), 1.0)

    def test_mounting_and_acoustic_axes_are_independent(self):
        mount = DriverMount("Beta-12LTA", 0, 0,
                            mounting_axis_local=(0, 0, 1),
                            acoustic_axis_local=(0, 0.1, 1))
        self.assertNotEqual(mount.mounting_axis_local, mount.acoustic_axis_local)

    def test_surface_offset_uses_local_normal(self):
        surface = TargetSurface((0, 0, 0, 0, 0, 0.5))
        mount = DriverMount("driver", 0, 0.2, surface_offset_m=0.01)
        p = mount.position_on(surface)
        self.assertAlmostEqual(p[2], 0.02+0.01/math.sqrt(1.04))


class RealisationAndFrameTests(unittest.TestCase):
    def test_faceted_realisation_keeps_target_independent(self):
        target = TargetSurface((0, 0, 0, 0, 0, 0.5))
        panel = Panel("centre", (
            (1, 0, 0, 0), (0, 1, 0, 0),
            (0, 0, 1, 0), (0, 0, 0, 1)), (0.2, 0.3))
        geometry = BaffleGeometry(target, BaffleRealisation("faceted", panels=(panel,)))
        self.assertIs(geometry.target_surface, target)
        self.assertAlmostEqual(target.point_and_normal(0, 0.2)[0][2], 0.02)

    def test_world_placement_changes_world_not_local_position(self):
        mount = DriverMount("Beta-12LTA", 0, 0.2,
                            source=SourceReference(status="provisional"))
        placed = ((1, 0, 0, 1), (0, 1, 0, 2),
                  (0, 0, 1, 3), (0, 0, 0, 1))
        geometry = BaffleGeometry(drivers=(mount,), world_from_baffle=placed)
        self.assertEqual(geometry.driver_position_baffle("Beta-12LTA"),
                         (0.0, 0.2, 0.0))
        self.assertEqual(geometry.driver_position_world("Beta-12LTA"),
                         (1.0, 2.2, 3.0))

    def test_axis_transform_ignores_translation(self):
        placed = ((0, -1, 0, 10), (1, 0, 0, 20),
                  (0, 0, 1, 30), (0, 0, 0, 1))
        self.assertEqual(transform_point(placed, (1, 0, 0)), (10, 21, 30))
        self.assertEqual(transform_direction(placed, (1, 0, 0)), (0.0, 1.0, 0.0))

    def test_reject_invalid_realisation_and_transform(self):
        with self.assertRaises(ValueError):
            BaffleRealisation(kind="faceted")
        with self.assertRaises(ValueError):
            transform_point(((1, 0, 0, 0),) * 4, (0, 0, 0))

    def test_duplicate_driver_ids_rejected(self):
        with self.assertRaises(ValueError):
            BaffleGeometry(drivers=(DriverMount("same", 0, 0),
                                    DriverMount("same", 1, 0)))


if __name__ == "__main__":
    unittest.main()
