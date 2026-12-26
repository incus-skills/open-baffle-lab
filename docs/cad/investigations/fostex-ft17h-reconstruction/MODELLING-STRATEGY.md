# FT17H modelling strategy — evidence-led component reconstruction

_Status: agreed modelling direction; implementation strategy, not a completed CAD model._

## Decision

The next FT17H reconstruction should be developed as an evidence-led, component-oriented FreeCAD model. Modelling operations are to be selected for each feature according to its observed geometry, available source evidence and required degree of editability.

The existing `build_ft17h_envelope.FCMacro` and its generated `.FCStd` document are preserved as a successful workflow experiment: the macro-to-FreeCAD construction path was exercised and produced inspectable geometry. The revolved-profile approach was suggested by the user for that experiment. It was not derived from the subsequently inspected `freecad-scripts` skill, and it has not been adopted as the definitive FT17H reconstruction method.

The macro remains the authoritative source for reproducing that particular experiment. The FCStd is a generated, inspectable instance of it. Neither artefact, by itself, settles the appropriate modelling method for the stock driver.

## Why the approach is being reassessed

The initial macro creates a closed revolved external-envelope proxy, then cuts the four outer mounting holes and creates separate construction references for the three inner fixing locations. The revolution closes to the axis and fills regions whose internal construction is unknown. It is therefore useful as a workflow and envelope experiment, but it does not represent the actual internal passage or component boundaries.

The subsequent inspection of the external `github/awesome-copilot#freecad-scripts` skill made a wider range of FreeCAD capabilities visible, including constrained Sketcher geometry, Part curves and surfaces, lofting, BSplines, topology inspection and parametric objects. These are candidate affordances, not validated procedures or instructions to use every capability.

## Modelling principles

1. **Evidence before operation.** Identify the physical feature and the source evidence supporting its shape before selecting a FreeCAD operation.
2. **Component-oriented representation.** Keep physically and functionally distinguishable elements separately identifiable where the evidence supports that separation. Do not infer manufacturing boundaries solely from visual appearance.
3. **Method follows geometry.** Use Revolution only where rotational symmetry and section evidence support it; consider constrained sketches, pads/pockets, lofts, curves, surfaces or other Part operations where they better represent the observed feature.
4. **Preserve uncertainty while keeping construction useful.** A numeric placeholder may be introduced to keep a parametric feature or assembly constructible while measurements, interpretations or competing constraints remain unresolved. Its presence is not a claim of precision. Label it explicitly as provisional, record its selection purpose and provenance, keep it editable, and propagate provisional status only to dependent geometry/results. Revise or promote it when better evidence or an explicit design decision becomes available. A required numeric CAD value does not upgrade its evidence status; do not block unrelated modelling solely because the final value is unknown. Apply the repository [Provisional Parameter Policy](../../../../skills/provisional-parameter-policy/SKILL.md).
5. **Do not fill unknown interiors.** Do not create internal walls, passages, chambers, diaphragm clearances or phase-plug geometry without supporting evidence.
6. **Separate reconstruction questions.** Keep the as-manufactured FT17H assembly distinct from the reusable electroacoustic mechanism and from possible alternative acoustic integrations.
7. **Separate CAD validity from reconstruction validity.** A valid FreeCAD shape or successful recompute does not establish correspondence to the physical driver.
8. **Preserve reproducibility.** Keep construction scripts, generated documents, source identities, application versions and validation observations linked. A change to a construction script creates a new construction revision; it must not silently rewrite the provenance of an existing FCStd instance.

## Provisional component strategy

