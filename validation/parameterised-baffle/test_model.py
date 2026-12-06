import math
import unittest

from model import (
    CircularArc, Interval, point_arc_min_distance, circular_arc_min_distance,
    BaffleGeometry, BaffleRealisation, DriverMount, GeometryEvidence,
    SharedPoint, LineSegment, ClosedLoop, Winding, ReferencePlane,
    point_in_loop, loop_contains_loop, line_line_min_distance, loop_min_distance,
    MountingInterface, Panel, RadiatingSurface, SourceReference,
    TargetSurface, transform_direction, transform_point, composability_gaps,
)


class TargetSurfaceTests(unittest.TestCase):
    def test_flat_surface_is_a_convenience_parametric_case(self):
        surface = TargetSurface.flat()
        self.assertEqual(surface.point_and_normal(0.2, 0.4),
                         ((0.2, 0.4, 0.0), (0.0, 0.0, 1.0)))

    def test_arbitrary_parametric_cylinder_not_representable_as_height_field(self):
        radius = 0.5

        def cylinder(u, v):
            return ((radius*math.cos(u), radius*math.sin(u), v),
                    (-radius*math.sin(u), radius*math.cos(u), 0.0),
                    (0.0, 0.0, 1.0))

        surface = TargetSurface(cylinder, "cylindrical_patch")
        frame = surface.frame_at(0.0, 0.3)
        self.assertAlmostEqual(frame.point[0], radius)
        self.assertAlmostEqual(frame.point[2], 0.3)
        self.assertAlmostEqual(frame.normal[0], 1.0)
        self.assertAlmostEqual(frame.normal[1], 0.0)
        self.assertAlmostEqual(sum(x*x for x in frame.tangent_u), 1.0)
        self.assertAlmostEqual(sum(x*x for x in frame.tangent_v), 1.0)

    def test_driver_axes_are_parameterised_in_local_surface_frame(self):
        radius = 0.5

        def cylinder(u, v):
            return ((radius*math.cos(u), radius*math.sin(u), v),
                    (-radius*math.sin(u), radius*math.cos(u), 0.0),
                    (0.0, 0.0, 1.0))

        surface = TargetSurface(cylinder)
        mount = DriverMount(
            "driver", 0.0, 0.2,
            mounting_axis_surface=(0, 0, 1),
            acoustic_axis_surface=(1, 0, 0),
        )
        self.assertEqual(mount.mounting_axis_baffle(surface), (1.0, 0.0, 0.0))
        self.assertEqual(mount.acoustic_axis_baffle(surface), (0.0, 1.0, 0.0))

    def test_surface_offset_uses_local_normal(self):
        surface = TargetSurface(
            lambda u, v: ((u, v, 0.5*v*v), (1, 0, 0), (0, 1, v)),
            "curved_height_patch")
        mount = DriverMount("driver", 0.0, 0.2, surface_offset_m=0.01)
        point = mount.position_on(surface)
        self.assertAlmostEqual(point[2], 0.02 + 0.01/math.sqrt(1.04))
        self.assertAlmostEqual(point[1], 0.2 - 0.01*0.2/math.sqrt(1.04))

    def test_degenerate_surface_parameterisation_rejected_at_evaluation(self):
        surface = TargetSurface(lambda u, v: ((u, v, 0), (1, 0, 0), (2, 0, 0)))
        with self.assertRaises(ValueError):
            surface.frame_at(0, 0)

    def test_surface_frame_orientation_is_independent_of_acoustic_axis(self):
        surface = TargetSurface.flat()
        mount = DriverMount("driver", 0, 0,
                            mounting_axis_surface=(0, 0, 1),
                            acoustic_axis_surface=(0, 0.1, 1))
        self.assertNotEqual(mount.mounting_axis_baffle(surface),
                            mount.acoustic_axis_baffle(surface))



