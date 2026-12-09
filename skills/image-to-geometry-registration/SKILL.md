---
name: image-to-geometry-registration
description: Reconstructs geometric relationships from multiple views, photographs, isolated component images and dimensioned drawings by identifying shared landmarks, registering coordinate frames, deriving constraints and preserving uncertainty and provenance.
version: "0.1.0"
---

# Image-to-Geometry Registration

## Purpose

Use this skill when a task includes two or more visual sources that may depict the same physical object, component, interface or feature from different views or states. This includes isolated-part photographs that can be related to an existing dimensioned drawing, assembly photographs, exploded/disassembled views, scans and image-derived observations.

The objective is not to make a photograph look dimensionally authoritative. It is to determine which geometric information can be transferred between sources, what relationships can be constrained, and what remains unknown.

This is an evidence-to-model reasoning capability, not a fixed image-processing pipeline. Apply only the steps useful to the actual evidence and question.

## Entry conditions

Before measuring or modelling:

1. Identify each source independently: file identity, origin/URL or repository path, date/revision if known, author/source where known, view or depicted assembly state, and permission/provenance status.
2. Establish which sources depict the same physical unit, design revision or nominal design. Do not assume visually similar units are identical.
3. Classify each source: dimensioned drawing, undimensioned drawing, calibrated photograph, uncalibrated photograph, scan, rendered model, direct physical observation, or other.
4. Identify the target question and required geometric adequacy. A mounting interface may need different fidelity from a diaphragm profile or acoustic surface.
5. Preserve original source assets. Work from copies or derived annotations; do not replace source evidence with marked-up images.

If source identity, design revision or object correspondence is uncertain, record that uncertainty before attempting registration.

## Registration reasoning

### 1. Find shared landmarks

Look for geometric features identifiable in more than one source, for example:

- circular flange boundaries, concentric rings and bore centres;
- mounting-hole centres and pitch circles;
- screw heads, threaded holes, slots and repeated fastener patterns;
- symmetry axes, centre lines and planar faces;
- distinctive shoulders, steps, lips, seams, terminal positions or component interfaces;
- repeated features visible in different assembly/disassembly states.

Prefer stable manufactured geometry over shadows, reflections, texture, soft edges, perspective-dependent highlights or flexible parts.

For every proposed correspondence, record:
- source A feature and source B feature;
- why they are believed to represent the same physical feature;
- confidence and alternative interpretations;
- whether the landmark is a point, line, circle, plane, edge or region;
- whether the feature is likely to have moved or changed between assembly states.

Do not silently treat a visual resemblance as a confirmed correspondence.

### 2. Establish a reference frame

Use the strongest available dimensioned or otherwise calibrated source as the reference frame when appropriate. State:

- origin and why it was selected;
- axis directions and handedness;
- plane/view associated with the frame;
- scale and its source dimensions;
- orientation convention, including angular zero and positive direction;
- any assumptions about concentricity, symmetry or coplanarity.

A circular flange centre or dimensioned hole pattern may provide a useful origin and orientation reference. If the reference drawing itself has ambiguous datums, preserve that ambiguity rather than manufacturing a precise frame.

### 3. Register other images

Determine what transformation is justified by the source:

- translation, rotation and uniform scale for a near-orthographic image;
- affine transformation only when supported by the image geometry;
- projective/homography correction for planar features photographed in perspective;
- camera calibration or 3D reconstruction only when sufficient evidence and tooling exist.

Do not use a more flexible transformation merely to force landmarks to align. Avoid registering non-planar surfaces with a single planar transform. Separate image registration from interpretation of the physical object.

Record the method, selected landmarks, transformation parameters, residual/error or qualitative fit, rejected landmarks and limitations. If no numerical registration is performed, label the result as qualitative correspondence rather than calibrated measurement.

### 4. Transfer dimensions and constraints

Once registration is adequate for the target question, distinguish:

- directly dimensioned values from a source;
- pixel/image observations;
- values derived by applying a documented scale or transformation;
- geometric relationships inferred from multiple landmarks;
- assumptions introduced to complete a CAD model;
- unresolved values.

Use multiple independent known dimensions or landmarks as consistency checks where available. If they disagree beyond expected image or drawing uncertainty, investigate perspective, distortion, source revision, non-coplanarity, line thickness, feature identification and unit variation. Do not average away unexplained disagreement.

