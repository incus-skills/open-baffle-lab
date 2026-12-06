"""Dependency-free descriptive model for parameterised open-baffle geometry.

This layer records design intent and reference relationships. It deliberately
does not generate CAD, meshes, acoustic source surfaces, or BEM results.
Lengths are SI metres; transforms are right-handed homogeneous transforms.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from math import isfinite, sqrt
from typing import TypeAlias

Vector3: TypeAlias = tuple[float, float, float]
Matrix4: TypeAlias = tuple[tuple[float, float, float, float], ...]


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


@dataclass(frozen=True)
class TargetSurface:
    """Initial quadratic height-field profile z=f(x,y), in baffle-local space.

    Coefficients are ordered (c00,c10,c01,c20,c11,c02):
    z=c00+c10*x+c01*y+c20*x²+c11*x*y+c02*y².
    This is an initial evaluable profile, not a universal surface constraint.
    """

    coefficients_m: tuple[float, float, float, float, float, float] = (
        0.0, 0.0, 0.0, 0.0, 0.0, 0.0
    )
    profile: str = "quadratic_height_field"

    def __post_init__(self) -> None:
        if self.profile != "quadratic_height_field":
            raise ValueError(f"unsupported profile: {self.profile}")
        if len(self.coefficients_m) != 6:
            raise ValueError("six height-field coefficients are required")
        _finite(self.coefficients_m, "surface coefficients")

    @classmethod
    def flat(cls) -> "TargetSurface":
        return cls()

    def point_and_normal(self, x_m: float, y_m: float) -> tuple[Vector3, Vector3]:
        _finite((x_m, y_m), "surface coordinates")
        a, b, c, d, e, f = self.coefficients_m
        z = a+b*x_m+c*y_m+d*x_m*x_m+e*x_m*y_m+f*y_m*y_m
        dzdx, dzdy = b+2*d*x_m+e*y_m, c+e*x_m+2*f*y_m
        return (x_m, y_m, z), _normalise((-dzdx, -dzdy, 1.0), "surface normal")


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
class DriverMount:
    """Mounting point and axes; acoustic axis is not constrained to panel normal."""

    driver_id: str
    x_m: float
    y_m: float
    surface_offset_m: float = 0.0
    mounting_axis_local: Vector3 = (0.0, 0.0, 1.0)
    acoustic_axis_local: Vector3 = (0.0, 0.0, 1.0)
    source: SourceReference = field(default_factory=SourceReference)

    def __post_init__(self) -> None:
        if not self.driver_id.strip():
            raise ValueError("driver_id must be non-empty")
        _finite((self.x_m, self.y_m, self.surface_offset_m), "driver coordinates")
        object.__setattr__(self, "mounting_axis_local",
                           _normalise(self.mounting_axis_local, "mounting axis"))
        object.__setattr__(self, "acoustic_axis_local",
                           _normalise(self.acoustic_axis_local, "acoustic axis"))

    def position_on(self, surface: TargetSurface) -> Vector3:
        p, n = surface.point_and_normal(self.x_m, self.y_m)
        return tuple(p[i]+self.surface_offset_m*n[i] for i in range(3))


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

    def driver_acoustic_axis_world(self, driver_id: str) -> Vector3:
        return transform_direction(self.world_from_baffle,
                                    self._driver(driver_id).acoustic_axis_local)
