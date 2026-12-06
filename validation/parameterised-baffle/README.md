# Parameterised baffle geometry model

## Purpose and boundary

This is an independent, dependency-free description of baffle design intent
and reference relationships. It does not replace or modify the OB-1
single-piston fixture in `validation/open-baffle-geometry/`. It does not
generate CAD, meshes, acoustic source surfaces, or BEM results.

The model keeps five concerns distinct:

1. **Target surface** — intended mounting surface in baffle-local space.
2. **Physical realisation** — continuous or faceted construction.
3. **Driver mounting** — location and mounting orientation on the target.
4. **Source reference** — separate provenance-bearing pointer to an acoustic
   source representation.
5. **Driver mechanical datum** — explicit rigid transform from driver-local
   coordinates into the local surface frame, when known.
6. **World placement** — rigid transform from baffle-local to world space.

## General target-surface parameterisation

The target is a regular parametric surface patch

`S(u,v) = (x(u,v), y(u,v), z(u,v))`

in baffle-local coordinates. Its evaluator supplies the position and both
partial derivatives `dS/du` and `dS/dv` at a parameter pair. This supports
general curved surfaces, including surfaces that cannot be represented as a
single-valued height field `z=f(x,y)`. The evaluator is currently a Python
callable; a portable serialisation/schema for analytic, spline, NURBS, and
sampled surface definitions remains open.

The flat XY plane is a convenience case `S(u,v)=(u,v,0)`, not a base
assumption or a restriction on the model. Curvature in either or both
directions, and parameterisations that wrap or overhang in Cartesian space,
are permitted wherever the supplied surface patch is regular.

At each parameter location the model derives a local right-handed frame:
- local u tangent;
- local v tangent, orthogonalised against the u tangent;
- oriented surface normal from the cross product of the surface derivatives.

A degenerate parameterisation (parallel or zero derivatives) is rejected at
the point where its frame is evaluated. Surface domains, singularity
boundaries, patch continuity, and self-intersection analysis are not yet
implemented.

## Driver location and orientation

A driver mount is located by surface parameters `(u,v)`, not by assuming
that the target is a height field. Its optional surface offset is measured
along the local surface normal.

Both mounting orientation and acoustic/radiation orientation are expressed
as components in the local surface frame:
`(u-tangent, v-tangent, normal)`. The default points along the local normal.
The mounting axis and acoustic axis remain independent, and either can be
tilted relative to the local surface at each driver's own location. The
model maps these local components into baffle coordinates before applying
the baffle-to-world transform.

This makes driver orientation follow the changing local frame only as a
reference convention; it does not force a driver to be normal to the surface.
The mounting axis and acoustic axis remain independently specified direction
vectors. Neither one determines rotation about itself, so they do not define
a complete driver coordinate frame.

A separate optional rigid transform, `driver_datum_to_surface`, maps the
driver's mechanical datum coordinates into the local surface frame. Its
rotation carries the otherwise missing roll/orientation information; its
translation is relative to the mount anchor, before the target-surface point
and normal offset are applied. The model composes this with the evaluated
surface frame to obtain a driver-local-to-baffle-local transform. Driver-local
points and directions, including the radiating-surface reference point and
axis, can then be transformed into baffle coordinates. Directions are rotated
without translation.

This transform is deliberately unresolved by default. The model does not
construct it from the mounting axis, acoustic axis, flange centre, or driver
name. Consequently, a driver-local geometry reference cannot be placed in
baffle coordinates until its mechanical datum transform is supplied. This
keeps partial driver knowledge usable without manufacturing a complete
orientation from insufficient information.

## Driver mounting interface versus radiating surface

The driver record keeps the mechanical mounting interface separate from the
acoustic radiator. They are related through the driver's own mechanical datum,
but they are not treated as the same geometry.

The mounting interface has separate provenance/status references for:
- the seating surface or datum;
- the baffle cut-out;
- the fastener pattern;
- the sealing boundary; and
- installation clearance.

These may be coincident or related in a particular driver, but the model does
not assume that they are. For example, a frame flange, gasket, rebate and
baffle aperture describe different physical boundaries.

The radiating-surface record separately identifies the radiator type and
geometry source. Its optional reference point and axis are expressed in a
driver-local mechanical datum frame. They are not inferred from the baffle
mounting location, flange centre, mounting axis, or acoustic axis. In
particular, no piston diameter, cone profile, effective radiating area or
acoustic-centre position is inferred from a driver name.

The mounting-interface record now accepts explicit shape definitions, each
independent of its evidence record and expressed in the driver-local mechanical
datum frame:

- seating surface: a parametric 3D surface patch;
- baffle cut-out: one or more parametric 3D boundary curves;
- fastener pattern: explicit 3D point locations;
- sealing boundary: one or more parametric 3D curves; and
- clearance envelope: an optional parametric 3D surface patch.