class DriverGeometrySeparationTests(unittest.TestCase):
    def test_mounting_interface_and_radiating_surface_are_distinct_records(self):
        interface = MountingInterface(
            interface_type="flanged",
            seating_surface=GeometryEvidence("datasheet:front-flange", "provisional"),
            baffle_cutout=GeometryEvidence(status="unresolved"),
            fastener_pattern=GeometryEvidence("measured:bolt-circle", "measured"),
            sealing_boundary=GeometryEvidence(status="unresolved"),
            status="provisional",
        )
        radiator = RadiatingSurface(
            radiator_type="cone",
            geometry=GeometryEvidence("measurement:cone-profile", "provisional"),
            reference_point_driver=(0.0, 0.0, 0.012),
            reference_axis_driver=(0.0, 0.0, 1.0),
            status="provisional",
        )
        mount = DriverMount(
            "Beta-12LTA", 0.1, 0.2,
            mounting_interface=interface,
            radiating_surface=radiator,
        )
        self.assertIs(mount.mounting_interface, interface)
        self.assertIs(mount.radiating_surface, radiator)
        self.assertNotEqual(mount.mounting_interface.seating_surface,
                            mount.radiating_surface.geometry)

    def test_unknown_interface_and_radiator_geometry_remain_explicitly_unresolved(self):
        mount = DriverMount("FT17H", 0.0, 0.0)
        self.assertEqual(mount.mounting_interface.status, "unresolved")
        self.assertEqual(mount.mounting_interface.baffle_cutout.status, "unresolved")
        self.assertEqual(mount.radiating_surface.status, "unresolved")
        self.assertIsNone(mount.radiating_surface.reference_point_driver)
        self.assertIsNone(mount.radiating_surface.reference_axis_driver)

    def test_invalid_geometry_evidence_status_rejected(self):
        with self.assertRaises(ValueError):
            GeometryEvidence(reference="source", status="assumed")
        with self.assertRaises(ValueError):
            RadiatingSurface(reference_axis_driver=(0.0, 0.0, 0.0))


class DriverDatumTransformTests(unittest.TestCase):
    def test_driver_local_roll_is_explicit_and_maps_local_geometry(self):
        # A quarter-turn about the driver datum's normal is not recoverable
        # from a mounting axis alone; the full datum transform records it.
        rolled = (
            (0.0, -1.0, 0.0, 0.01),
            (1.0,  0.0, 0.0, 0.02),
            (0.0,  0.0, 1.0, 0.03),
            (0.0,  0.0, 0.0, 1.0),
        )
        radiator = RadiatingSurface(
            reference_point_driver=(1.0, 0.0, 0.0),
            reference_axis_driver=(0.0, 0.0, 1.0),
        )
        mount = DriverMount(
            "driver", 0.2, 0.3, surface_offset_m=0.005,
            radiating_surface=radiator,
            driver_datum_to_surface=rolled,
        )
        geometry = BaffleGeometry(
            target_surface=TargetSurface.flat(), drivers=(mount,))
        actual = geometry.radiator_reference_point_baffle("driver")
        for value, expected in zip(actual, (0.21, 1.32, 0.035)):
            self.assertAlmostEqual(value, expected)
        self.assertEqual(
            geometry.radiator_reference_axis_baffle("driver"),
            (0.0, 0.0, 1.0))

    def test_driver_datum_transform_follows_curved_surface_frame(self):
        radius = 0.5

        def cylinder(u, v):
            return ((radius*math.cos(u), radius*math.sin(u), v),
                    (-radius*math.sin(u), radius*math.cos(u), 0.0),
                    (0.0, 0.0, 1.0))

        mount = DriverMount(
            "driver", 0.0, 0.2,
            driver_datum_to_surface=(
                (1, 0, 0, 0), (0, 1, 0, 0),
                (0, 0, 1, 0), (0, 0, 0, 1)),
        )
        geometry = BaffleGeometry(
            target_surface=TargetSurface(cylinder), drivers=(mount,))
        self.assertAlmostEqual(
            geometry.driver_local_point_baffle("driver", (0, 0, 0))[0],
            radius)
        self.assertAlmostEqual(
            geometry.driver_local_direction_baffle("driver", (0, 0, 1))[0],
            1.0)

    def test_driver_local_geometry_not_transformed_without_explicit_datum(self):
        geometry = BaffleGeometry(
            drivers=(DriverMount("unresolved", 0.0, 0.0),))
        with self.assertRaisesRegex(ValueError, "datum transform is unresolved"):
            geometry.driver_local_point_baffle("unresolved", (0, 0, 0))

    def test_invalid_driver_datum_transform_rejected(self):
        with self.assertRaises(ValueError):
            DriverMount(
                "bad", 0.0, 0.0,
                driver_datum_to_surface=((1, 0, 0, 0),) * 4)


