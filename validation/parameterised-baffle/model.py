"""Dependency-free descriptive model for parameterised open-baffle geometry.

Target surfaces are regular parametric 2-manifolds S(u, v), not restricted to
height fields. A surface evaluator supplies position and both parameter
tangents. Driver orientations are expressed in the local surface frame.
This layer does not generate CAD, meshes, acoustic source surfaces, or BEM.
Lengths are SI metres; transforms are right-handed homogeneous transforms.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from math import isfinite, sqrt
from typing import Callable, TypeAlias

Vector3: TypeAlias = tuple[float, float, float]
Matrix4: TypeAlias = tuple[tuple[float, float, float, float], ...]
SurfaceEvaluation: TypeAlias = tuple[Vector3, Vector3, Vector3]
SurfaceEvaluator: TypeAlias = Callable[[float, float], SurfaceEvaluation]


def _finite(values: tuple[float, ...], name: str) -> None:
    if not all(isfinite(v) for v in values):
        raise ValueError(f"{name} must contain only finite values")


def _normalise(v: Vector3, name: str) -> Vector3:
    _finite(v, name)
    length = sqrt(sum(x * x for x in v))
    if length <= 1e-12:
        raise ValueError(f"{name} must be non-zero")
    return tuple(x / length for x in v)  # type: ignore[return-value]


def _dot(a: Vector3, b: Vector3) -> float:
    return sum(x * y for x, y in zip(a, b))


def _cross(a: Vector3, b: Vector3) -> Vector3:
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def _add_scaled(a: Vector3, b: Vector3, scale: float) -> Vector3:
    return tuple(a[i] + scale*b[i] for i in range(3))  # type: ignore[return-value]


def validate_rigid_transform(m: Matrix4, name: str = "transform") -> None:
    if len(m) != 4 or any(len(row) != 4 for row in m):
        raise ValueError(f"{name} must be a 4x4 matrix")
    _finite(tuple(x for row in m for x in row), name)
    if any(abs(m[3][i]-v) > 1e-9
           for i, v in enumerate((0.0, 0.0, 0.0, 1.0))):
        raise ValueError(f"{name} must have homogeneous final row (0, 0, 0, 1)")
    axes = tuple(tuple(m[r][c] for r in range(3)) for c in range(3))
    if any(abs(_dot(axes[i], axes[j])-(1.0 if i == j else 0.0)) > 1e-7
           for i in range(3) for j in range(3)):
        raise ValueError(f"{name} rotation must be orthonormal")
    if _dot(_cross(axes[0], axes[1]), axes[2]) < 1.0-1e-7:
        raise ValueError(f"{name} rotation must be right-handed")


IDENTITY_4: Matrix4 = (
    (1.0, 0.0, 0.0, 0.0),
    (0.0, 1.0, 0.0, 0.0),
    (0.0, 0.0, 1.0, 0.0),
    (0.0, 0.0, 0.0, 1.0),
)


def transform_point(m: Matrix4, point: Vector3) -> Vector3:
    """Transform a baffle-local point into world coordinates."""
    validate_rigid_transform(m)
    _finite(point, "point")
    return tuple(sum(m[r][c]*point[c] for c in range(3))+m[r][3]
                 for r in range(3))  # type: ignore[return-value]


def transform_direction(m: Matrix4, direction: Vector3) -> Vector3:
    """Transform a direction; translation has no effect."""
    validate_rigid_transform(m)
    d = _normalise(direction, "direction")
    return _normalise(tuple(sum(m[r][c]*d[c] for c in range(3))
                            for r in range(3)), "transformed direction")

def compose_rigid_transforms(parent_from_intermediate: Matrix4,
                             intermediate_from_local: Matrix4) -> Matrix4:
    """Compose transforms: parent_from_intermediate * intermediate_from_local."""
    validate_rigid_transform(parent_from_intermediate, "parent transform")
    validate_rigid_transform(intermediate_from_local, "local transform")
    return tuple(tuple(
        sum(parent_from_intermediate[r][k] * intermediate_from_local[k][c]
            for k in range(4))
        for c in range(4)) for r in range(4))  # type: ignore[return-value]


def _surface_frame_transform(frame: "SurfaceFrame",
                             offset_m: float) -> Matrix4:
    """Map surface-frame coordinates into baffle-local coordinates."""
    origin = _add_scaled(frame.point, frame.normal, offset_m)
    return (
        (frame.tangent_u[0], frame.tangent_v[0], frame.normal[0], origin[0]),
        (frame.tangent_u[1], frame.tangent_v[1], frame.normal[1], origin[1]),
        (frame.tangent_u[2], frame.tangent_v[2], frame.normal[2], origin[2]),
        (0.0, 0.0, 0.0, 1.0),
    )


@dataclass(frozen=True)
class SurfaceFrame:
    """Right-handed orthonormal frame at one parameter-space location."""

    point: Vector3
    tangent_u: Vector3
    tangent_v: Vector3
    normal: Vector3

    def direction_to_surface(self, components: Vector3) -> Vector3:
        """Map (u-tangent, v-tangent, normal) components into baffle space."""
        _finite(components, "surface-frame direction")
        return _normalise(tuple(
            components[0]*self.tangent_u[i]
            + components[1]*self.tangent_v[i]
            + components[2]*self.normal[i]
            for i in range(3)), "surface-frame direction")


@dataclass(frozen=True)
class TargetSurface:
    """A regular parametric surface S(u,v) in baffle-local coordinates.

    The evaluator returns (position, partial derivative dS/du, partial
    derivative dS/dv), all in metres. Any differentiable surface patch can be
    supplied; it need not be representable as z=f(x,y). The evaluator is an
    executable model object, not yet a portable/serialised surface schema.
    """

    evaluator: SurfaceEvaluator
    description: str = "user_defined_parametric_surface"

    def __post_init__(self) -> None:
        if not callable(self.evaluator):
            raise ValueError("surface evaluator must be callable")
        if not self.description.strip():
            raise ValueError("surface description must be non-empty")

    @classmethod
    def flat(cls) -> "TargetSurface":
        """Convenience plane S(u,v)=(u,v,0); not the default constraint."""
        def evaluate(u: float, v: float) -> SurfaceEvaluation:
            return (u, v, 0.0), (1.0, 0.0, 0.0), (0.0, 1.0, 0.0)
        return cls(evaluate, "flat_xy_plane")

    def frame_at(self, u: float, v: float) -> SurfaceFrame:
        _finite((u, v), "surface parameters")
        point, derivative_u, derivative_v = self.evaluator(u, v)
        _finite(point, "surface point")
        _finite(derivative_u, "surface derivative_u")
        _finite(derivative_v, "surface derivative_v")
        tangent_u = _normalise(derivative_u, "surface derivative_u")
        normal = _normalise(_cross(derivative_u, derivative_v),
                            "surface normal (degenerate parameterisation)")
        tangent_v = _normalise(_cross(normal, tangent_u), "surface tangent_v")
        return SurfaceFrame(point, tangent_u, tangent_v, normal)

    def point_and_normal(self, u: float, v: float) -> tuple[Vector3, Vector3]:
        """Return the surface point and its oriented unit normal."""
        frame = self.frame_at(u, v)
        return frame.point, frame.normal


@dataclass(frozen=True)
class Panel:
    """Descriptive planar panel; transform maps panel-local to baffle-local."""

    panel_id: str
    panel_to_baffle: Matrix4
    half_extents_m: tuple[float, float] | None = None

    def __post_init__(self) -> None:
        if not self.panel_id.strip():
            raise ValueError("panel_id must be non-empty")
        validate_rigid_transform(self.panel_to_baffle, "panel_to_baffle")
        if self.half_extents_m is not None:
            if len(self.half_extents_m) != 2:
                raise ValueError("panel half-extents must contain two values")
            _finite(self.half_extents_m, "panel half-extents")
            if any(v <= 0 for v in self.half_extents_m):
                raise ValueError("panel half-extents must be positive")


@dataclass(frozen=True)
class BaffleRealisation:
    """Construction representation, independent of the target surface."""

    kind: str = "continuous"
    thickness_m: float | None = None
    panels: tuple[Panel, ...] = ()
    joins_and_gaps_status: str = "unspecified"

    def __post_init__(self) -> None:
        if self.kind not in {"continuous", "faceted"}:
            raise ValueError("kind must be continuous or faceted")
        if self.thickness_m is not None:
            _finite((self.thickness_m,), "thickness_m")
            if self.thickness_m <= 0:
                raise ValueError("thickness_m must be positive")
        if self.kind == "continuous" and self.panels:
            raise ValueError("continuous realisation cannot declare facet panels")
        if self.kind == "faceted" and not self.panels:
            raise ValueError("faceted realisation requires panels")


@dataclass(frozen=True)
class SourceReference:
    """Pointer to a separately characterised acoustic source model."""

    model: str = "unresolved"
    geometry_reference: str | None = None
    status: str = "unresolved"

    def __post_init__(self) -> None:
        if not self.model.strip():
            raise ValueError("source model reference must be non-empty")
        if self.status not in {"unresolved", "provisional", "measured", "validated"}:
            raise ValueError("unsupported source status")


@dataclass(frozen=True)
class GeometryEvidence:
    """Provenance-bearing reference to geometry not necessarily modelled yet."""

    reference: str | None = None
    status: str = "unresolved"
    note: str | None = None

    def __post_init__(self) -> None:
        if self.status not in {"unresolved", "provisional", "measured", "validated"}:
            raise ValueError("unsupported geometry evidence status")
        if self.reference is not None and not self.reference.strip():
            raise ValueError("geometry reference must be non-empty when supplied")


@dataclass(frozen=True)
class ParametricCurve3D:
    """A curve in driver-local datum coordinates, parameterised over [start,end].

    The evaluator returns (position, derivative) in metres. Multiple curves
    can describe disconnected loops or separate portions of an interface.
    """
    evaluator: Callable[[float], tuple[Vector3, Vector3]]
    domain: tuple[float, float] = (0.0, 1.0)
    description: str = "driver_local_parametric_curve"

    def __post_init__(self) -> None:
        if not callable(self.evaluator) or len(self.domain) != 2:
            raise ValueError("curve requires an evaluator and two-value domain")
        _finite(self.domain, "curve domain")
        if self.domain[1] <= self.domain[0] or not self.description.strip():
            raise ValueError("curve domain and description must be valid")

    def evaluate(self, parameter: float) -> tuple[Vector3, Vector3]:
        _finite((parameter,), "curve parameter")
        if not self.domain[0] <= parameter <= self.domain[1]:
            raise ValueError("curve parameter is outside its domain")
        point, derivative = self.evaluator(parameter)
        _finite(point, "curve point")
        _finite(derivative, "curve derivative")
        return point, derivative


@dataclass(frozen=True)
class ParametricSurface3D:
    """A surface in driver-local datum coordinates, parameterised over a patch."""
    evaluator: SurfaceEvaluator
    u_domain: tuple[float, float] = (0.0, 1.0)
    v_domain: tuple[float, float] = (0.0, 1.0)
    description: str = "driver_local_parametric_surface"

    def __post_init__(self) -> None:
        if not callable(self.evaluator):
            raise ValueError("surface evaluator must be callable")
        for domain, name in ((self.u_domain, "u"), (self.v_domain, "v")):
            if len(domain) != 2:
                raise ValueError(f"{name} domain must contain two values")
            _finite(domain, f"{name} domain")
            if domain[1] <= domain[0]:
                raise ValueError(f"{name} domain must be increasing")
        if not self.description.strip():
            raise ValueError("surface description must be non-empty")

    def evaluate(self, u: float, v: float) -> SurfaceEvaluation:
        _finite((u, v), "surface parameters")
        if not (self.u_domain[0] <= u <= self.u_domain[1]
                and self.v_domain[0] <= v <= self.v_domain[1]):
            raise ValueError("surface parameters are outside their domains")
        point, du, dv = self.evaluator(u, v)
        _finite(point, "surface point")
        _finite(du, "surface derivative_u")
        _finite(dv, "surface derivative_v")
        # Reject singular patches at the evaluated location, not at declaration.
        _normalise(_cross(du, dv), "surface normal (degenerate parameterisation)")
        return point, du, dv


@dataclass(frozen=True)
class PointPattern3D:
    """Explicit point locations such as fastener centres in driver-local space."""
    points: tuple[Vector3, ...] = ()
    description: str = "driver_local_point_pattern"

    def __post_init__(self) -> None:
        if not self.description.strip():
            raise ValueError("point-pattern description must be non-empty")
        for point in self.points:
            if len(point) != 3:
                raise ValueError("each pattern point must have three coordinates")
            _finite(point, "pattern point")


@dataclass(frozen=True)
class ProximityAssessment:
    """Sampled geometric proximity, not a topological intersection proof."""
    minimum_distance_m: float
    tolerance_m: float
    relation: str
    sample_count_a: int
    sample_count_b: int

    def __post_init__(self) -> None:
        _finite((self.minimum_distance_m, self.tolerance_m), "proximity distances")
        if self.minimum_distance_m < 0 or self.tolerance_m < 0:
            raise ValueError("distances and tolerance must be non-negative")
        if self.relation not in {"within_tolerance", "separated"}:
            raise ValueError("unsupported proximity relation")
        if self.sample_count_a < 1 or self.sample_count_b < 1:
            raise ValueError("sample counts must be positive")


def _distance(a: Vector3, b: Vector3) -> float:
    return sqrt(sum((a[i] - b[i]) ** 2 for i in range(3)))


def _sample_curve(curve: ParametricCurve3D, count: int) -> tuple[Vector3, ...]:
    if count < 2:
        raise ValueError("curve sample count must be at least two")
    start, end = curve.domain
    return tuple(curve.evaluate(start + (end-start)*i/(count-1))[0]
                 for i in range(count))


def _sample_surface(surface: ParametricSurface3D,
                    count_u: int, count_v: int) -> tuple[Vector3, ...]:
    if count_u < 2 or count_v < 2:
        raise ValueError("surface sample counts must each be at least two")
    u0, u1 = surface.u_domain
    v0, v1 = surface.v_domain
    return tuple(surface.evaluate(
        u0 + (u1-u0)*i/(count_u-1),
        v0 + (v1-v0)*j/(count_v-1))[0]
        for i in range(count_u) for j in range(count_v))


def assess_curve_curve_proximity(curve_a: ParametricCurve3D,
                                 curve_b: ParametricCurve3D,
                                 tolerance_m: float,
                                 samples: int = 101) -> ProximityAssessment:
    """Estimate separation by uniform parameter sampling of both curves."""
    _finite((tolerance_m,), "tolerance_m")
    if tolerance_m < 0:
        raise ValueError("tolerance_m must be non-negative")
    a, b = _sample_curve(curve_a, samples), _sample_curve(curve_b, samples)
    minimum = min(_distance(p, q) for p in a for q in b)
    return ProximityAssessment(minimum, tolerance_m,
        "within_tolerance" if minimum <= tolerance_m else "separated",
        len(a), len(b))


def assess_curve_surface_proximity(curve: ParametricCurve3D,
                                   surface: ParametricSurface3D,
                                   tolerance_m: float,
                                   curve_samples: int = 101,
                                   surface_samples_u: int = 41,
                                   surface_samples_v: int = 41) -> ProximityAssessment:
    """Estimate curve-to-surface separation in their shared datum frame."""
    _finite((tolerance_m,), "tolerance_m")
    if tolerance_m < 0:
        raise ValueError("tolerance_m must be non-negative")
    a = _sample_curve(curve, curve_samples)
    b = _sample_surface(surface, surface_samples_u, surface_samples_v)
    minimum = min(_distance(p, q) for p in a for q in b)
    return ProximityAssessment(minimum, tolerance_m,
        "within_tolerance" if minimum <= tolerance_m else "separated",
        len(a), len(b))


def assess_point_surface_proximity(point: Vector3,
                                   surface: ParametricSurface3D,
                                   tolerance_m: float,
                                   samples_u: int = 41,
                                   samples_v: int = 41) -> ProximityAssessment:
    """Estimate point-to-surface separation using a parameter-grid sample."""
    _finite(point, "point")
    _finite((tolerance_m,), "tolerance_m")
    if tolerance_m < 0:
        raise ValueError("tolerance_m must be non-negative")
    b = _sample_surface(surface, samples_u, samples_v)
    minimum = min(_distance(point, q) for q in b)
    return ProximityAssessment(minimum, tolerance_m,
        "within_tolerance" if minimum <= tolerance_m else "separated",
        1, len(b))


@dataclass(frozen=True)
class MountingInterface:
    """Mechanical interface between a driver and the baffle.

    These references distinguish the seating datum, baffle cut-out, fastener
    pattern, and sealing boundary. They are not assumed to be coincident, and
    unresolved references do not imply nominal dimensions or geometry.
    """

    interface_type: str = "unresolved"
    seating_surface: GeometryEvidence = field(default_factory=GeometryEvidence)
    baffle_cutout: GeometryEvidence = field(default_factory=GeometryEvidence)
    fastener_pattern: GeometryEvidence = field(default_factory=GeometryEvidence)
    sealing_boundary: GeometryEvidence = field(default_factory=GeometryEvidence)
    clearance: GeometryEvidence = field(default_factory=GeometryEvidence)
    # Explicit shape definitions are independent of their evidence records.
    # All coordinates are in the driver-local mechanical datum frame.
    seating_surface_geometry: ParametricSurface3D | None = None
    baffle_cutout_boundaries: tuple[ParametricCurve3D, ...] = ()
    fastener_pattern_geometry: PointPattern3D | None = None
    sealing_boundaries: tuple[ParametricCurve3D, ...] = ()
    clearance_envelope: ParametricSurface3D | None = None
    status: str = "unresolved"

    def __post_init__(self) -> None:
        if not self.interface_type.strip():
            raise ValueError("interface_type must be non-empty")
        if self.status not in {"unresolved", "provisional", "measured", "validated"}:
            raise ValueError("unsupported mounting-interface status")


@dataclass(frozen=True)
class RadiatingSurface:
    """Acoustic radiator geometry/reference, distinct from mounting geometry.

    The geometry reference may identify a measured or published surface model.
    The reference point and axis are in the driver's own mechanical datum
    frame, not implicitly the baffle surface frame. No cone/piston shape,
    effective radiating area, or acoustic-centre location is inferred.
    """

    radiator_type: str = "unresolved"
    geometry: GeometryEvidence = field(default_factory=GeometryEvidence)
    reference_point_driver: Vector3 | None = None
    reference_axis_driver: Vector3 | None = None
    status: str = "unresolved"

    def __post_init__(self) -> None:
        if not self.radiator_type.strip():
            raise ValueError("radiator_type must be non-empty")
        if self.reference_point_driver is not None:
            _finite(self.reference_point_driver, "radiator reference point")
        if self.reference_axis_driver is not None:
            object.__setattr__(self, "reference_axis_driver",
                               _normalise(self.reference_axis_driver,
                                          "radiator reference axis"))
        if self.status not in {"unresolved", "provisional", "measured", "validated"}:
            raise ValueError("unsupported radiating-surface status")


@dataclass(frozen=True)
class DriverMount:
    """Driver location and axes expressed relative to its local surface frame.

    u/v locate the mount in the target surface parameter domain. The three
    components of each axis are (local u-tangent, local v-tangent, normal).
    Thus the default mounting and acoustic axes follow the local normal, while
    either can be independently tilted at every point on an arbitrary curve.
    """

    driver_id: str
    u: float
    v: float
    surface_offset_m: float = 0.0
    mounting_axis_surface: Vector3 = (0.0, 0.0, 1.0)
    acoustic_axis_surface: Vector3 = (0.0, 0.0, 1.0)
    source: SourceReference = field(default_factory=SourceReference)
    mounting_interface: MountingInterface = field(default_factory=MountingInterface)
    radiating_surface: RadiatingSurface = field(default_factory=RadiatingSurface)
    # Maps the driver mechanical datum frame into the local surface frame.
    # None means roll/orientation about the named axes is not yet established.
    driver_datum_to_surface: Matrix4 | None = None

    def __post_init__(self) -> None:
        if not self.driver_id.strip():
            raise ValueError("driver_id must be non-empty")
        _finite((self.u, self.v, self.surface_offset_m), "driver surface parameters")
        object.__setattr__(self, "mounting_axis_surface",
                           _normalise(self.mounting_axis_surface, "mounting axis"))
        object.__setattr__(self, "acoustic_axis_surface",
                           _normalise(self.acoustic_axis_surface, "acoustic axis"))
        if self.driver_datum_to_surface is not None:
            validate_rigid_transform(self.driver_datum_to_surface,
                                     "driver_datum_to_surface")

    def position_on(self, surface: TargetSurface) -> Vector3:
        frame = surface.frame_at(self.u, self.v)
        return _add_scaled(frame.point, frame.normal, self.surface_offset_m)

    def mounting_axis_baffle(self, surface: TargetSurface) -> Vector3:
        return surface.frame_at(self.u, self.v).direction_to_surface(
            self.mounting_axis_surface)

    def acoustic_axis_baffle(self, surface: TargetSurface) -> Vector3:
        return surface.frame_at(self.u, self.v).direction_to_surface(
            self.acoustic_axis_surface)

    def datum_transform_baffle(self, surface: TargetSurface) -> Matrix4:
        """Map driver-local datum coordinates into baffle-local coordinates.

        The explicit driver datum transform is composed with the local surface
        frame and mount offset. No roll is inferred from mounting/acoustic axes.
        """
        if self.driver_datum_to_surface is None:
            raise ValueError(
                f"driver datum transform is unresolved for {self.driver_id}")
        surface_from_datum = self.driver_datum_to_surface
        baffle_from_surface = _surface_frame_transform(
            surface.frame_at(self.u, self.v), self.surface_offset_m)
        return compose_rigid_transforms(baffle_from_surface,
                                        surface_from_datum)


@dataclass(frozen=True)
class BaffleGeometry:
    """Target, physical realisation, driver mounts, and world placement."""

    target_surface: TargetSurface = field(default_factory=TargetSurface.flat)
    realisation: BaffleRealisation = field(default_factory=BaffleRealisation)
    drivers: tuple[DriverMount, ...] = ()
    world_from_baffle: Matrix4 = IDENTITY_4

    def __post_init__(self) -> None:
        validate_rigid_transform(self.world_from_baffle, "world_from_baffle")
        ids = [d.driver_id for d in self.drivers]
        if len(ids) != len(set(ids)):
            raise ValueError("driver identifiers must be unique")

    def _driver(self, driver_id: str) -> DriverMount:
        matches = [d for d in self.drivers if d.driver_id == driver_id]
        if len(matches) != 1:
            raise KeyError(driver_id)
        return matches[0]

    def driver_position_baffle(self, driver_id: str) -> Vector3:
        return self._driver(driver_id).position_on(self.target_surface)

    def driver_position_world(self, driver_id: str) -> Vector3:
        return transform_point(self.world_from_baffle,
                               self.driver_position_baffle(driver_id))

    def driver_mounting_axis_world(self, driver_id: str) -> Vector3:
        return transform_direction(
            self.world_from_baffle,
            self._driver(driver_id).mounting_axis_baffle(self.target_surface))

    def driver_acoustic_axis_world(self, driver_id: str) -> Vector3:
        return transform_direction(
            self.world_from_baffle,
            self._driver(driver_id).acoustic_axis_baffle(self.target_surface))

    def driver_datum_transform_baffle(self, driver_id: str) -> Matrix4:
        """Return the explicit driver-local-to-baffle transform."""
        return self._driver(driver_id).datum_transform_baffle(self.target_surface)

    def driver_local_point_baffle(self, driver_id: str,
                                  point: Vector3) -> Vector3:
        return transform_point(self.driver_datum_transform_baffle(driver_id),
                               point)

    def driver_local_direction_baffle(self, driver_id: str,
                                      direction: Vector3) -> Vector3:
        return transform_direction(self.driver_datum_transform_baffle(driver_id),
                                   direction)

    def radiator_reference_point_baffle(self, driver_id: str) -> Vector3 | None:
        radiator = self._driver(driver_id).radiating_surface
        if radiator.reference_point_driver is None:
            return None
        return self.driver_local_point_baffle(
            driver_id, radiator.reference_point_driver)

    def radiator_reference_axis_baffle(self, driver_id: str) -> Vector3 | None:
        radiator = self._driver(driver_id).radiating_surface
        if radiator.reference_axis_driver is None:
            return None
        return self.driver_local_direction_baffle(
            driver_id, radiator.reference_axis_driver)
