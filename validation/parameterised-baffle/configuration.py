"""Flat configuration composition over the parameterised geometry model.

Components and relationships are peer records. No parent/child assembly tree is
implied; physical assembly structure is derived from explicit relationships.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from math import isfinite
from typing import TypeAlias

from model import (
    DriverMount, GeometryEvidence, Matrix4, ParametricCurve3D,
    ParameterisedGeometry, Segment, TargetSurface, Vector3, _normalise,
    validate_rigid_transform,
)

ComponentKind: TypeAlias = str


def _non_empty(value: str, name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


@dataclass(frozen=True)
class ConfigurationComponent:
    """A named component and its explicitly declared frame identity."""

    component_id: str
    kind: ComponentKind
    geometry: object
    coordinate_frame: str
    world_from_component: Matrix4 | None = None
    evidence: GeometryEvidence = field(default_factory=GeometryEvidence)

    def __post_init__(self) -> None:
        _non_empty(self.component_id, "component_id")
        _non_empty(self.kind, "component kind")
        _non_empty(self.coordinate_frame, "coordinate_frame")
        if self.geometry is None:
            raise ValueError("component geometry/reference must be explicit")
        if isinstance(self.geometry, (ParametricCurve3D, Segment)) and not isinstance(
            self.geometry, ParameterisedGeometry
        ):
            raise ValueError("curve components must expose an intrinsic parameter_domain")
        if self.world_from_component is not None:
            validate_rigid_transform(self.world_from_component,
                                     "world_from_component")

    @property
    def geometry_id(self) -> str:
        """Stable identity of this configuration-level component."""
        return self.component_id


@dataclass(frozen=True)
class SurfaceLocation:
    """A location in a target surface's parameter domain."""

    u: float
    v: float
    offset_m: float = 0.0

    def __post_init__(self) -> None:
        if not all(isfinite(value) for value in (self.u, self.v, self.offset_m)):
            raise ValueError("surface location must be finite")


@dataclass(frozen=True)
class MountedOn:
    """One driver mounted on one target surface at an explicit local placement."""

    relationship_id: str
    driver_id: str
    surface_id: str
    at: SurfaceLocation
    axis: Vector3

    def __post_init__(self) -> None:
        _non_empty(self.relationship_id, "relationship_id")
        _non_empty(self.driver_id, "driver_id")
        _non_empty(self.surface_id, "surface_id")
        if self.driver_id == self.surface_id:
            raise ValueError("a driver cannot be mounted on itself")
        if not isinstance(self.at, SurfaceLocation):
            raise ValueError("mounted_on requires an explicit SurfaceLocation")
        if len(self.axis) != 3:
            raise ValueError("mounting axis must have three components")
        object.__setattr__(self, "axis", _normalise(self.axis, "mounting axis"))


@dataclass(frozen=True)
class RealisesTarget:
    """One physical realisation explicitly corresponds to one target surface."""

    relationship_id: str
    realisation_id: str
    target_id: str

    def __post_init__(self) -> None:
        for value, name in (
            (self.relationship_id, "relationship_id"),
            (self.realisation_id, "realisation_id"),
            (self.target_id, "target_id"),
        ):
            _non_empty(value, name)
        if self.realisation_id == self.target_id:
            raise ValueError("a realisation and its target must be distinct components")


@dataclass(frozen=True)
class SharesTarget:
    """Two physical realisations/components refer to one declared target."""

    relationship_id: str
    component_a_id: str
    component_b_id: str
    target_id: str

    def __post_init__(self) -> None:
        for value, name in (
            (self.relationship_id, "relationship_id"),
            (self.component_a_id, "component_a_id"),
            (self.component_b_id, "component_b_id"),
            (self.target_id, "target_id"),
        ):
            _non_empty(value, name)
        if len({self.component_a_id, self.component_b_id, self.target_id}) != 3:
            raise ValueError("shares_target requires three distinct component references")


@dataclass(frozen=True)
class SpatiallyRelated:
    """Explicit generic relation; status can remain unresolved."""

    relationship_id: str
    component_a_id: str
    component_b_id: str
    relationship: str
    status: str = "unresolved"
    evidence: GeometryEvidence = field(default_factory=GeometryEvidence)

    def __post_init__(self) -> None:
        for value, name in (
            (self.relationship_id, "relationship_id"),
            (self.component_a_id, "component_a_id"),
            (self.component_b_id, "component_b_id"),
            (self.relationship, "relationship"),
        ):
            _non_empty(value, name)
        if self.component_a_id == self.component_b_id:
            raise ValueError("spatial relationship requires distinct components")
        if self.status not in {"unresolved", "provisional", "assessed", "validated"}:
            raise ValueError("unsupported spatial relationship status")


Relationship: TypeAlias = MountedOn | RealisesTarget | SharesTarget | SpatiallyRelated