class MountingInterfaceGeometryTests(unittest.TestCase):
    def test_parametric_seating_surface_and_cutout_boundary(self):
        from model import ParametricCurve3D, ParametricSurface3D, PointPattern3D
        surface = ParametricSurface3D(
            lambda u, v: ((u, v, 0.0), (1, 0, 0), (0, 1, 0)),
            (0, 1), (0, 1), "datum_seating_plane")
        boundary = ParametricCurve3D(
            lambda t: ((math.cos(2*math.pi*t), math.sin(2*math.pi*t), 0),
                       (-2*math.pi*math.sin(2*math.pi*t),
                        2*math.pi*math.cos(2*math.pi*t), 0)),
            (0, 1), "circular_cutout_boundary")
        pattern = PointPattern3D(((0.1, 0.0, 0.0), (-0.1, 0.0, 0.0)))
        interface = MountingInterface(
            seating_surface_geometry=surface,
            baffle_cutout_boundaries=(boundary,),
            fastener_pattern_geometry=pattern)
        self.assertEqual(interface.seating_surface_geometry.evaluate(0.2, 0.3)[0],
                         (0.2, 0.3, 0.0))
        self.assertAlmostEqual(interface.baffle_cutout_boundaries[0].evaluate(0.0)[0][0], 1.0)
        self.assertEqual(len(interface.fastener_pattern_geometry.points), 2)

    def test_sealing_boundary_and_clearance_surface_are_independent(self):
        from model import ParametricCurve3D, ParametricSurface3D
        interface = MountingInterface(
            sealing_boundaries=(ParametricCurve3D(
                lambda t: ((t, 0.0, 0.01), (1.0, 0.0, 0.0))),),
            clearance_envelope=ParametricSurface3D(
                lambda u, v: ((u, v, 0.02), (1, 0, 0), (0, 1, 0))))
        self.assertEqual(interface.seating_surface.status, "unresolved")
        self.assertEqual(interface.sealing_boundaries[0].evaluate(0.5)[0],
                         (0.5, 0.0, 0.01))
        self.assertEqual(interface.clearance_envelope.evaluate(0.2, 0.4)[0],
                         (0.2, 0.4, 0.02))

    def test_parametric_geometry_rejects_out_of_domain_and_singular_surface(self):
        from model import ParametricCurve3D, ParametricSurface3D
        curve = ParametricCurve3D(lambda t: ((t, 0, 0), (1, 0, 0)))
        with self.assertRaises(ValueError):
            curve.evaluate(1.1)
        surface = ParametricSurface3D(
            lambda u, v: ((u, v, 0), (1, 0, 0), (2, 0, 0)))
        with self.assertRaises(ValueError):
            surface.evaluate(0.2, 0.3)

    def test_geometry_shape_and_evidence_status_remain_independent(self):
        from model import ParametricSurface3D
        surface = ParametricSurface3D(
            lambda u, v: ((u, v, 0), (1, 0, 0), (0, 1, 0)))
        interface = MountingInterface(
            seating_surface=GeometryEvidence("drawing:seat", "provisional"),
            seating_surface_geometry=surface,
            baffle_cutout=GeometryEvidence(status="unresolved"))
        self.assertEqual(interface.seating_surface.status, "provisional")
        self.assertIsNotNone(interface.seating_surface_geometry)
        self.assertEqual(interface.baffle_cutout.status, "unresolved")
        self.assertEqual(interface.baffle_cutout_boundaries, ())


