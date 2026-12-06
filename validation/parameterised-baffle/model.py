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

    @property
    def coordinate_frame(self) -> str | None:
        return "baffle_local"

    @property
    def geometry_id(self) -> str:
        return self.description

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

    @property
    def parameter_domain(self) -> "Interval":
        """Uniform domain interface shared with topology segments."""
        return Interval(*self.domain)

    @property
    def coordinate_frame(self) -> str | None:
        return "driver_local"

    @property
    def geometry_id(self) -> str:
        return self.description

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

    @property
    def coordinate_frame(self) -> str | None:
        return "driver_local"

    @property
    def geometry_id(self) -> str:
        return self.description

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

    @property
    def coordinate_frame(self) -> str | None:
        return "driver_local"

    @property
    def geometry_id(self) -> str:
        return self.description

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


# Runtime-checkable composition contracts. These describe what a configuration
# may rely on; they do not claim that every existing geometry object is ready
# to be placed or serialised.
from typing import Protocol, runtime_checkable


@runtime_checkable
class CoordinateFramed(Protocol):
    """Geometry whose coordinates are explicitly associated with a frame."""

    @property
    def coordinate_frame(self) -> str | None: ...


@runtime_checkable
class ParameterisedGeometry(Protocol):
    """One-dimensional geometry with an intrinsic finite parameter domain."""

    @property
    def parameter_domain(self) -> "Interval": ...


@runtime_checkable
class ComposableGeometry(CoordinateFramed, Protocol):
    """Minimum contract for geometry referenced by a configuration."""

    @property
    def geometry_id(self) -> str: ...


def composability_gaps(geometry: object) -> tuple[str, ...]:
    """Return missing composition requirements without inferring frame identity."""
    gaps = []
    frame = getattr(geometry, "coordinate_frame", None)
    if not isinstance(frame, str) or not frame.strip():
        gaps.append("coordinate_frame")
    if isinstance(geometry, (ParametricCurve3D, LineSegment, CircularArc)):
        domain = getattr(geometry, "parameter_domain", None)
        if not isinstance(domain, Interval):
            gaps.append("parameter_domain")
    geometry_id = getattr(geometry, "geometry_id", None)
    if not isinstance(geometry_id, str) or not geometry_id.strip():
        gaps.append("geometry_id")
    return tuple(gaps)


# Deliberate, executable inventory of gaps before configuration composition.
# Entries are capability boundaries, not a declaration that the model is wrong.
KNOWN_GAPS = (
    "stable_geometry_identifiers",
    "explicit_coordinate_frame_identity_for_all_geometry",
    "portable_declarative_geometry_descriptions",
    "configuration_relationship_cardinality_and_validation",
    "cross_frame_transform_resolution_for_relationships",
    "physical_realisation_to_target_correspondence",
    "world_frame_relationships_for_panels_and_independent_baffles",
)


# Specialised topology primitives extend, rather than replace, evaluator curves.
from enum import Enum


@dataclass(frozen=True, eq=False)
class SharedPoint:
    """Immutable endpoint object; identity defines structural connectivity."""
    point: Vector3
    name: str = "connection"

    def __post_init__(self):
        _finite(self.point, "shared point")
        if not self.name.strip():
            raise ValueError("shared-point name must be non-empty")


@dataclass(frozen=True, order=True)
class Interval:
    """Intrinsic closed parameter domain of a geometric segment."""
    start: float
    end: float
    def __post_init__(self):
        _finite((self.start,self.end),"parameter interval")
        if self.end <= self.start: raise ValueError("parameter interval must increase")


class Segment:
    parameter_domain: Interval
    reversed: bool


