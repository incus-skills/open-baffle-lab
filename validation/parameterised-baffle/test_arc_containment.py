import math
import unittest

from model import CircularArc, ClosedLoop, ReferencePlane, SharedPoint, Winding
from arc_containment import point_in_loop_with_arcs


class ArcContainmentTests(unittest.TestCase):
    @staticmethod
    def circle_loop(reverse=False):
        plane = ReferencePlane((0,0,0),(0,0,1),(1,0,0))
        points = [SharedPoint((math.cos(i*math.pi/2), math.sin(i*math.pi/2), 0))
                  for i in range(4)]
        arcs = tuple(CircularArc((0,0,0),1,plane,points[i],points[(i+1)%4],
                                 __import__("model").Interval(i*math.pi/2,(i+1)*math.pi/2))
                     for i in range(4))
        if reverse:
            arcs = tuple(reversed(arcs))
        return ClosedLoop(arcs, Winding.CW if reverse else Winding.CCW,
                          (0,0,1), plane)

    def test_inside_outside_and_boundary_for_four_arc_circle(self):
        loop = self.circle_loop()
        self.assertEqual(point_in_loop_with_arcs(loop,(0,0,0)).relation,"inside")
        self.assertEqual(point_in_loop_with_arcs(loop,(2,0,0)).relation,"outside")
        self.assertEqual(point_in_loop_with_arcs(loop,(1,0,0)).relation,"boundary")

    def test_reversed_arc_edges_and_clockwise_loop(self):
        loop = self.circle_loop(reverse=True)
        self.assertEqual(point_in_loop_with_arcs(loop,(0,0,0)).relation,"inside")
        self.assertEqual(point_in_loop_with_arcs(loop,(2,0,0)).relation,"outside")

    def test_line_and_arc_composite(self):
        plane = ReferencePlane((0,0,0),(0,0,1),(1,0,0))
        right=SharedPoint((1,0,0)); left=SharedPoint((-1,0,0))
        bottom=SharedPoint((0,-1,0))
        arc=CircularArc((0,0,0),1,plane,right,left,
                        __import__("model").Interval(0,math.pi))
        loop=ClosedLoop((
            arc,
            __import__("model").LineSegment(left,bottom),
            __import__("model").LineSegment(bottom,right),
        ),Winding.CCW,(0,0,1),plane)
        self.assertEqual(point_in_loop_with_arcs(loop,(0,.25,0)).relation,"inside")
        self.assertEqual(point_in_loop_with_arcs(loop,(0,-1.5,0)).relation,"outside")

    def test_off_plane_point_is_unresolved(self):
        self.assertEqual(point_in_loop_with_arcs(self.circle_loop(),(0,0,.1)).relation,
                         "unresolved")


if __name__ == "__main__":
    unittest.main()