class GeometricRelationshipTests(unittest.TestCase):
    def test_cutout_curve_proximity_to_seating_surface(self):
        from model import ParametricCurve3D, ParametricSurface3D, assess_curve_surface_proximity
        seat = ParametricSurface3D(
            lambda u, v: ((u, v, 0.0), (1, 0, 0), (0, 1, 0)),
            (0, 1), (0, 1))
        boundary = ParametricCurve3D(
            lambda t: ((t, 0.5, 0.002), (1, 0, 0)), (0, 1))
        result = assess_curve_surface_proximity(
            boundary, seat, 0.003, 11, 11, 11)
        self.assertEqual(result.relation, "within_tolerance")
        self.assertAlmostEqual(result.minimum_distance_m, 0.002)
        self.assertEqual(result.sample_count_a, 11)
        self.assertEqual(result.sample_count_b, 121)

    def test_sealing_and_cutout_curve_separation(self):
        from model import ParametricCurve3D, assess_curve_curve_proximity
        seal = ParametricCurve3D(lambda t: ((t, 0.0, 0.0), (1, 0, 0)))
        cutout = ParametricCurve3D(lambda t: ((t, 0.0, 0.005), (1, 0, 0)))
        result = assess_curve_curve_proximity(seal, cutout, 0.001, 9)
        self.assertEqual(result.relation, "separated")
        self.assertAlmostEqual(result.minimum_distance_m, 0.005)

    def test_fastener_point_proximity_to_seating_surface(self):
        from model import ParametricSurface3D, assess_point_surface_proximity
        seat = ParametricSurface3D(
            lambda u, v: ((u, v, 0.0), (1, 0, 0), (0, 1, 0)),
            (0, 1), (0, 1))
        result = assess_point_surface_proximity(
            (0.5, 0.5, 0.01), seat, 0.011, 3, 3)
        self.assertEqual(result.relation, "within_tolerance")
        self.assertAlmostEqual(result.minimum_distance_m, 0.01)

    def test_invalid_tolerance_and_sampling_are_rejected(self):
        from model import ParametricCurve3D, assess_curve_curve_proximity
        curve = ParametricCurve3D(lambda t: ((t, 0, 0), (1, 0, 0)))
        with self.assertRaises(ValueError):
            assess_curve_curve_proximity(curve, curve, -0.1)
        with self.assertRaises(ValueError):
            assess_curve_curve_proximity(curve, curve, 0.1, 1)


class RealisationAndFrameTests(unittest.TestCase):
    def test_faceted_realisation_keeps_target_independent(self):
        target = TargetSurface(
            lambda u, v: ((u, v, 0.5*v*v), (1, 0, 0), (0, 1, v)))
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

    def test_world_axis_transform_includes_local_surface_orientation(self):
        surface = TargetSurface(
            lambda u, v: ((0, u, v), (0, 1, 0), (0, 0, 1)))
        mount = DriverMount("driver", 0, 0,
                            acoustic_axis_surface=(0, 0, 1))
        geometry = BaffleGeometry(target_surface=surface, drivers=(mount,))
        self.assertEqual(geometry.driver_acoustic_axis_world("driver"),
                         (1.0, 0.0, 0.0))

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