@dataclass(frozen=True)
class LineSegment(Segment):
    """Finite line edge with identity-bearing endpoint vertices."""
    start: SharedPoint
    end: SharedPoint
    parameter_domain: Interval = field(default_factory=lambda: Interval(0.0,1.0))
    reversed: bool = False
    def __post_init__(self):
        if self.start is self.end or _distance(self.start.point,self.end.point)<=1e-12:
            raise ValueError("line segment endpoints must be distinct and non-coincident")
    def endpoints(self): return self.start.point,self.end.point
    def evaluate(self,t):
        if not self.parameter_domain.start<=t<=self.parameter_domain.end:
            raise ValueError("line parameter outside domain")
        f=(t-self.parameter_domain.start)/(self.parameter_domain.end-self.parameter_domain.start)
        a,b=self.endpoints()
        return tuple(a[i]+f*(b[i]-a[i]) for i in range(3))


@dataclass(frozen=True)
class CircularArc(Segment):
    """Circular edge; parameter domain is an unwrapped angular interval (radians)."""
    centre: Vector3
    radius_m: float
    plane: ReferencePlane
    start: SharedPoint
    end: SharedPoint
    parameter_domain: Interval
    reversed: bool = False
    endpoint_tolerance_m: float = 1e-9
    def __post_init__(self):
        _finite(self.centre,"arc centre")
        _finite((self.radius_m,self.endpoint_tolerance_m),"arc dimensions")
        if self.radius_m<=0 or self.endpoint_tolerance_m<0:
            raise ValueError("arc radius must be positive and tolerance non-negative")
        tau=2*3.141592653589793
        sweep=self.parameter_domain.end-self.parameter_domain.start
        if sweep>tau+1e-10: raise ValueError("arc sweep exceeds one revolution")
        if self.start is self.end and abs(sweep-tau)>1e-10:
            raise ValueError("shared identical endpoints require a full circle")
        if _distance(self.start.point,self.point_at(self.parameter_domain.start))>self.endpoint_tolerance_m:
            raise ValueError("arc start endpoint disagrees with analytic geometry")
        if _distance(self.end.point,self.point_at(self.parameter_domain.end))>self.endpoint_tolerance_m:
            raise ValueError("arc end endpoint disagrees with analytic geometry")
    def point_at(self,t):
        if not self.parameter_domain.start-1e-12<=t<=self.parameter_domain.end+1e-12:
            raise ValueError("arc parameter outside domain")
        from math import cos,sin
        return tuple(self.centre[i]+self.radius_m*(self.plane.u_axis[i]*cos(t)+
            self.plane.v_axis[i]*sin(t)) for i in range(3))
    def endpoints(self): return self.start.point,self.end.point


class Winding(str, Enum):
    CCW = "ccw"
    CW = "cw"


@dataclass(frozen=True)
class ReferencePlane:
    origin: Vector3
    normal: Vector3
    u_axis: Vector3

    def __post_init__(self):
        _finite(self.origin, "plane origin")
        n = _normalise(self.normal, "plane normal")
        u = _normalise(self.u_axis, "plane u axis")
        if abs(_dot(n, u)) > 1e-7:
            raise ValueError("plane u axis must be perpendicular to its normal")
        object.__setattr__(self, "normal", n)
        object.__setattr__(self, "u_axis", u)

    @property
    def v_axis(self):
        return _normalise(_cross(self.normal, self.u_axis), "plane v axis")

    def coordinates(self, point):
        delta = tuple(point[i] - self.origin[i] for i in range(3))
        return _dot(delta, self.u_axis), _dot(delta, self.v_axis), _dot(delta, self.normal)