Curve and surface evaluators declare finite parameter domains and return
positions plus derivatives in SI metres. Multiple curves permit disconnected
loops or separate boundary components. The model checks domain membership and
local surface regularity when evaluated. It does not infer closed-loop topology, exact curve/surface intersections,
offsets, containment, watertightness, or manufacturing tolerances. Separate
sampled proximity functions allow pairwise geometric relationships to be
examined without coupling the underlying shape definitions. They cover
curve-to-curve, curve-to-surface, and point-to-surface distances in the shared
driver-local datum frame. Each result records the minimum sampled distance,
the caller-supplied tolerance, the sample counts, and whether the sampled
minimum lies within that tolerance.

These are numerical screening results, not proofs of intersection, clearance,
containment, or separation. Uniform parameter sampling can miss local minima
between samples, and parameter-space density is not generally uniform in
physical space. A `within_tolerance` result means only that sampled points
approach within the stated tolerance; it does not establish contact or
intersection. A `separated` result is limited by the sampling resolution.

Shape definitions and evidence remain separate: a geometry can be present but
provisional, or absent while its evidence record identifies an unresolved
source. A measured fastener pattern can therefore coexist with an unresolved
cut-out or seating surface without forcing the whole interface to one
confidence state. No shape or dimensions are assigned to the three drivers
without source evidence.

No driver-specific dimensions are assigned by the example. Alpha-15A,
Beta-12LTA and FT17H mounting and radiating geometry remain unresolved unless
a source is explicitly attached.

## Geometric relationship evaluation

The model provides sampled proximity assessments for:

- a cut-out or sealing curve against another curve;
- a boundary curve against a seating or clearance surface; and
- a fastener/reference point against a parametric surface.

The functions operate on shapes expressed in the same driver-local datum
frame. They do not silently transform or align geometry, infer missing datum
transforms, or alter evidence status. Results report distances in metres and
retain sampling counts and the requested tolerance. Increase sampling density
when curvature or local geometric detail requires it; do not interpret a
sampled separation as a rigorous minimum-distance bound.

## Physical realisation

A continuous realisation is represented without panel decomposition. A
faceted realisation carries planar panel transforms and optional half-extents.
Panel records are descriptive only: intersection, seam, gap, watertightness,
and approximation-error analysis are not implemented yet.

Thickness is optional. No material, structural behaviour, or construction
recommendation is implied. The target surface is not altered when the
realisation changes.

## Source reference and coordinate frames

A source reference has an explicit status: unresolved, provisional, measured,
or validated. The initial driver identifiers may be Alpha-15A, Beta-12LTA,
and FT17H, but this model assigns none of them a selected position or
radiating geometry.

The baffle-local frame describes the target and mounts. The world frame
locates and orients the baffle relative to its environment. Observation and
listener geometry are deliberately outside this model and will be represented
separately.

## Run tests

From this directory:

```bash
python -m unittest -v
```

Only the Python standard library is required. No Gmsh, ElectroAcouPy, or
Bempp dependency is introduced.


## Explicit curve topology and planar containment

The specialised topology layer extends generic evaluator-based curves; it does
not replace them. A LineSegment uses immutable SharedPoint endpoint objects.
Structural closure is identity-based: each segment end must be the next
segment start, including the final-to-first joint. Coordinate equality alone
does not establish structural connectivity.

ClosedLoop stores ordered segments, a declared CCW/CW winding, and a reference
normal. Its optional reference_plane is instance metadata, not a type-level
planarity restriction. A loop without a plane remains representable as a
spatial loop, but planar containment is unresolved.

assess_closure(tolerance_m) reports geometric endpoint coincidence separately
from the structural closure property. It does not convert a disconnected loop
into a structurally connected one.

point_in_loop uses a winding-number test for structurally connected planar
line loops. It returns inside, outside, boundary, or unresolved. Points or
loop vertices outside the reference plane are unresolved, and declared winding
is checked against segment order. loop_contains_loop requires both loops to
share the same reference plane within explicit tolerances; it never silently
projects one loop onto another plane.

line_line_min_distance and loop_min_distance provide exact finite 3D
line-segment distance. The composite evaluates every segment pair. Generic
evaluator curves continue to use sampled screening functions and are not
mislabelled exact. Arc/spline analytic distance and mixed exact/approximate
composite dispatch remain future extensions.

No boolean operations, 3D solid containment, CAD kernel, or meshing are added.


## Segment parameterisation, topology direction, and circular arcs

The specialised edge layer has a common Segment contract. Every segment
carries an intrinsic finite parameter_domain; the domain is part of geometric
definition, not a separate topological annotation. A line uses a linear
interval (default [0,1]); a circular arc uses an unwrapped angular interval
in radians. Edge-level reversed is independent of loop-level CCW/CW winding.
Effective traversal direction composes the two (XOR), while the underlying
geometric parameterisation remains fixed. Shared endpoint identity continues
to define structural connectivity.