@dataclass(frozen=True)
class Configuration:
    """Flat component and relationship collections for one candidate projection."""

    configuration_id: str
    components: tuple[ConfigurationComponent, ...]
    relationships: tuple[Relationship, ...] = ()
    world_frame_id: str | None = None

    def __post_init__(self) -> None:
        _non_empty(self.configuration_id, "configuration_id")
        component_ids = [component.component_id for component in self.components]
        if len(component_ids) != len(set(component_ids)):
            raise ValueError("component identifiers must be unique")
        relationship_ids = [relation.relationship_id for relation in self.relationships]
        if len(relationship_ids) != len(set(relationship_ids)):
            raise ValueError("relationship identifiers must be unique")
        if self.world_frame_id is not None:
            _non_empty(self.world_frame_id, "world_frame_id")
        if self.world_frame_id is None and any(
            component.world_from_component is not None for component in self.components
        ):
            raise ValueError("world transforms require an explicit world_frame_id")

        by_id = {component.component_id: component for component in self.components}
        mounted_drivers: set[str] = set()
        realised_targets: dict[str, str] = {}
        for relation in self.relationships:
            if isinstance(relation, MountedOn):
                driver = by_id.get(relation.driver_id)
                surface = by_id.get(relation.surface_id)
                if driver is None or surface is None:
                    raise ValueError("mounted_on references an unknown component")
                if driver.kind != "driver" or surface.kind not in {"target_surface", "surface"}:
                    raise ValueError("mounted_on requires a driver and a surface component")
                if not isinstance(driver.geometry, DriverMount):
                    raise ValueError("driver component must reference a DriverMount")
                if not isinstance(surface.geometry, TargetSurface):
                    raise ValueError("target_surface component must reference a TargetSurface")
                if relation.driver_id in mounted_drivers:
                    raise ValueError("a driver may have only one mounted_on relation")
                mounted_drivers.add(relation.driver_id)
                mount = driver.geometry
                if (abs(mount.u - relation.at.u) > 1e-9
                        or abs(mount.v - relation.at.v) > 1e-9
                        or abs(mount.surface_offset_m - relation.at.offset_m) > 1e-9):
                    raise ValueError("mounted_on location conflicts with DriverMount placement")
                if any(abs(a-b) > 1e-9 for a, b in
                       zip(mount.mounting_axis_surface, relation.axis)):
                    raise ValueError("mounted_on axis conflicts with DriverMount mounting axis")
            elif isinstance(relation, RealisesTarget):
                realisation = by_id.get(relation.realisation_id)
                target = by_id.get(relation.target_id)
                if realisation is None or target is None:
                    raise ValueError("realises_target references an unknown component")
                if realisation.kind != "physical_realisation":
                    raise ValueError("realises_target requires a physical_realisation")
                if target.kind != "target_surface" or not isinstance(target.geometry, TargetSurface):
                    raise ValueError("realises_target target must be a target_surface")
                if relation.realisation_id in realised_targets:
                    raise ValueError("a physical realisation may refer to only one target")
                realised_targets[relation.realisation_id] = relation.target_id
            elif isinstance(relation, SharesTarget):
                a = by_id.get(relation.component_a_id)
                b = by_id.get(relation.component_b_id)
                target = by_id.get(relation.target_id)
                if a is None or b is None or target is None:
                    raise ValueError("shares_target references an unknown component")
                if a.kind != "physical_realisation" or b.kind != "physical_realisation":
                    raise ValueError("shares_target requires two physical_realisation components")
                if target.kind != "target_surface" or not isinstance(target.geometry, TargetSurface):
                    raise ValueError("shares_target target must be a target_surface")
            elif isinstance(relation, SpatiallyRelated):
                if relation.component_a_id not in by_id or relation.component_b_id not in by_id:
                    raise ValueError("spatially_related references an unknown component")
            else:
                raise TypeError(f"unsupported relationship type: {type(relation).__name__}")

        # Validate cross-relationship constraints after collecting all declarations;
        # relationship tuple order must not change configuration meaning.
        for relation in self.relationships:
            if isinstance(relation, SharesTarget):
                if (realised_targets.get(relation.component_a_id) != relation.target_id
                        or realised_targets.get(relation.component_b_id) != relation.target_id):
                    raise ValueError("shares_target requires both components to realise the declared target")

    def component(self, component_id: str) -> ConfigurationComponent:
        matches = [c for c in self.components if c.component_id == component_id]
        if len(matches) != 1:
            raise KeyError(component_id)
        return matches[0]


def mounted_on(driver_id: str, surface_id: str, *, at: SurfaceLocation,
               axis: Vector3, relationship_id: str) -> MountedOn:
    return MountedOn(relationship_id, driver_id, surface_id, at, axis)


def realises_target(realisation_id: str, target_id: str, *,
                    relationship_id: str) -> RealisesTarget:
    return RealisesTarget(relationship_id, realisation_id, target_id)


def shares_target(component_a_id: str, component_b_id: str, *, target_id: str,
                  relationship_id: str) -> SharesTarget:
    return SharesTarget(relationship_id, component_a_id, component_b_id, target_id)


def spatially_related(component_a_id: str, component_b_id: str, *,
                      relationship: str, relationship_id: str,
                      status: str = "unresolved",
                      evidence: GeometryEvidence | None = None) -> SpatiallyRelated:
    return SpatiallyRelated(relationship_id, component_a_id, component_b_id,
                            relationship, status, evidence or GeometryEvidence())