@dataclass(frozen=True)
class ClosedLoop:
    """Ordered oriented segments; optional plane is instance metadata, not a type constraint."""
    segments: tuple[Segment, ...]
    winding: Winding
    reference_normal: Vector3
    reference_plane: ReferencePlane | None = None

    def __post_init__(self):
        if len(self.segments) < 3:
            raise ValueError("a closed loop requires at least three segments")
        object.__setattr__(self, "reference_normal",
                           _normalise(self.reference_normal, "loop reference normal"))
        if self.winding not in (Winding.CCW, Winding.CW):
            raise ValueError("loop winding must be CCW or CW")
        if self.reference_plane is not None and abs(
                _dot(self.reference_normal, self.reference_plane.normal)) < 1.0 - 1e-7:
            raise ValueError("loop reference normal must align with reference-plane normal")

    def _effective_reversed(self, segment):
        return bool(segment.reversed) ^ (self.winding == Winding.CW)

    def traversal_endpoints(self, segment):
        a,b=segment.start,segment.end
        return (b,a) if self._effective_reversed(segment) else (a,b)

    @property
    def closure(self):
        return ("connected" if all(
            self.traversal_endpoints(a)[1] is self.traversal_endpoints(b)[0]
            for a,b in zip(self.segments,self.segments[1:]+self.segments[:1]))
            else "not_connected")

    def assess_closure(self, tolerance_m):
        _finite((tolerance_m,), "closure tolerance")
        if tolerance_m < 0:
            raise ValueError("closure tolerance must be non-negative")
        gaps = tuple(_distance(self.traversal_endpoints(a)[1].point,
                               self.traversal_endpoints(b)[0].point) for a,b in
                     zip(self.segments,self.segments[1:]+self.segments[:1]))
        maximum = max(gaps)
        return ClosureAssessment(
            "coincident_within_tolerance" if maximum <= tolerance_m
            else "not_coincident_within_tolerance",
            maximum, tolerance_m, len(gaps), self.closure)


@dataclass(frozen=True)
class ClosureAssessment:
    assessed_closure: str
    maximum_endpoint_gap_m: float
    tolerance_m: float
    joint_count: int
    structural_closure: str


@dataclass(frozen=True)
class ContainmentAssessment:
    relation: str
    method: str
    reason: str | None = None


@dataclass(frozen=True)
class DistanceAssessment:
    minimum_distance_m: float
    status: str
    method: str
    pair_count: int = 1


def _point_segment_distance(point, a, b):
    ab = tuple(b[i] - a[i] for i in range(3))
    denom = _dot(ab, ab)
    t = max(0.0, min(1.0, _dot(tuple(point[i]-a[i] for i in range(3)), ab) / denom))
    return _distance(point, tuple(a[i] + t*ab[i] for i in range(3)))


def line_line_min_distance(a, b):
    """Exact finite 3D line-segment minimum distance."""
    p1, q1 = a.endpoints()
    p2, q2 = b.endpoints()
    u = tuple(q1[i]-p1[i] for i in range(3))
    v = tuple(q2[i]-p2[i] for i in range(3))
    w = tuple(p1[i]-p2[i] for i in range(3))
    aa, bb, cc = _dot(u, u), _dot(u, v), _dot(v, v)
    dd, ee = _dot(u, w), _dot(v, w)
    denom = aa*cc - bb*bb
    if denom <= 1e-14*aa*cc:
        distance = min(_point_segment_distance(p1,p2,q2),
                       _point_segment_distance(q1,p2,q2),
                       _point_segment_distance(p2,p1,q1),
                       _point_segment_distance(q2,p1,q1))
    else:
        s = max(0.0, min(1.0, (bb*ee-cc*dd)/denom))
        t = max(0.0, min(1.0, (bb*s+ee)/cc))
        s = max(0.0, min(1.0, (bb*t-dd)/aa))
        c1 = tuple(p1[i]+s*u[i] for i in range(3))
        c2 = tuple(p2[i]+t*v[i] for i in range(3))
        distance = min(_distance(c1,c2),
                       _point_segment_distance(p1,p2,q2),
                       _point_segment_distance(q1,p2,q2),
                       _point_segment_distance(p2,p1,q1),
                       _point_segment_distance(q2,p1,q1))
    return DistanceAssessment(distance, "exact", "finite_line_segment_pair")


def _lift_angle_to_arc(angle, arc):
    """Return the equivalent 2pi-shifted angle inside this unwrapped domain."""
    from math import ceil, floor, pi
    tau=2*pi
    lo=arc.parameter_domain.start
    hi=arc.parameter_domain.end
    first=ceil((lo-angle-1e-10)/tau)
    last=floor((hi-angle+1e-10)/tau)
    if first>last: return None
    return angle+first*tau