class ClosedLoopTopologyTests(unittest.TestCase):
    @staticmethod
    def square(x=0.0,y=0.0,size=1.0,reverse=False,plane=None):
        pts=[SharedPoint((x,y,0)),SharedPoint((x+size,y,0)),
             SharedPoint((x+size,y+size,0)),SharedPoint((x,y+size,0))]
        if reverse: pts.reverse()
        segs=tuple(LineSegment(pts[i],pts[(i+1)%4],reversed=reverse) for i in range(4))
        return ClosedLoop(segs,Winding.CW if reverse else Winding.CCW,(0,0,1),
                          plane or ReferencePlane((0,0,0),(0,0,1),(1,0,0)))

    def test_structural_and_assessed_closure_are_distinct(self):
        loop=self.square()
        self.assertEqual(loop.closure,"connected")
        self.assertEqual(loop.assess_closure(0).assessed_closure,"coincident_within_tolerance")
        p=[SharedPoint((0,0,0)),SharedPoint((1,0,0)),SharedPoint((1,1,0)),SharedPoint((0,1,0))]
        detached=SharedPoint((1,0,0))
        broken=ClosedLoop((LineSegment(p[0],p[1]),LineSegment(detached,p[2]),
                           LineSegment(p[2],p[3]),LineSegment(p[3],p[0])),
                          Winding.CCW,(0,0,1),ReferencePlane((0,0,0),(0,0,1),(1,0,0)))
        self.assertEqual(broken.closure,"not_connected")
        self.assertEqual(broken.assess_closure(0).assessed_closure,"coincident_within_tolerance")

    def test_gap_assessment_and_reverse_winding(self):
        p=[SharedPoint((0,0,0)),SharedPoint((1,0,0)),SharedPoint((1,1,0)),SharedPoint((0,1,0))]
        gap=SharedPoint((1.01,0,0))
        loop=ClosedLoop((LineSegment(p[0],p[1]),LineSegment(gap,p[2]),
                         LineSegment(p[2],p[3]),LineSegment(p[3],p[0])),
                        Winding.CCW,(0,0,1))
        self.assertEqual(loop.assess_closure(.001).assessed_closure,"not_coincident_within_tolerance")
        rev=self.square(reverse=True)
        self.assertEqual(point_in_loop(rev,(.5,.5,0)).relation,"inside")

    def test_point_containment_inside_outside_and_boundary(self):
        loop=self.square()
        self.assertEqual(point_in_loop(loop,(.5,.5,0)).relation,"inside")
        self.assertEqual(point_in_loop(loop,(1.5,.5,0)).relation,"outside")
        self.assertEqual(point_in_loop(loop,(0,.5,0)).relation,"boundary")

    def test_loop_containment_requires_same_plane(self):
        outer=self.square()
        plane=ReferencePlane((0,0,.01),(0,0,1),(1,0,0))
        inner=self.square(.2,.2,.2,plane=plane)
        result=loop_contains_loop(outer,inner,1e-5)
        self.assertEqual(result.relation,"unresolved")
        self.assertIn("same reference plane",result.reason)

    def test_inner_loop_containment(self):
        self.assertEqual(loop_contains_loop(self.square(),self.square(.2,.2,.2)).relation,"inside")
        self.assertEqual(loop_contains_loop(self.square(),self.square(2,2,.2)).relation,"outside")

    def test_exact_line_and_loop_distance(self):
        a=LineSegment(SharedPoint((0,0,0)),SharedPoint((1,0,0)))
        b=LineSegment(SharedPoint((0,0,.25)),SharedPoint((1,0,.25)))
        self.assertAlmostEqual(line_line_min_distance(a,b).minimum_distance_m,.25)
        self.assertEqual(loop_min_distance(self.square(),self.square(2,0)).status,"exact")

    def test_spatial_loop_does_not_require_reference_plane(self):
        planar=self.square()
        spatial=ClosedLoop(planar.segments,Winding.CCW,(0,0,1),None)
        self.assertIsNone(spatial.reference_plane)
        self.assertEqual(point_in_loop(spatial,(.5,.5,0)).relation,"unresolved")


class CircularArcTests(unittest.TestCase):
    @staticmethod
    def arc(centre=(0,0,0), radius=1.0, start=0.0, end=math.pi/2, plane=None):
        plane=plane or ReferencePlane((0,0,0),(0,0,1),(1,0,0))
        def point(angle):
            return tuple(centre[i]+radius*(plane.u_axis[i]*math.cos(angle)+
                plane.v_axis[i]*math.sin(angle)) for i in range(3))
        return CircularArc(centre,radius,plane,SharedPoint(point(start)),
                           SharedPoint(point(end)),Interval(start,end))

    def test_parameter_domain_is_intrinsic_and_validated(self):
        arc=self.arc(start=.2,end=1.2)
        self.assertEqual(arc.parameter_domain,Interval(.2,1.2))
        with self.assertRaises(ValueError):
            Interval(1,1)

    def test_analytic_arc_endpoints_are_checked(self):
        with self.assertRaises(ValueError):
            CircularArc((0,0,0),1,ReferencePlane((0,0,0),(0,0,1),(1,0,0)),
                        SharedPoint((2,0,0)),SharedPoint((0,1,0)),Interval(0,math.pi/2))

    def test_point_to_arc_projection(self):
        result=point_arc_min_distance((2,0,0),self.arc())
        self.assertEqual(result.status,"exact")
        self.assertAlmostEqual(result.minimum_distance_m,1.0)

    def test_coplanar_arc_intersection_is_zero(self):
        result=circular_arc_min_distance(self.arc(),
            self.arc((1,0,0),1,math.pi/2,math.pi))
        self.assertEqual(result.status,"exact")
        self.assertAlmostEqual(result.minimum_distance_m,0.0)

    def test_line_of_centres_interior_candidate(self):
        result=circular_arc_min_distance(
            self.arc(start=-.2,end=.2),
            self.arc((3,0,0),1,math.pi-.2,math.pi+.2))
        self.assertEqual(result.status,"exact")
        self.assertAlmostEqual(result.minimum_distance_m,1.0)

    def test_non_coplanar_arcs_are_unresolved(self):
        tilted=ReferencePlane((0,0,0),(0,1,0),(1,0,0))
        result=circular_arc_min_distance(self.arc(),self.arc(plane=tilted))
        self.assertEqual(result.status,"unresolved")

    def test_composite_distance_propagates_unsupported_pairs(self):
        line=LineSegment(SharedPoint((0,0,0)),SharedPoint((1,0,0)))
        arc=self.arc()
        a=ClosedLoop((line,line,line),Winding.CCW,(0,0,1))
        b=ClosedLoop((arc,arc,arc),Winding.CCW,(0,0,1))
        result=loop_min_distance(a,b)
        self.assertEqual(result.status,"unresolved")
        self.assertEqual(result.method,"partial_candidate_upper_bound")



