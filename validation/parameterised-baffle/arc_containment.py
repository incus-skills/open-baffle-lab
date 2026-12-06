"""Arc-aware planar containment extension for the parameterised baffle model.

The core model remains dependency-free. This module adds planar winding
assessment for line/arc loops without changing the generic curve contract.
Circular-arc winding contributions are evaluated by adaptive quadrature of
the signed angular derivative; boundary proximity uses analytic point-to-arc
distance. Results are numerical assessments, not CAD-kernel topology proofs.
"""
from __future__ import annotations

from math import atan2, hypot, pi

from model import (
    CircularArc, ContainmentAssessment, LineSegment, ReferencePlane,
    Winding, _distance, _finite, _point_segment_distance, _point_arc_distance,
)


def _adaptive_simpson(function, start, end, tolerance=1e-11, depth=18):
    """Integrate a smooth scalar function over a finite interval."""
    middle = (start + end) / 2.0
    fa, fm, fb = function(start), function(middle), function(end)
    whole = (end-start) * (fa + 4.0*fm + fb) / 6.0

    def refine(a, b, f_a, f_m, f_b, estimate, tol, remaining):
        m = (a+b)/2.0
        lm, rm = (a+m)/2.0, (m+b)/2.0
        f_lm, f_rm = function(lm), function(rm)
        left = (m-a)*(f_a+4.0*f_lm+f_m)/6.0
        right = (b-m)*(f_m+4.0*f_rm+f_b)/6.0
        delta = left+right-estimate
        if remaining <= 0 or abs(delta) <= 15.0*tol:
            return left+right+delta/15.0
        return (refine(a,m,f_a,f_lm,f_m,left,tol/2.0,remaining-1)
                + refine(m,b,f_m,f_rm,f_b,right,tol/2.0,remaining-1))

    return refine(start,end,fa,fm,fb,whole,tolerance,depth)


def _arc_in_plane(arc, plane, tolerance):
    if (abs(abs(sum(a*b for a,b in zip(arc.plane.normal,plane.normal)))-1.0)>1e-7
            or abs(plane.coordinates(arc.centre)[2])>tolerance
            or abs(plane.coordinates(arc.plane.origin)[2])>tolerance
            or abs(abs(sum(a*b for a,b in zip(arc.plane.u_axis,plane.u_axis)))-1.0)>1e-7):
        return False
    return True


def _arc_angle_change(arc, plane, point, reverse):
    x0, y0, _ = plane.coordinates(arc.centre)
    ux, uy, _ = plane.coordinates(tuple(arc.plane.origin[i]+arc.plane.u_axis[i] for i in range(3)))
    vx, vy, _ = plane.coordinates(tuple(arc.plane.origin[i]+arc.plane.v_axis[i] for i in range(3)))
    ux, uy = ux-plane.coordinates(arc.plane.origin)[0], uy-plane.coordinates(arc.plane.origin)[1]
    vx, vy = vx-plane.coordinates(arc.plane.origin)[0], vy-plane.coordinates(arc.plane.origin)[1]
    # Express the arc basis in the loop plane. Its orientation may be opposite.
    px, py, _ = plane.coordinates(point)
    start, end = arc.parameter_domain.start, arc.parameter_domain.end
    if reverse:
        start, end = end, start

    def integrand(t):
        c, s = __import__("math").cos(t), __import__("math").sin(t)
        dx = arc.radius_m*(-ux*s+vx*c)
        dy = arc.radius_m*(-uy*s+vy*c)
        rx = x0+arc.radius_m*(ux*c+vx*s)-px
        ry = y0+arc.radius_m*(uy*c+vy*s)-py
        denominator = rx*rx+ry*ry
        return (rx*dy-ry*dx)/denominator

    return _adaptive_simpson(integrand, start, end)