def _angle_in_arc(angle, arc):
    return _lift_angle_to_arc(angle,arc) is not None


def _arc_angle(point, arc):
    from math import atan2
    v=tuple(point[i]-arc.centre[i] for i in range(3))
    return atan2(_dot(v,arc.plane.v_axis),_dot(v,arc.plane.u_axis))


def _point_arc_distance(point, arc):
    candidates=[arc.start.point,arc.end.point]
    v=tuple(point[i]-arc.centre[i] for i in range(3))
    if _dot(v,arc.plane.u_axis)**2+_dot(v,arc.plane.v_axis)**2>1e-28:
        angle=_lift_angle_to_arc(_arc_angle(point,arc),arc)
        if angle is not None: candidates.append(arc.point_at(angle))
    return min(_distance(point,p) for p in candidates)


def point_arc_min_distance(point,arc):
    _finite(point,"point")
    return DistanceAssessment(_point_arc_distance(point,arc),"exact","point_to_arc")


def circular_arc_min_distance(a,b):
    """Exact coplanar circular-arc distance; non-coplanar case unresolved."""
    if (abs(_dot(a.plane.normal,b.plane.normal))<1-1e-8 or
        abs(_dot(tuple(b.centre[i]-a.plane.origin[i] for i in range(3)),a.plane.normal))>1e-8 or
        abs(_dot(tuple(a.centre[i]-b.plane.origin[i] for i in range(3)),b.plane.normal))>1e-8):
        return DistanceAssessment(0.0,"unresolved","non_coplanar_arcs")
    from math import sqrt
    c=[]
    for p in (a.start.point,a.end.point):
        c.extend((_distance(p,b.start.point),_distance(p,b.end.point),_point_arc_distance(p,b)))
    for p in (b.start.point,b.end.point): c.append(_point_arc_distance(p,a))
    delta=tuple(b.centre[i]-a.centre[i] for i in range(3)); dist=sqrt(_dot(delta,delta))
    if dist>1e-14:
        e=tuple(x/dist for x in delta)
        # Interior stationary points on the line of centres, all sign combinations.
        for sa in (-1,1):
            pa=tuple(a.centre[i]+sa*a.radius_m*e[i] for i in range(3))
            if not _angle_in_arc(_arc_angle(pa,a),a): continue
            for sb in (-1,1):
                pb=tuple(b.centre[i]+sb*b.radius_m*e[i] for i in range(3))
                if _angle_in_arc(_arc_angle(pb,b),b): c.append(_distance(pa,pb))
        # Circle-circle intersections are interior candidates at zero distance.
        if abs(a.radius_m-b.radius_m)<=dist<=a.radius_m+b.radius_m:
            x=(a.radius_m*a.radius_m-b.radius_m*b.radius_m+dist*dist)/(2*dist)
            h=sqrt(max(0,a.radius_m*a.radius_m-x*x))
            base=tuple(a.centre[i]+x*e[i] for i in range(3))
            perp=_cross(a.plane.normal,e)
            for sign in (-1,1):
                p=tuple(base[i]+sign*h*perp[i] for i in range(3))
                if _angle_in_arc(_arc_angle(p,a),a) and _angle_in_arc(_arc_angle(p,b),b): c.append(0.0)
    elif any(_angle_in_arc(t,a) and _angle_in_arc(t,b) for t in
             (a.parameter_domain.start,b.parameter_domain.start,
              a.parameter_domain.end,b.parameter_domain.end)):
        c.append(abs(a.radius_m-b.radius_m))
    return DistanceAssessment(min(c),"exact","coplanar_arc_pair")


def segment_min_distance(a,b):
    if isinstance(a,LineSegment) and isinstance(b,LineSegment): return line_line_min_distance(a,b)
    if isinstance(a,CircularArc) and isinstance(b,CircularArc): return circular_arc_min_distance(a,b)
    return DistanceAssessment(0.0,"unresolved","mixed_line_arc_unsupported")


