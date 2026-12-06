import unittest

from configuration import (
    Configuration, ConfigurationComponent, MountedOn, RealisesTarget,
    SharesTarget, SpatiallyRelated, SurfaceLocation, mounted_on,
    realises_target, shares_target, spatially_related,
)
from model import (
    BaffleRealisation, DriverMount, GeometryEvidence, IDENTITY_4, Panel,
    TargetSurface,
)


def component(component_id, kind, geometry, frame=None, world=None):
    return ConfigurationComponent(
        component_id, kind, geometry,
        frame or f"frame:{component_id}", world,
    )


def driver(driver_id, u, v):
    return DriverMount(driver_id, u, v)


def single_driver_configuration():
    target = component("target-main", "target_surface", TargetSurface.flat(),
                       "frame:baffle-main")
    mount = driver("driver-beta", 0.35, 0.6)
    driver_component = component("driver-beta", "driver", mount,
                                  "frame:driver-beta")
    realisation = component(
        "baffle-continuous", "physical_realisation",
        BaffleRealisation(kind="continuous"), "frame:baffle-main")
    return Configuration(
        "single-baffle-one-driver",
        (target, driver_component, realisation),
        (
            mounted_on("driver-beta", "target-main",
                       at=SurfaceLocation(0.35, 0.6), axis=(0, 0, 1),
                       relationship_id="mount-beta"),
            realises_target("baffle-continuous", "target-main",
                            relationship_id="realises-target"),
        ),
    )


