# Investigative sufficiency: bounded comparison and reconstructability

_Status: provisional working orientation, 2026-12-02_

## Purpose

An instruction to remain open to observation must not become an obligation to pursue an exhaustive account of everything that could possibly be observed. The investigation itself has an observational position, purpose and scope; it therefore needs a sufficiency constraint.

Sufficiency is not completeness. It identifies what must be available for a stated purpose to proceed meaningfully, while leaving unexamined terrain unclaimed rather than declaring it irrelevant.

## Distinct sufficiency questions

Three questions are currently useful. They overlap, but should not yet be treated as a fixed hierarchy, nested taxonomy or mandatory record structure.

- **Comparison sufficiency:** What must be held available or controlled for a particular comparison between projections to be meaningful, and what conclusions can that comparison support?
- **Reconstructive sufficiency (RSR):** What distinctions, relationships, evidence, provenance and conditions must remain available for a relevant projection—or a transition between projections—to be reconstructed?
- **Investigative sufficiency:** What is sufficient for the current traversal to make meaningful progress from its stated observer position and purpose, without claiming to have exhausted the terrain?

Comparison sufficiency is local to a comparison. Investigative sufficiency concerns the scope and purpose of the current investigation, which may itself be a comparison. RSR is a preservation question: it asks what must remain available for reconstruction. These questions can inform one another, but their exact relationship remains open to observation in application.

## Relationship to lineage

TLR and RSR address different preservation pressures:

- **TLR** preserves the path and conditions through which a projection or stabilisation became possible.
- **RSR** preserves what must remain available for a relevant reconstruction.

Neither substitutes for the other. A sufficient reconstruction of a projection does not necessarily preserve the path by which it emerged; a detailed lineage does not necessarily preserve enough information to reconstruct the projection.

The required degree of lineage and reconstruction is itself purpose-dependent. Do not preserve every historical detail by default, and do not compress away a distinction whose loss would prevent the intended reconstruction or informed re-entry.

## Bounded comparison

A comparison protocol is a bounded investigative sufficiency condition, not an exhaustive specification of what may be observed.

For a particular comparison, it can be useful to make visible:

- the question and observer position;
- the projections being compared and their relevant premises;
- the objective and criteria against which the comparison is made;
- the interfaces or relationships deliberately held constant;
- the relationships or conditions changed by the perturbation;
- the evidence needed to support the intended comparison;
- the limits of the comparison, including what it is not testing;
- uncertainties that prevent a stronger conclusion.

These are prompts for judgement, not a mandatory checklist. The relevant items depend on the comparison. An interface contract may be invariant within one comparison without being invariant across the investigation. A perturbation may expose a relationship that had previously been implicit; that relationship becomes a candidate for explicit distinction when treating it as implicit conceals something material. It does not follow that every relationship must become an independent segment.

A comparison supports only claims within its stated sufficiency boundary. If it exposes something outside that boundary, this may create a new pressure and motivate another traversal. It does not retrospectively invalidate a properly bounded result.

## Co-equal projections and reduction

Alternative projections remain co-equal branches unless a reduction is demonstrated within a stated scope and against explicit criteria. Co-equality does not require permanent incommensurability; nor does it imply that every projection must be compared on every possible dimension.

A comparison may establish that one projection is preferable for a particular objective, or that one can be reduced to another under specified conditions. Such a finding does not silently establish universal superiority or erase the distinct physical premises of the projections.

Preserve the premise and the negative space of a perturbation: what it changed, what it held constant, and what it was not intended to test. This allows a later observer to interpret the result without inflating its scope.

## Sufficiency in operation

A useful working question is:

> Given the current observer position and purpose, what must remain visible or available for this traversal to proceed meaningfully, and what would be an unsupported claim beyond that boundary?

The answer may be revised when observations, perturbations or reconstruction reveal that the current boundary conceals a material relationship. Revision does not mean the earlier boundary was necessarily defective; it may have been sufficient for the earlier purpose and insufficient for the newly visible one.

Sufficiency should therefore be treated as an explicit, revisable judgement—not as a universal completeness test, a permanent closure of the investigation, or a demand to document everything.

## Application to the open-baffle investigation

The present engineering objective is not to define every possible open-baffle architecture. It is to make a bounded model projection sufficiently explicit that it can be simulated, inspected and challenged, and to preserve enough context to understand what the simulation can and cannot establish.

The first useful engineering traversal can therefore be narrower than the overall design ecology. It can begin with an analytically tractable closed radiator to validate the solver's acoustic boundary-value and field-evaluation path, then move to a single-driver finite open-baffle dipole to test two-sided radiation and edge diffraction. Neither case establishes the adequacy of the full three-way system model or settles the eventual architecture. Each answers a bounded validation question and exposes the next relevant limitation.

The existing [initial continuous-baffle model baseline](design/initial-model-baseline.md) remains a candidate system projection. Its geometry, source data and solver assumptions are not yet sufficiently established to claim that a complete-system simulation is ready. The next work should identify the smallest physically meaningful validation case and the evidence required to interpret it, rather than expanding immediately into an exhaustive model of the entire design space.
