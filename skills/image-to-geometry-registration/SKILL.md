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

### 3a. Constrained registration for symmetric patterns

When the images contain known repeated geometry, prefer fitting a constrained geometric model over unconstrained feature matching or a generic image-wide registration.

For a pattern with known symmetry:

1. Enumerate discrete symmetry assignments before introducing a continuous rotation parameter. For example, a four-hole square pattern has four rotationally equivalent label assignments. If an angular relationship to a second pattern constrains its phase, test the finite set of permitted assignments.
2. For each assignment, fit the simplest justified transformation. A near-orthographic planar view may need only translation and uniform scale once rotation is selected.
3. Retain all assignments whose residuals are statistically or practically indistinguishable. Do not silently choose one merely because its numerical residual is marginally smaller.
4. If the evidence contains an identifiable asymmetric feature, use it to resolve the assignment. A centre point at the pattern origin does not break rotational symmetry; it is invariant under the symmetry group.
5. Where the transformation and unknown geometry are coupled, fit them jointly rather than transferring features through a separately fitted transformation.

For example, with four known outer-hole centres on a 76 mm pitch circle and three inner holes at 120-degree spacing, fit the image scale, rotation (or discrete phase assignment), translation, inner-pattern radius and inner-pattern centre against all observed centres. The outer pattern establishes physical scale; the inner radius is then estimated in millimetres as part of the same fit. Be explicit about transformation convention: if image coordinates are pixels and model coordinates are millimetres, a mapping from model to image uses pixels per millimetre; its reciprocal is millimetres per pixel.

Do not bake concentricity into the model if it is one of the properties being investigated. Give the inner pattern an independently estimated centre offset relative to the outer pattern. Concentricity can then be assessed as a hypothesis about that offset rather than assumed by construction.

A practical low-complexity procedure is two-pass:
- First fit each visible hole boundary independently (for example, an algebraic circle/ellipse initialisation followed by geometric refinement) and retain each centre and its covariance.
- Then perform the joint constrained geometric fit against those fixed observations.
- If residuals indicate poor edge localisation, repeat the boundary fits with altered edge-selection thresholds and compare the resulting model parameters with their estimated uncertainty. This is a sensitivity check; it is not a substitute for a realistic observation-error model, especially where edge errors are correlated.

Keep residual groups separate (for example, outer reference holes and inner inferred holes) so a good aggregate fit cannot conceal a poor fit to the dimensional reference.

### 3b. Diagnostics for scale, distortion and assignment

For four known outer points there are six pairwise distances: four adjacent pairs and two diagonal pairs. Under an ideal similarity transformation, all six implied image scales agree. Compare:
- the four adjacent-pair scales with one another;
- the two diagonal-pair scales with one another;
- the diagonal-pair scales with the adjacent-pair scales.

For a square pattern with 76 mm diagonal pitch-circle diameter, adjacent-hole separation is \(38\sqrt{2}\) mm (approximately 53.74 mm), while diagonal-hole separation is 76 mm. A consistent difference between directional pair groups can indicate anisotropic scaling, perspective or lens distortion. A common scale discrepancy across all pairs cannot be attributed to imaging alone if the physical reference dimension itself is uncertain; it may instead indicate an error in the stated reference dimension. These pairwise diagnostics are correlated observations, not six independent measurements.

Inspect residual direction and magnitude against image position before escalating transformation complexity. A roughly radial residual pattern suggests lens distortion; a consistent directional pattern may indicate anisotropy or perspective. An affine or projective model should be introduced only when the residual structure and image geometry support it, not merely to reduce the residual sum.

For each discrete symmetry assignment, report its residual and whether it is distinguishable from the alternatives given observation uncertainty. Preserve a four-way, two-way or other surviving degeneracy when the evidence does not resolve it.

### 3c. Concentricity and uncertainty

If the fitted inner-pattern centre offset is \(\mathbf c=(c_x,c_y)^\mathsf T\), test the concentricity hypothesis \(H_0:\mathbf c=\mathbf 0\) using the joint covariance \(\Sigma_c\), including correlations with the other fitted parameters:

\[
D^2=\mathbf c^\mathsf T\Sigma_c^{-1}\mathbf c
\]

Under a suitable local Gaussian approximation, compare this statistic with the 95% chi-squared threshold for two degrees of freedom (5.991). State the assumptions behind the covariance and test. If the residual variance is itself estimated from a small number of residual degrees of freedom, consider an appropriate finite-sample or bootstrap assessment rather than treating the asymptotic chi-squared threshold as exact.

Failure to reject the zero-offset hypothesis does not establish exact concentricity. Report it as **“concentricity not resolved at 95% confidence”**, and, where useful, report a confidence region or an upper bound on the unresolved offset (for example, “offset not resolved beyond 0.4 mm at 95% confidence”). Do not label the pattern simply “concentric” unless the evidence and stated tolerance justify that wording.

Propagate landmark uncertainty into the fitted inner radius and centre offset. The parameter covariance should retain correlations between scale, rotation, translation, radius and centre offset. A Monte Carlo perturbation of landmark observations is a useful check where the fit is nonlinear or the discrete assignment is uncertain.

A central landmark can independently check translation and provide evidence about concentricity, but it cannot by itself distinguish rotational assignments. Only an asymmetric orientation feature shared between views can resolve that symmetry ambiguity.

A second independently acquired image can test reproducibility of the fitted inner radius and centre offset under different focus, illumination and distortion conditions. A rotated second view does not necessarily resolve a symmetry ambiguity: rotations that preserve the reference pattern's symmetry preserve the degeneracy unless an asymmetric orientation mark is visible.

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

Record uncertainty or a qualitative confidence statement appropriate to the method. Image-derived values should not imply precision beyond source resolution, line thickness, perspective and registration quality. For fitted hole diameters, retain the same caveat: although diameter is estimated independently of the centre-pattern fit, it is still affected by image scale, perspective and lens distortion, particularly away from the image centre.

When reporting a hypothesis test such as concentricity, distinguish “not resolved within the stated confidence/tolerance” from “concentric.” A non-significant result is not proof that the offset is zero.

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
