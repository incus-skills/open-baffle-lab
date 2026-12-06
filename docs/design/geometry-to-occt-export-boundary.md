# Geometry-to-OCCT export boundary

## Purpose

The parameterised baffle model is the investigation-side representation. A
future FreeCAD/OCCT adapter may translate selected, sufficiently specified
geometry into kernel objects, but the kernel is neither a dependency nor the
authority for the investigation record. The intended direction is one-way:

`investigation model -> export validation -> OCCT geometry/topology`

No reverse import, automatic repair, evidence promotion, or kernel-driven
mutation of the investigation model is implied.

## Six-step decomposition

1. **Intrinsic parameter-domain contract.** A finite parameter interval belongs
   to the geometric segment itself. Restricting a curve to a sub-domain changes
   the segment geometry; it is not metadata attached only to an edge.
2. **Analytic curve primitives.** The current specialised primitives are
   finite line segments and circular arcs. An arc carries centre, radius,
   oriented plane, unwrapped angular interval, and endpoint references.
3. **Analytic relationships.** Point-to-arc distance is analytic. Arc-to-arc
   distance is exact only for coplanar circles and considers endpoint pairs,
   endpoint projections, circle intersections, and line-of-centres
   interior/interior stationary candidates. Non-coplanar pairs are unresolved.
4. **Composite dispatch and epistemic status.** Loop distance dispatches over
   segment pairs. Any unsupported pair prevents an exact global minimum claim;
   a known candidate is only an upper bound. Exact, sampled, and unresolved
   results must remain distinguishable.
5. **Arc-aware containment and boundary assessment.** Planar line/arc loops
   can be assessed using a winding integral. Circular-arc contributions use
   adaptive quadrature; boundary proximity uses analytic point-to-arc distance
   with an explicit tolerance in metres. This is a numerical assessment, not
   an exact-kernel topology proof. Unsupported geometry, non-coplanarity,
   invalid closure, and unresolved winding remain explicitly unresolved.
6. **Future one-way exporter.** A separate adapter may map SharedPoint to
   TopoDS_Vertex, restricted line/circle geometry to TopoDS_Edge, connected
   ordered edge sets to TopoDS_Wire, and a planar closed wire plus an explicit
   face definition to TopoDS_Face. The adapter must validate domains,
   orientation, connectivity, and geometric tolerances before constructing
   kernel topology.

## Semantic preservation requirements

OCCT's vertex/edge/wire/face structure is useful as a decomposition target,
but it does not encode the investigation model's full meaning. Export must
therefore retain a sidecar record keyed to stable source identifiers, carrying:

- source references, evidence status, and notes;
- whether a shape is absent, provisional, measured, or validated;
- structural endpoint identity separately from assessed endpoint coincidence;
- declared loop winding separately from per-segment reversal;
- source parameter domains and any kernel parameter reparameterisation;
- unsupported or unresolved relationships and the reason they were not
  exported.

A kernel-generated shape must never silently upgrade evidence status or
replace the source geometry definition. Export failure is a valid outcome;
the adapter must not close gaps, merge coincident-but-distinct vertices,
reverse edges, project geometry onto a plane, or otherwise repair the model
without an explicit, separately recorded operation.

## Deliberate boundary

This repository change does not install FreeCAD, pythonocc-core, or OCCT; does
not add a CAD-kernel dependency; and does not implement the exporter. The
export boundary is documented now so that future integration remains
one-way, explicit, and provenance-preserving.