A relationship can be more reliable than an absolute dimension. Preserve constraints such as equal angular spacing, concentricity, symmetry, shared axes, tangency, alignment or midpoint relationships even when one or more sizes remain unknown.

## Geometric constraint reasoning

When a repeated pattern is visible, determine its topology and constraints before estimating coordinates.

For example, a three-hole pattern may be represented by:
- three centres on a common bolt circle;
- equal angular spacing of 120 degrees;
- a shared centre with another known circular feature, if supported;
- a phase/orientation constraint supplied by correspondence to another pattern.

For a four-hole square/diagonal pattern, a statement that one three-hole centre lies angularly midway between two adjacent four-hole centres constrains the three-hole pattern's angular phase. The remaining two centres follow from the 120-degree spacing. Do not additionally force them onto other four-hole midpoints unless the evidence supports that stronger condition.

A general circular pattern with N equally spaced points can be expressed as:

\[
\theta_k = \theta_0 + \frac{360^\circ}{N}k,\quad k=0,\ldots,N-1
\]

\[
x_k=x_c+R\cos(\theta_k),\qquad
y_k=y_c+R\sin(\theta_k)
\]

Keep centre \((x_c,y_c)\), radius \(R\), angular phase \(\theta_0\), count \(N\) and spacing rule as separate parameters/constraints. Record which are observed, dimensioned, derived or unresolved.

Do not confuse the number of visible recesses, cover features, screw heads and actual fastening holes. Establish functional identity from direct description, source documentation or sufficiently strong physical evidence.

## Uncertainty and evidence status

Every transferred or inferred feature must retain its evidence status. At minimum distinguish:

- source-stated / dimensioned;
- directly observed;
- image-digitised;
- registered / transformed from another source;
- geometrically constrained;
- calculated / derived;
- estimated / provisional;
- physically measured;
- model-assumed;
- unresolved.

Record uncertainty or a qualitative confidence statement appropriate to the method. Image-derived values should not imply precision beyond source resolution, line thickness, perspective and registration quality.

A CAD system may require a numeric value where evidence supplies only a range or unresolved parameter. If a placeholder is necessary, mark it explicitly, make it easy to revise, and prevent it from being mistaken for a measured or drawing-stated value.

## From registration to CAD

1. Build a landmark/correspondence record before encoding inferred geometry.
2. Define the reference frame and transformation assumptions.
3. Create a parameter/constraint register with source, status, dependencies and uncertainty.
4. Represent independent physical parts and interfaces separately when this preserves meaningful relationships or supports alternative configurations.
5. Prefer constraint-driven geometry over unrelated hard-coded coordinates.
6. Link derived parameters to their source parameters where the CAD system supports explicit expressions; otherwise preserve the dependency in a calculation record and do not claim live linkage.
7. Keep original assembly, reusable mechanism and alternative integration geometry distinct.
8. Identify which unresolved parameters affect the intended use and which can be deferred.

## Validation

Validate registration and resulting geometry at the appropriate level:

- overlay or compare transformed landmarks against the reference source;
- inspect residuals and independent check landmarks not used to fit the transform;
- compare known dimensions and geometric invariants;
- check repeated-pattern count, spacing, centre and orientation;
- compare multiple views and assembly states for consistency;
- compare with non-invasive physical measurements when available;
- record CAD shape validity separately from dimensional/physical conformance.

Do not call a result independently verified if it only reuses the same image, landmarks, scale or assumptions used to derive it. Preserve the original derivation and state what additional evidence would provide independent verification.

## When to stop or ask for more evidence

Stop short of numeric reconstruction when:
- there is no defensible scale or shared landmark;
- the images depict potentially different revisions or units;
- perspective or non-planar geometry makes the chosen transform invalid;
- landmark identity is ambiguous;
- image quality cannot support the required precision.

In those cases, preserve qualitative relationships, list the missing evidence and propose the least intrusive next observation or measurement. Do not request disassembly until a model-led gap analysis shows that decision-relevant information cannot be obtained non-invasively and a unit-specific measurement plan is prepared.

## Required output of a meaningful application

Create or update records that make the reasoning reproducible:

- source inventory and provenance;
- landmark correspondence table or annotated reference;
- coordinate-frame and registration method;
- constraints and equations;
- parameter register with status/uncertainty;
- derived calculation record, including inputs, units, precision and verification;
- affected CAD features and dependencies;
- unresolved questions and next useful evidence.

Link these records from the relevant investigation state. Do not leave important geometric inference only in chat or in an unreferenced annotation.