def loop_min_distance(a,b):
    """All pairs are assessed; one unresolved pair prevents an exact global claim."""
    results=[segment_min_distance(x,y) for x in a.segments for y in b.segments]
    known=[x.minimum_distance_m for x in results if x.status=="exact"]
    exact=all(x.status=="exact" for x in results)
    return DistanceAssessment(min(known) if known else 0.0,
        "exact" if exact else "unresolved",
        "all_segment_pairs" if exact else "partial_candidate_upper_bound",len(results))


def _require_planar_loop(loop):
    if loop.reference_plane is None:
        raise ValueError("planar containment requires an explicit reference plane")
    if loop.closure != "connected":
        raise ValueError("planar containment requires structural closure")
    return loop.reference_plane


def point_in_loop(loop, point, plane_tolerance_m=1e-8, boundary_tolerance_m=1e-9):
    """Winding-number containment for structurally closed planar line loops."""
    _finite(point, "containment point")
    _finite((plane_tolerance_m,boundary_tolerance_m), "containment tolerances")
    if plane_tolerance_m < 0 or boundary_tolerance_m < 0:
        raise ValueError("containment tolerances must be non-negative")
    try:
        plane = _require_planar_loop(loop)
    except ValueError as exc:
        return ContainmentAssessment("unresolved", "winding_number", str(exc))
    if any(not isinstance(s,LineSegment) for s in loop.segments):
        return ContainmentAssessment("unresolved","winding_number",
                                     "arc-aware containment is not implemented")
    coords = [plane.coordinates(loop.traversal_endpoints(s)[0].point)
              for s in loop.segments]
    px, py, pz = plane.coordinates(point)
    if abs(pz) > plane_tolerance_m or any(abs(z) > plane_tolerance_m for _,_,z in coords):
        return ContainmentAssessment("unresolved", "winding_number",
                                     "point or loop is outside the reference plane")
    wn = 0
    for (ax,ay,_),(bx,by,_) in zip(coords, coords[1:]+coords[:1]):
        dx,dy = bx-ax,by-ay
        denom = dx*dx+dy*dy
        t = 0.0 if denom == 0 else max(0.0,min(1.0,((px-ax)*dx+(py-ay)*dy)/denom))
        if sqrt((px-ax-t*dx)**2+(py-ay-t*dy)**2) <= boundary_tolerance_m:
            return ContainmentAssessment("boundary","winding_number")
        cross = dx*(py-ay)-dy*(px-ax)
        if ay <= py < by and cross > 0: wn += 1
        elif by <= py < ay and cross < 0: wn -= 1
    area2 = sum(coords[i][0]*coords[(i+1)%len(coords)][1]
                -coords[(i+1)%len(coords)][0]*coords[i][1]
                for i in range(len(coords)))
    actual = Winding.CCW if area2 > 0 else Winding.CW
    if actual != loop.winding:
        return ContainmentAssessment("unresolved","winding_number",
                                     "declared winding disagrees with segment order")
    return ContainmentAssessment("inside" if wn else "outside","winding_number")


def loop_contains_loop(outer, inner, plane_tolerance_m=1e-8):
    """Containment requires a common explicit plane; no implicit projection."""
    if outer.reference_plane is None or inner.reference_plane is None:
        return ContainmentAssessment("unresolved","vertex_containment",
                                     "both loops require explicit reference planes")
    a,b = outer.reference_plane,inner.reference_plane
    if (_distance(a.origin,b.origin)>plane_tolerance_m
            or _distance(a.normal,b.normal)>1e-7
            or _distance(a.u_axis,b.u_axis)>1e-7):
        return ContainmentAssessment("unresolved","vertex_containment",
                                     "loops do not share the same reference plane")
    results = [point_in_loop(outer,s.start.point,plane_tolerance_m) for s in inner.segments]
    if any(x.relation in {"unresolved","boundary"} for x in results):
        return ContainmentAssessment("unresolved","vertex_containment",
                                     "inner loop vertices are not wholly classifiable")
    return ContainmentAssessment("inside" if all(x.relation=="inside" for x in results)
                                 else "outside","vertex_containment")