class ComposabilityContractTests(unittest.TestCase):
    def test_parametric_curve_exposes_uniform_intrinsic_domain(self):
        from model import ParametricCurve3D, ParameterisedGeometry
        curve = ParametricCurve3D(
            lambda t: ((t, 0.0, 0.0), (1.0, 0.0, 0.0)),
            domain=(-2.0, 3.0), description="test_curve")
        self.assertIsInstance(curve, ParameterisedGeometry)
        self.assertEqual(curve.parameter_domain, Interval(-2.0, 3.0))
        self.assertEqual(curve.coordinate_frame, "driver_local")
        self.assertEqual(composability_gaps(curve), ("geometry_id",))

    def test_known_frame_geometry_satisfies_frame_protocol_not_full_composition(self):
        from model import CoordinateFramed, TargetSurface, ParametricSurface3D
        target = TargetSurface.flat()
        driver_surface = ParametricSurface3D(
            lambda u, v: ((u, v, 0.0), (1, 0, 0), (0, 1, 0)),
            description="driver_seating_surface")
        self.assertIsInstance(target, CoordinateFramed)
        self.assertIsInstance(driver_surface, CoordinateFramed)
        self.assertEqual(target.coordinate_frame, "baffle_local")
        self.assertEqual(driver_surface.coordinate_frame, "driver_local")
        self.assertEqual(composability_gaps(target), ("geometry_id",))
        self.assertEqual(composability_gaps(driver_surface), ("geometry_id",))

    def test_topology_without_declared_frame_or_stable_id_is_reported_as_gap(self):
        from model import LineSegment, SharedPoint, composability_gaps
        segment = LineSegment(SharedPoint((0, 0, 0)), SharedPoint((1, 0, 0)))
        self.assertEqual(
            composability_gaps(segment),
            ("coordinate_frame", "geometry_id"))

    def test_parameter_domain_is_checked_independently_of_other_gaps(self):
        from model import ParametricCurve3D, composability_gaps
        curve = ParametricCurve3D(
            lambda t: ((t, 0, 0), (1, 0, 0)), description="curve")
        self.assertNotIn("parameter_domain", composability_gaps(curve))

    def test_composable_protocol_requires_explicit_stable_identifier(self):
        from model import ComposableGeometry

        class IdentifiedGeometry:
            coordinate_frame = "baffle_local"
            geometry_id = "geometry-001"

        self.assertIsInstance(IdentifiedGeometry(), ComposableGeometry)

    def test_known_gaps_are_explicit_and_unique(self):
        from model import KNOWN_GAPS
        self.assertEqual(len(KNOWN_GAPS), len(set(KNOWN_GAPS)))
        self.assertIn("stable_geometry_identifiers", KNOWN_GAPS)
        self.assertIn("explicit_coordinate_frame_identity_for_all_geometry",
                      KNOWN_GAPS)


if __name__ == "__main__":
    unittest.main()