def _arc_signed_area_twice(arc, plane, reverse):
    x0, y0, _ = plane.coordinates(arc.centre)
    ox, oy, _ = plane.coordinates(arc.plane.origin)
    ux0, uy0, _ = plane.coordinates(tuple(arc.plane.origin[i]+arc.plane.u_axis[i] for i in range(3)))
    vx0, vy0, _ = plane.coordinates(tuple(arc.plane.origin[i]+arc.plane.v_axis[i] for i in range(3)))
    ux, uy, vx, vy = ux0-ox, uy0-oy, vx0-ox, vy0-oy
    start, end = arc.parameter_domain.start, arc.parameter_domain.end
    if reverse:
        start, end = end, start
    def integrand(t):
        from math import cos, sin
        x=x0+arc.radius_m*(ux*cos(t)+vx*sin(t))
        y=y0+arc.radius_m*(uy*cos(t)+vy*sin(t))
        dx=arc.radius_m*(-ux*sin(t)+vx*cos(t))
        dy=arc.radius_m*(-uy*sin(t)+vy*cos(t))
        return x*dy-y*dx
    return _adaptive_simpson(integrand,start,end)


def point_in_loop_with_arcs(loop, point, plane_tolerance_m=1e-8,
                            boundary_tolerance_m=1e-9):
    """Classify a point against a structurally closed planar line/arc loop.

    The winding integral for circular arcs is evaluated numerically with
    adaptive Simpson quadrature. Boundary detection uses analytic segment
    distances in the plane. Unsupported segment types and non-coplanar arcs
    remain unresolved.
    """
    _finite(point, "containment point")
    _finite((plane_tolerance_m,boundary_tolerance_m), "containment tolerances")
    if plane_tolerance_m < 0 or boundary_tolerance_m < 0:
        raise ValueError("containment tolerances must be non-negative")
    plane = loop.reference_plane
    if plane is None or loop.closure != "connected":
        return ContainmentAssessment("unresolved","arc_aware_winding",
            "planar containment requires a reference plane and structural closure")
    px, py, pz = plane.coordinates(point)
    if abs(pz)>plane_tolerance_m:
        return ContainmentAssessment("unresolved","arc_aware_winding",
                                     "query point is outside the reference plane")
    total_angle = 0.0
    area2 = 0.0
    for segment in loop.segments:
        reverse = loop._effective_reversed(segment)
        first, last = loop.traversal_endpoints(segment)
        ax, ay, az = plane.coordinates(first.point)
        bx, by, bz = plane.coordinates(last.point)
        if abs(az)>plane_tolerance_m or abs(bz)>plane_tolerance_m:
            return ContainmentAssessment("unresolved","arc_aware_winding",
                                         "loop segment is outside the reference plane")
        if isinstance(segment, LineSegment):
            dx1, dy1 = ax-px, ay-py
            dx2, dy2 = bx-px, by-py
            if _point_segment_distance(point, first.point, last.point)<=boundary_tolerance_m:
                return ContainmentAssessment("boundary","arc_aware_winding")
            total_angle += atan2(dx1*dy2-dy1*dx2, dx1*dx2+dy1*dy2)
            area2 += ax*by-ay*bx
        elif isinstance(segment, CircularArc):
            if not _arc_in_plane(segment,plane,plane_tolerance_m):
                return ContainmentAssessment("unresolved","arc_aware_winding",
                                             "arc is not in the loop reference plane")
            if _point_arc_distance(point,segment)<=boundary_tolerance_m:
                return ContainmentAssessment("boundary","arc_aware_winding")
            total_angle += _arc_angle_change(segment,plane,point,reverse)
            area2 += _arc_signed_area_twice(segment,plane,reverse)
        else:
            return ContainmentAssessment("unresolved","arc_aware_winding",
                                         "unsupported segment geometry")
    actual = Winding.CCW if area2>0 else Winding.CW if area2<0 else None
    if actual is None or actual != loop.winding:
        return ContainmentAssessment("unresolved","arc_aware_winding",
                                     "declared winding disagrees with segment order")
    winding_number = round(total_angle/(2.0*pi))
    if abs(total_angle/(2.0*pi)-winding_number)>1e-6:
        return ContainmentAssessment("unresolved","arc_aware_winding",
                                     "winding integral did not converge to an integer")
    return ContainmentAssessment("inside" if winding_number else "outside",
                                 "adaptive_arc_winding_integral")