class ConfigurationCompositionTests(unittest.TestCase):
    def test_configuration_component_is_composable_and_wraps_curve_domain(self):
        from model import ComposableGeometry, ParametricCurve3D
        curve = ParametricCurve3D(
            lambda t: ((t, 0.0, 0.0), (1.0, 0.0, 0.0)),
            description="cutout-edge")
        wrapped = component("cutout-edge-1", "boundary_curve", curve,
                            "frame:driver-datum")
        self.assertIsInstance(wrapped, ComposableGeometry)
        self.assertEqual(wrapped.geometry_id, "cutout-edge-1")
        self.assertEqual(wrapped.geometry.parameter_domain.start, 0.0)
        self.assertEqual(wrapped.geometry.parameter_domain.end, 1.0)

    def test_single_baffle_with_one_driver(self):
        config = single_driver_configuration()
        self.assertEqual(len(config.components), 3)
        self.assertEqual(len(config.relationships), 2)
        self.assertEqual(config.component("driver-beta").coordinate_frame,
                         "frame:driver-beta")

    def test_split_baffle_two_drivers_share_one_target(self):
        target = component("target", "target_surface", TargetSurface.flat(),
                           "frame:target")
        left = component(
            "panel-left", "physical_realisation",
            Panel("left", IDENTITY_4, (0.2, 0.4)), "frame:panel-left")
        right = component(
            "panel-right", "physical_realisation",
            Panel("right", IDENTITY_4, (0.2, 0.4)), "frame:panel-right")
        left_driver = component("driver-left", "driver",
                                 driver("driver-left", 0.25, 0.5))
        right_driver = component("driver-right", "driver",
                                  driver("driver-right", 0.75, 0.5))
        relations = (
            mounted_on("driver-left", "target",
                       at=SurfaceLocation(0.25, 0.5), axis=(0, 0, 1),
                       relationship_id="mount-left"),
            mounted_on("driver-right", "target",
                       at=SurfaceLocation(0.75, 0.5), axis=(0, 0, 1),
                       relationship_id="mount-right"),
            realises_target("panel-left", "target",
                            relationship_id="left-realises"),
            realises_target("panel-right", "target",
                            relationship_id="right-realises"),
            shares_target("panel-left", "panel-right", target_id="target",
                          relationship_id="shared-target"),
            spatially_related("panel-left", "panel-right",
                              relationship="split_baffle_pair",
                              relationship_id="split-pair"),
        )
        config = Configuration(
            "split-baffle-two-drivers",
            (target, left, right, left_driver, right_driver),
            relations,
        )
        self.assertEqual(len(config.components), 5)
        self.assertEqual(sum(isinstance(r, MountedOn) for r in config.relationships), 2)
        self.assertTrue(any(isinstance(r, SharesTarget) for r in config.relationships))


    def test_drivers_can_mount_on_distinct_surface_components(self):
        surface_a = component("surface-a", "surface", TargetSurface.flat(),
                              "frame:surface-a")
        surface_b = component("surface-b", "surface", TargetSurface.flat(),
                              "frame:surface-b")
        driver_a = component("driver-a", "driver", driver("driver-a", 0.2, 0.3))
        driver_b = component("driver-b", "driver", DriverMount(
            "driver-b", 0.7, 0.6, mounting_axis_surface=(0, 1, 0)))
        config = Configuration(
            "drivers-on-independent-surfaces",
            (surface_a, surface_b, driver_a, driver_b),
            (
                mounted_on("driver-a", "surface-a",
                           at=SurfaceLocation(0.2, 0.3), axis=(0, 0, 1),
                           relationship_id="mount-a"),
                mounted_on("driver-b", "surface-b",
                           at=SurfaceLocation(0.7, 0.6), axis=(0, 1, 0),
                           relationship_id="mount-b"),
            ),
        )
        self.assertEqual(config.component("surface-a").coordinate_frame,
                         "frame:surface-a")
        self.assertEqual(config.component("surface-b").coordinate_frame,
                         "frame:surface-b")
        self.assertEqual(len(config.relationships), 2)

    def test_faceted_realisation_references_same_target_without_parent_tree(self):
        target = component("target", "target_surface", TargetSurface.flat(),
                           "frame:target")
        panel_a = Panel("facet-a", IDENTITY_4, (0.1, 0.2))
        panel_b = Panel("facet-b", IDENTITY_4, (0.1, 0.2))
        faceted = component(
            "faceted-baffle", "physical_realisation",
            BaffleRealisation(kind="faceted", panels=(panel_a, panel_b)),
            "frame:faceted-baffle")
        config = Configuration(
            "faceted-same-target", (target, faceted),
            (realises_target("faceted-baffle", "target",
                             relationship_id="faceted-realises"),),
        )
        self.assertEqual(config.component("faceted-baffle").geometry.kind, "faceted")
        self.assertEqual(len(config.components), 2)

    def test_unresolved_spatial_relationship_is_preserved(self):
        target = component("target", "target_surface", TargetSurface.flat())
        panel = component(
            "panel", "physical_realisation",
            BaffleRealisation(kind="continuous"))
        relation = spatially_related(
            "target", "panel", relationship="correspondence_not_yet_assessed",
            relationship_id="unresolved-correspondence")
        config = Configuration("unresolved-relation", (target, panel), (relation,))
        self.assertEqual(config.relationships[0].status, "unresolved")
        self.assertEqual(config.relationships[0].evidence.status, "unresolved")

    def test_room_and_listener_remain_separate_components_and_frames(self):
        target = component("baffle-target", "target_surface", TargetSurface.flat(),
                           "frame:baffle")
        room = component("room", "room", object(), "frame:room",
                         world=IDENTITY_4)
        listener = component("listener", "listener", object(), "frame:listener",
                             world=IDENTITY_4)
        relation = spatially_related(
            "baffle-target", "listener",
            relationship="listening_observation_relation",
            relationship_id="listener-relation")
        config = Configuration(
            "speaker-room-listener",
            (target, room, listener), (relation,), world_frame_id="world")
        self.assertNotEqual(config.component("room").coordinate_frame,
                            config.component("listener").coordinate_frame)
        self.assertEqual(config.relationships[0].status, "unresolved")
        self.assertIs(config.component("room").geometry.__class__, object)

    def test_mounted_on_rejects_non_surface_location_and_non_three_vector(self):
        with self.assertRaisesRegex(ValueError, "SurfaceLocation"):
            MountedOn("bad-location", "driver", "surface", (0.2, 0.3),
                      (0, 0, 1))
        with self.assertRaisesRegex(ValueError, "three components"):
            MountedOn("bad-axis", "driver", "surface",
                      SurfaceLocation(0.2, 0.3), (1, 0))

    def test_world_transform_requires_named_world_frame(self):
        placed = component("target", "target_surface", TargetSurface.flat(),
                           world=IDENTITY_4)
        with self.assertRaisesRegex(ValueError, "world_frame_id"):
            Configuration("missing-world", (placed,))
        config = Configuration("placed", (placed,), world_frame_id="world:lab")
        self.assertEqual(config.world_frame_id, "world:lab")

    def test_duplicate_component_and_relationship_ids_rejected(self):
        target = component("target", "target_surface", TargetSurface.flat())
        with self.assertRaisesRegex(ValueError, "component identifiers"):
            Configuration("duplicate-components", (target, target))
        relation = spatially_related("a", "b", relationship="near",
                                     relationship_id="same")
        with self.assertRaisesRegex(ValueError, "relationship identifiers"):
            Configuration("duplicate-relations", (target,), (relation, relation))

    def test_unknown_and_wrong_kind_relationship_references_rejected(self):
        target = component("target", "target_surface", TargetSurface.flat())
        mount = driver("driver", 0.5, 0.5)
        driver_component = component("driver", "driver", mount)
        with self.assertRaisesRegex(ValueError, "unknown component"):
            Configuration(
                "unknown", (target, driver_component),
                (mounted_on("driver", "missing",
                            at=SurfaceLocation(0.5, 0.5), axis=(0, 0, 1),
                            relationship_id="mount"),),
            )
        wrong = component("not-driver", "other", object())
        with self.assertRaisesRegex(ValueError, "requires a driver"):
            Configuration(
                "wrong-kind", (target, wrong),
                (mounted_on("not-driver", "target",
                            at=SurfaceLocation(0.5, 0.5), axis=(0, 0, 1),
                            relationship_id="mount"),),
            )

    def test_mount_relationship_must_agree_with_driver_mount(self):
        target = component("target", "target_surface", TargetSurface.flat())
        driver_component = component("driver", "driver", driver("driver", 0.2, 0.3))
        with self.assertRaisesRegex(ValueError, "location conflicts"):
            Configuration(
                "mismatch", (target, driver_component),
                (mounted_on("driver", "target",
                            at=SurfaceLocation(0.8, 0.3), axis=(0, 0, 1),
                            relationship_id="mount"),),
            )

    def test_driver_has_one_mounting_relationship(self):
        target = component("target", "target_surface", TargetSurface.flat())
        driver_component = component("driver", "driver", driver("driver", 0.2, 0.3))
        relations = (
            mounted_on("driver", "target", at=SurfaceLocation(0.2, 0.3),
                       axis=(0, 0, 1), relationship_id="mount-1"),
            mounted_on("driver", "target", at=SurfaceLocation(0.2, 0.3),
                       axis=(0, 0, 1), relationship_id="mount-2"),
        )
        with self.assertRaisesRegex(ValueError, "only one mounted_on"):
            Configuration("double-mount", (target, driver_component), relations)

    def test_shared_target_requires_explicit_target_correspondence(self):
        target = component("target", "target_surface", TargetSurface.flat())
        a = component("a", "physical_realisation", BaffleRealisation())
        b = component("b", "physical_realisation", BaffleRealisation())
        relation = shares_target("a", "b", target_id="target",
                                 relationship_id="shared")
        with self.assertRaisesRegex(ValueError, "requires both components"):
            Configuration("missing-correspondence", (target, a, b), (relation,))

    def test_shared_target_relationship_order_is_not_significant(self):
        target = component("target", "target_surface", TargetSurface.flat())
        a = component("a", "physical_realisation", BaffleRealisation())
        b = component("b", "physical_realisation", BaffleRealisation())
        relations = (
            shares_target("a", "b", target_id="target", relationship_id="shared"),
            realises_target("a", "target", relationship_id="a-realises"),
            realises_target("b", "target", relationship_id="b-realises"),
        )
        config = Configuration("order-independent", (target, a, b), relations)
        self.assertEqual(len(config.relationships), 3)


if __name__ == "__main__":
    unittest.main()
