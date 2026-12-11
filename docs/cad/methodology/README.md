# CAD reconstruction methodology

_Status: initial working guidance; open to revision_

## Reconstruction from evidence

Begin with the question the model is intended to support. Required geometric fidelity depends on that question; do not assume that every visible feature needs to be reconstructed.

For each feature, distinguish what the source states or depicts, what can be measured or extracted, what is inferred from relationships or geometric constraints, what is selected as a provisional modelling assumption, and what remains unknown.

Retain source identity, revision/date, image/page/figure location and relevant measurement or drawing conditions. Preserve source artefacts independently of digitised or interpreted geometry where redistribution and repository policy permit.

## Geometry and parameterisation

Prefer native, inspectable FreeCAD features and explicit dimensions where practical. Keep independently meaningful components separate when doing so helps expose their relationships or allows later revision. Do not claim that an informational spreadsheet field drives model geometry unless an expression or other explicit dependency actually links it.

A feature's dimensions should retain their provenance and status. If an estimate is required to create a closed solid, label it as an estimate and keep it easy to revise. Avoid encoding uncertain internal construction as if it were observed.

## Fastener interfaces

Apply the [Fastener Interface Policy](../../../skills/fastener-interface-policy/SKILL.md) before creating or changing screw holes, threads, counterbores, countersinks or related mating geometry. It is a policy skill: it governs evidence precedence, interface decisions and provisional parameter handling; it does not replace functional guidance for operating FreeCAD.

For new designs, define the interface from the specified fastener, mating components and joint function. For reconstruction, preserve drawing-defined and physically observed geometry rather than replacing it with an inferred fastener standard. Candidate fasteners such as an M4 socket-head cap screw may be used as editable placeholders, but must remain explicitly provisional and must not be reported as confirmed physical specifications. Propagate placeholder status to dependent geometry.

## Calculation records and reuse

Before repeating a geometric or mathematical operation, search the relevant driver and investigation records. Reuse an existing result when its inputs, conventions and purpose still match. State whether it was reused, independently reproduced, checked or recalculated.

A reusable calculation record should preserve purpose and scope; input identities, values, units and source references; equations, geometric construction or algorithm; coordinate frame, origin, axis directions, angle and sign conventions; assumptions; software/tool and version where relevant; outputs, units, precision and status; dependency links; verification method and outcome; and limitations.

Do not convert a direct drawing dimension into a calculated result. Do not convert a visually estimated feature into a source dimension. Preserve previous results when inputs change and identify dependent outputs that need recalculation.

## Validation and conformance

Validation is relative to a declared purpose and evidence basis. Possible checks include shape validity and non-null geometry; expected bounding box and overall dimensions; hole count, diameter, pitch-circle placement and symmetry; feature/solid count and Boolean outcomes; save/reopen persistence; and comparison against source views or physical measurements.

Report which checks were actually performed. A successful shape recompute validates only the relevant CAD operation, not physical fidelity.

## FreeCAD and external automation

Record FreeCAD version, add-on identity/version, connection method, operating environment and API assumptions. Verify available RPC methods and returned data before depending on them. Keep the MCP endpoint local unless a separately reviewed security design requires otherwise.

Use small, inspectable operations first. Preserve scripts and model files as separate artefacts, and record their revisions. Do not claim document lifecycle, persistence, multi-solid or Boolean capabilities have been tested merely because a simple primitive was created successfully.

## Related agent skills

- [Fastener Interface Policy](../../../skills/fastener-interface-policy/SKILL.md): decision policy for fastener selection, joint interfaces, reconstruction evidence and provisional fastener parameters.
- [Image-to-Geometry Registration](../../../skills/image-to-geometry-registration/SKILL.md): operational guidance for landmark correspondence, image registration, geometric constraint inference and evidence status when reconstructing geometry from multiple visual sources.

## Methodology records

- [Evidence-to-geometry and uncertainty](evidence-to-geometry.md)
- [Calculation record conventions](calculation-records.md)
- [Validation and conformance](validation-and-conformance.md)