CircularArc is defined by centre, positive radius, an explicit oriented
ReferencePlane, angular parameter interval, and shared endpoint references.
Endpoint coordinates are checked against analytic endpoints within an
explicit tolerance. Full revolutions are representable; the interval may not
exceed one revolution.

Point-to-arc distance is analytic. Arc-to-arc distance is exact only for
coplanar circles in the same geometric plane. Its candidate set includes
endpoint pairs, endpoint-to-arc projections, circle intersections, and
interior/interior stationary pairs along the line of centres. Non-coplanar
pairs return unresolved. Mixed line/arc distance is also unresolved.

Composite loop distance evaluates every segment pair. If any pair is
unsupported or unresolved, the composite status is unresolved even when a
different pair supplies a known candidate: that candidate is only an upper
bound and an unsupported pair may be closer. The existing planar containment
routine remains line-loop-only; arc-aware winding and curvature-related
boundary tolerances remain future work.

This decomposition is compatible in shape with a future one-way OCCT/FreeCAD
translation (vertex, edge, wire, face), but the model does not depend on
either kernel. Translation must not discard provenance, evidence status, or
the distinction between structural and assessed closure in the investigation
record.

## Executable composition contract

The model now distinguishes geometry that can be evaluated from geometry that
is ready to be composed into a higher-level configuration. Runtime-checkable
protocols define the minimum type-level interfaces:

- `CoordinateFramed`: exposes an explicit coordinate-frame identity.
- `ParameterisedGeometry`: exposes one intrinsic finite
  `parameter_domain`.
- `ComposableGeometry`: combines coordinate-frame identity with a stable
  geometry identifier.

The evaluator-based `ParametricCurve3D` exposes the same
`parameter_domain` interface as `LineSegment` and `CircularArc`, while
retaining its existing `domain` constructor field for compatibility.
Currently known driver-local and baffle-local parametric surfaces, curves and
point patterns expose their declared frame identities. The model does not infer
a frame for topology objects whose frame has not been declared. Descriptive
labels are not treated as stable identifiers: no existing geometry object is
silently promoted to the full `ComposableGeometry` contract until it carries
an explicit stable identifier.

`composability_gaps(geometry)` reports missing requirements without
normalising, transforming, or repairing the object. This is a readiness
assessment, not a geometric-validity proof. In particular, a segment may have
a valid intrinsic domain while remaining uncomposable because its coordinate
frame or stable identifier is absent.

`KNOWN_GAPS` is the executable inventory to be retired or refined as
configuration composition develops. It currently records the absence of
stable identifiers across all geometry, complete explicit frame identity,
portable declarative descriptions, relationship cardinality/validation,
cross-frame relationship resolution, target-to-realisation correspondence,
and world-frame relationships for panels and independent baffles. These are
not silently supplied by container membership or by a future scene hierarchy.

Tests assert both satisfied protocol contracts and deliberately unresolved
gaps. A future configuration layer should consume these protocols and report
unresolved composition rather than treating missing frame or relationship
information as an implicit default.

## Flat configuration composition

`configuration.py` introduces a configuration as two peer collections:
`components` and `relationships`. There is no parent/child scene tree and no
implicit ownership. Each `ConfigurationComponent` supplies the
`ComposableGeometry` contract: its `component_id` is the stable
`geometry_id`, and its `coordinate_frame` is an instance-specific frame
identity. Geometry-level labels such as `baffle_local` describe a frame role
and are not mistaken for globally unique frame identities. A component
wrapping a curve must also retain that curve's intrinsic `parameter_domain`;
the configuration layer does not flatten or discard the underlying geometry
interface.

The initial relationship vocabulary is deliberately narrow:

- `mounted_on(driver, surface, at, axis)` declares one driver's placement
  relative to one explicit surface. Its parameter location and mounting axis
  must agree with the referenced `DriverMount`; one driver has at most one
  mounting relationship in a configuration.
- `realises_target(realisation, target)` declares the correspondence between
  one physical realisation and one target surface.
- `shares_target(component_a, component_b, target)` relates two physical
  realisations only when both independently declare that same target.
- `spatially_related(a, b, relationship, status)` preserves a more general
  relationship, including one whose status remains unresolved.

Relationship references are validated after the complete flat collection is
available, so tuple ordering does not change meaning. Unknown references,
wrong component kinds, duplicate identifiers, duplicate driver mounting,
conflicting placement data, and undeclared shared-target correspondence are
rejected. A world transform is accepted only with an explicit configuration
world-frame identity; no transform or parent is inferred.

The executable worked examples in `test_configuration.py` cover a single
continuous baffle with one driver, a split baffle with two drivers and two
physical panels sharing one target, a faceted realisation of one target, and
drivers mounted on distinct surface components. They are abstract structural
examples, not selected baffle dimensions or driver measurements.

Room and listener geometry can be represented as independent components and
related explicitly; the configuration does not merge observation geometry
into loudspeaker geometry. General frame-graph resolution, panel-to-target
correspondence beyond the declared relation, CAD export, and portable geometry
serialisation remain outside this increment.