| Feature / component | Evidence position | Candidate FreeCAD representation | Current decision |
|---|---|---|---|
| Mounting flange | Drawing provides Ø87 outer diameter and four Ø4.5 mm holes on Ø76 mm PCD. Other details may remain image-derived. | Constrained Sketcher geometry, Pad and Pocket or equivalent native features. | First implementation target. |
| Horn-incorporating case / rolled cage | External views and drawing support portions of the envelope; detailed internal passage and wall geometry remain unresolved. | Assess constrained axial section, Part curves/BSplines, Revolution, Loft or surface/shell construction according to the evidence. | Do not select the operation or presume tractrix geometry yet. |
| Rear housing | External diameter/depth references exist; internal construction is not fully established. | Separate section-based Revolution if rotational symmetry is supported; otherwise another evidence-appropriate construction. | Keep distinct from the horn/case until physical boundaries are established. |
| Cover ring | Photographs and user's physical description identify a brushed-aluminium ring adhesively attached as a cover over three screws. | Separate body/feature using measured or source-supported geometry. | Preserve as a distinct assembly element; dimensions and adhesive details unresolved. |
| Three-screw driver-to-horn joint | Fastening role is user-described; positions are visible in photographs but not fully dimensioned. | Separate reference geometry and later fastener features if supported. | Do not confuse with the cover ring or the four outer mounting holes. |
| Driver mechanism | User identifies magnet/motor, aluminium dome diaphragm and bullet-shaped aluminium phase plug. Internal dimensions and interfaces remain incomplete. | Separate component representations only as evidence supports; retain unknown geometry explicitly. | No speculative internal solids. |

The table describes candidate representations, not confirmed manufacturing separations or final FreeCAD feature choices.

## Validation structure

Record two independent classes of validation:

- **CAD validity:** document recomputation, feature/shape validity, non-null geometry, topology checks, save/reopen persistence and script/document correspondence.
- **Reconstruction validity:** dimensional agreement with source drawings, image registration, physical measurements, component-interface correspondence and explicit treatment of unresolved geometry.

For each component, identify the source evidence, geometric interpretation, parameterisation approach, uncertainty, candidate operation and validation method before implementation.

## Initial implementation sequence

1. Revisit the source drawing and photographs and identify component boundaries and evidence quality.
2. Build the mounting flange first using constrained native FreeCAD features. This is the best-supported initial geometry and a useful test of native parametric modelling.
3. Inspect and compare the flange against the drawing, including the four outer mounting holes and their diagonal arrangement.
4. Develop the horn/cage representation separately, selecting its geometric construction only after reviewing the available profiles and views.
5. Add the rear housing, cover ring, fastening references and mechanism components as evidence supports them.
6. Preserve unresolved internal acoustic geometry as unknown rather than closing profiles through it for visual completeness.

## Deferred work

Alternative horn loadings, including longer tractrix or other flare profiles, remain future comparative possibilities. They are outside the initial stock-unit reconstruction and should be considered only after the stock geometry and its evidence-backed baseline have been established. No claim about the stock cage's exact acoustic loading or tractrix conformity is made here.

## Related records

- [FT17H investigation state](INVESTIGATION-STATE.md)
- [Evidence-to-geometry methodology](../../methodology/evidence-to-geometry.md)
- [FreeCAD construction experiment](../../drivers/fostex-ft17h/freecad/README.md)
- [External FreeCAD Scripts capability record](../../../capability-discovery/sources/freecad-scripts.md)

## Geometry and acoustic parameterisation direction

The reconstruction now has a broader documented objective: describe the stock driver's physical relationships and acoustic function, support traceable adaptations, and provide reusable methods for a future compression-driver tweeter. This does not change the current stock reconstruction or authorise a general redesign. See [Driver model architecture — geometry, physical behaviour and acoustic function](DRIVER-MODEL-ARCHITECTURE.md).

Parameterisation should connect geometric inputs to physical/acoustic descriptors where defensible. It must not turn geometric validity into acoustic validation. Keep stock configuration, adaptation candidates and future driver designs distinct. The present FT17H adaptation remains limited to the bullet profile of its existing single-piece central phase plug; retain the three supports, carrier, shared angular datum, stock horn and all other interfaces unless separately authorised and evidenced.
