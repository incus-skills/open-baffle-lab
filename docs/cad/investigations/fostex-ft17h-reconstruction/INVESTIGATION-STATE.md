# FT17H CAD reconstruction — investigation state

_Status: modular component builders and the complete FT17H assembly are implemented. The latest optional station-defined diaphragm-meridian BRep smoke failed under pinned Debian Testing / FreeCAD 1.1.3+dfsg-3; diagnostic instrumentation has been added but is not yet revalidated. Drawing/physical conformance and local interactive GUI inspection remain separate open gates._  
_Last reconciled with repository: 2026-12-26_

## Objective

Develop an inspectable, editable FreeCAD representation of the Fostex FT17H from available drawings, photographs and (if justified) physical measurements. Preserve the distinction between the as-manufactured assembly, its reusable electroacoustic mechanism, and alternative acoustic integrations.

The CAD model is also a measurement-planning instrument: it should expose unknowns and identify what needs to be measured before any decision to disassemble a physical driver. The eventual use of the mechanism is open. Candidate configurations include retaining the original horn, using the mechanism with a custom horn, or investigating its integration into the open-baffle design. These choices depend on mechanical characterisation and acoustic simulation/measurement; none is selected or validated here.

## Relationship to project state

This is a scoped investigation within the wider Open Baffle Lab project. It does not define the project or settle a universal CAD document structure. Root PROJECT-STATE.md remains authoritative for project-wide understanding; root PROGRESS.md remains the shared chronology.

## Current working position

### Current working position — 2026-12-26

PR #64 remains open/draft on `investigation/ft17h-modular-assembly`, stacked on PR #62. No merge or rebase has been performed. Root `PROJECT-STATE.md` and `PROGRESS.md` remain shared integration records and have intentionally not been changed on this unintegrated branch.

#### Modular assembly and mechanical stack

The current physical front-to-rear order remains:

`horn -> phase-plug ring -> cardboard dome/voice-coil carrier -> dome -> voice coil -> motor face`.

The three concealed motor screws retain the user-confirmed rear-entry orientation: heads bear on the rear-facing motor-plate side and shanks extend forward (-Z) through the motor face toward the front acoustic stack. Their identity, thread and substrate engagement remain provisional. The drawing-governed horn-mouth-to-rear-case distance remains 49.5 mm, with 0.1 mm calculated horn projection; the earlier 1.0 mm value is superseded.

The component builders remain the source of geometry; generated FCStd documents are validation artefacts. Complete-driver and motor/phase-plug exploded placements remain presentation-only and distinct from assembled physical placements.

#### Phase-plug bullet and image evidence

The FreeCAD phase-plug builder now constructs its visible bullet from the progressive power-law meridian rather than the former straight cone. The user approved alpha=2 as an initial visual scaffold on 2026-12-26; it is explicitly a provisional model choice, not a measured stock profile or acoustically optimal value. The 3.0 mm nose transition, 4.0 mm cylindrical barrel, 7.0 mm total length and 4.2 mm maximum radius remain scaffold dimensions. The builder samples the nose into an interpolated BSpline meridian and revolves it with the existing barrel; the three radial supports, carrier, +Y support datum and assembly placements are retained. Exact-head FreeCAD BRep/assembly validation and local GUI inspection are pending.

The 2026-12-20 installed photograph now has a first projective registration using the four drawing-defined Ø76 PCD flange-hole centres. A second oblique Library image provides a separate qualitative projection of the nose and broader barrel region. Neither image provides camera/depth calibration or confirmed cross-view correspondences, so neither supports a metric axial meridian, tip curvature or barrel length. The next evidence gate is a near-side-on view with a scale/known dimension or a physical measurement; do not infer a 3D profile from the flange-plane-equivalent traces.

#### Diaphragm meridian option and current CI failure

The spherical-cap dome remains the default profile model. The optional `meridian_spline` path uses editable normalized stations; its inner meridian is a radial scaling of the same depth curve, explicitly not a constant-thickness normal offset. These stations are provisional and are not measurements from the generic diaphragm example.

The latest recorded executable source/test head before diagnostics was `94845001509281108d6468e53d0d3fd59b185566`. Debian Testing / FreeCAD `1.1.3+dfsg-3` run [#50517613769](https://github.com/incus-skills/open-baffle-lab/actions/runs/50517613769) passed the pure-Python suite (**90 passed, 6 subtests passed**) but failed the dedicated spline BRep smoke at `Part.Face(section_wire)`: the sorted wire was closed, but the face was invalid. Later motor, cover, horn/phase-plug and full-assembly stages were skipped. The failure is confined to the optional spline path; it does not invalidate the default spherical-cap branch.

A degenerate/tangential apex closure is a plausible explanation, not an established diagnosis. Diagnostic-only commit `67065579d5b2b8ab14cdfaac9765c033334bb03b` adds wire/edge/face topology reporting to the failure path. No workflow run was returned for this GitHub-app-authored commit, so it remains unvalidated. Do not rerun #505176 as if it tested the diagnostic commit; that run checks out the older `948450...` SHA. A fresh pinned FreeCAD run must check out the diagnostic commit before any geometry correction is selected.

The older successful run #50092953711 and artifact #17133504180 validate only the earlier December 17 implementation. They are historical baseline evidence, not current validation of the later angular-registration and diaphragm-spline changes.

#### Acoustic model boundary

The stock horn remains the existing tractrix approximation. The Geddes constant-directivity waveguide is retained as a possible investigative perturbation, not a replacement for the stock horn. The phase-plug passage-area descriptor is an ideal axisymmetric analytical aid and does not account for support blockage, full 3D wavefront behaviour or measured acoustic performance. No acoustic simulation or physical measurement is claimed.

#### Operational status and next bounded action

The repository-mandated Skillselion FreeCAD Scripts skill and its geometry/shapes, scripting-fundamentals and parametric-objects references were consulted before the diagnostic source edit. No local FreeCAD runtime or Neko MCP is available in this session; local GUI appearance, FCStd inspection and visual assembly conformance remain unverified.

Next: obtain a fresh pinned FreeCAD CI run on diagnostic commit `67065579d5b2b8ab14cdfaac9765c033334bb03b`; inspect the wire/edge/face diagnostics; correct the optional spline topology without weakening assertions or promoting provisional dimensions. Then return to the bullet profile only when an independent depth cue or physical measurement is available.

See the [2026-12-25 continuation](continuation/2026-12-25-installed-phase-plug-flange-plane-registration.md), [2026-12-19 parameterised phase-plug acoustic model](continuation/2026-12-19-parameterised-phase-plug-acoustic-model.md), and [2026-12-20 installed phase-plug silhouette trace](continuation/2026-12-20-installed-phase-plug-silhouette-registration.md) for the detailed records.

### Previous validated implementation baseline — 2026-12-17

The investigation has advanced beyond the original constrained-flange and image-led placeholder stage. The repository now contains independently parameterised component builders, a top-level FT17H assembly composition, named reversible exploded presentations and headless FreeCAD smoke/contract tests. The builder source remains authoritative; generated FCStd files are validation artefacts.

- **Runtime:** routine push/PR CI uses the pinned Debian Testing-derived GHCR image with FreeCAD `1.1.3+dfsg-3`. Devuan Freia is an optional manual compatibility path, not a required gate.
- **Validated CAD source:** `4e269ba5aa9cda0b6ed27223a190e4face0f21dd`, passed exact-head Debian push run [#49977425809](https://github.com/incus-skills/open-baffle-lab/actions/runs/49977425809).
- **Validated documentation head:** `4b4257b800d7943c5b0023ea2c80f9d97a557010`, passed all 15 Debian PR CI steps in exact-head run [#49980722868](https://github.com/incus-skills/open-baffle-lab/actions/runs/49980722868). Subsequent commits on the branch add only continuation/index and current-state documentation after that passing head; no CAD source, tests or workflow changed.
- **Exact-head artifact:** [#17081509764](https://github.com/incus-skills/open-baffle-lab/actions/runs/49980722868/artifacts/17081509764), SHA-256 `c97857dd06446c0bcd6999ab92f008584660b25388aecac57bce985ae2ac28f5`, downloaded and inspected. It contains six FCStd documents, five JSON reports, the Debian image manifest and OCCT library inventory.
- **Assembly evidence:** 26 direct assembly members and 26 persisted members; 23 solid-bearing objects; 20 complete-driver exploded moves; three independently exploded concealed motor fasteners. Detail switching and assembled/exploded save-reopen/restoration checks passed.
- **Axial datum:** the operator-selected 49.5 mm horn-mouth-to-rear-case surface distance governs; the calculated projection beyond the cover rear reference face is 0.1 mm. The former 1.0 mm projection is superseded history.
- **Still unresolved:** physical cover underside/seat/attachment and wall thickness; the 0.5 mm return remains provisional. CI BRep intersections are diagnostics, not physical fit or bond acceptance.
- **Still unobserved locally:** interactive FreeCAD GUI/Neko inspection of the exploded views. Headless persistence and placement checks do not establish visual quality or the user's local GUI behaviour.

See the current [continuation index](continuation/README.md), [assembly architecture](../../drivers/fostex-ft17h/freecad/assembly/README.md), [component inventory](../../drivers/fostex-ft17h/freecad/assembly/component-inventory.md), and [cover section record](../../drivers/fostex-ft17h/aluminium-cover-section.md) for the detailed evidence and scope.

### Source evidence

The user's Library folder `/fostex_FT17H` contains the dimension drawing `fostex_FT17H.png` and four photographs `fostex_ft17h-ldsound.ru-1.jpg`, `-3.jpg`, `-4.jpg` and `-5.jpg`. All five images were inspected on 2026-12-09.

The drawing visibly states Ø87 flange, 4 × Ø4.5 holes, Ø76 PCD, Ø65 front horn/waveguide reference diameter, Ø62.5 rear housing, and 38.5 / 49.5 depth dimensions. The four-hole arrangement is diagonal. See the model-input inventory for source status and datum caveats.

The photographs show assembled front geometry and several disassembly states, including a detached ring and exposed driver components. The user's direct physical description clarifies that the case incorporates the horn; a brushed-aluminium ring is adhesively attached as a cover over three screws; those three screws secure the driver assembly to the horn. The driver internals comprise a magnet/motor, an aluminium dome diaphragm and a bullet-shaped aluminium phase plug. The photograph `fostex_ft17h-ldsound.ru-4.jpg` reveals the screw locations, but does not dimension them. The user's description establishes their fastening role; exact positions, axes, thread details and joint geometry remain to be measured or otherwise established. The photographs do not provide scale-calibrated dimensions for internal geometry.

The Library originals are not yet present in this Git repository. A clean clone cannot independently inspect them until the source assets are committed or otherwise made available through a durable repository-accessible source reference. Check redistribution provenance/permissions before committing third-party photographs.

### Cross-source image correspondence

Four newer Library images isolate the phase plug, the exposed drive with phase plug, the exposed drive without phase plug, and the front case/horn with its three driver-to-horn fixing locations exposed. The user identifies landmark correspondences between these isolated views, the earlier physical-unit photographs and the dimensioned manual drawing.

The drawing front view shows three small central rectangular/sector-like features at nominal 120° spacing. A prior raster estimate of ~7.1 mm radius describes those small central features, not the three larger-radius driver-to-horn fixing screws visible in the exposed front-case photograph. Their physical role is unresolved; the earlier interpretation of them as the photographed fixing screws is superseded. The photographed fixing screws form a separate pattern at approximately 24.7 mm radius by first-pass registration against the drawing's Ø76 mm flange PCD. The drawing still establishes the shared nominal acoustic/flange centreline, but it does not dimension the photographed three-screw pattern. Preserve the small central features and the photographed fixing pattern as separate geometries with separate provenance.

This is an instance of a general capability now documented in [Image-to-Geometry Registration](../../../../skills/image-to-geometry-registration/SKILL.md). Agents should look for shared landmarks across source images and dimensioned drawings, transfer only justified geometric constraints, and keep observed, user-identified, registered, derived and unresolved information distinct.

### CAD and tooling

- FreeCAD 1.1.3 was used with the Neka FreeCAD MCP add-on in earlier workflow exploration. The initial macro-to-FreeCAD experiment was subsequently run by the user in the FreeCAD GUI.
- The user-proposed `build_ft17h_envelope.FCMacro` experiment creates a closed revolved external-envelope proxy, four outer mounting-hole cuts and a separate three-marker inner fixing reference sketch. The macro was already present in the repository; the revolved profile was proposed to test the macro-to-3D workflow, not as the definitive reconstruction strategy.
- The user generated and supplied an FCStd document. The macro remains the reproducible construction source for that experiment; the generated document is its inspectable instance. The FCStd is not committed to the repository.
- The user reported that `EnvelopeRevolution` and `OuterMountingHolePocket` both exist, expose non-null shapes and return `True` from `Shape.isValid()` in FreeCAD 1.1.3. This is limited CAD shape-validity evidence, not proof of dimensional fidelity or physical reconstruction validity.
- A separate close-and-reopen persistence check has not been recorded. Outer-hole dimensional/through-cut correspondence, full silhouette comparison and physical conformance remain distinct checks.
- The external `github/awesome-copilot#freecad-scripts` skill and five bundled references were inspected on 2026-12-10. They make constrained Sketcher geometry, Part curves/surfaces, lofts, BSplines, topology inspection and parametric objects visible as possible approaches. Generic examples have not all been validated in the installed environment.
- The agreed next direction is an evidence-led, component-oriented reconstruction. See [modelling strategy](MODELLING-STRATEGY.md) and the [2026-12-10 continuation trace](continuation/2026-12-10-freecad-approach-reassessment.md).

### Geometry and configuration scenario

The model-input inventory records drawing dimensions and clearly separated estimated placeholders. Keep the horn-incorporating case, brushed-aluminium adhesive-attached cover ring, three-screw driver-to-horn joint and driver assembly independently identifiable. Within the driver assembly, distinguish the magnet/motor, aluminium dome diaphragm and bullet-shaped aluminium phase plug. Do not treat the cover ring as the fastening mechanism, conflate the horn/case with the driver internals, or invent undocumented dimensions and interfaces.

The reconstruction has three linked but distinct concerns: (1) as-manufactured reconstruction, (2) electroacoustic mechanism characterisation independent of the original housing/horn, and (3) alternative acoustic integration. Candidate alternatives include a custom horn and possible open-baffle integration. Their feasibility depends on measured/simulated driver behaviour and on understanding the mechanism's acoustic termination; they are not design decisions at this stage.

The CAD model should expose unresolved parameters and drive a measurement plan. The user has physical units but prefers not to disassemble one without an advance list of missing dimensions and observations. Capture non-invasive assembly-state evidence first, then identify which unknowns are decision-critical before preparing any disassembly procedure.

The outer mounting-pattern calculation is preserved in the driver calculations directory. Its Ø76 PCD input and diagonal four-hole arrangement have been visually checked against the drawing. The derived centres have not yet been inspected in FreeCAD.

The new [axial profile and mounting-pattern specification](../../drivers/fostex-ft17h/axial-profile-and-mounting-pattern.md) resolves the drawing's axial dimension endpoints: 38.5 mm runs from the flange rear face to the rear-most face; 49.5 mm runs from the raised horn-top reference plane to the same rear-most face. The difference is 11.0 mm. It also records the separate inner three-feature pattern and an initial raster-derived axial silhouette. Flange thickness and profile transition stations remain approximate; the exact dimensioned axial relations are preserved separately from those placeholders.

## Completed in this investigation record

- Created a provisional CAD documentation entry point and task route.
- Preserved the earlier FT17H geometric input transcriptions and placeholder assumptions.
- Inspected the original Library dimension drawing and four disassembly/appearance photographs.
- Checked the drawing callouts and diagonal mounting pattern against the original dimension image.
- Formalised the four-hole mounting-pattern calculation and identified CAD verification steps.
- Interpreted the 38.5 mm and 49.5 mm dimension endpoints from the side-view extension lines.
- Digitised the three inner fixing-feature centres from the drawing front view as a provisional 120° pattern, keeping its radius and feature geometry explicitly image-derived/unresolved.
- Created a parameterised axial-profile and mounting-pattern specification for the first FreeCAD envelope.
- Distinguished existing published chart calculations/observations from CAD geometric calculations.
- Authored and executed the first macro-to-FreeCAD envelope workflow experiment; the user reported valid, non-null shapes for the Revolution and final Pocket features.
- Preserved the generated FCStd as a local artefact and the repository macro as its construction source; neither is treated as the definitive component-oriented reconstruction.
- Inspected the external FreeCAD Scripts skill and used its affordance inventory to reassess the modelling strategy.
- Agreed and documented an evidence-led, component-oriented modelling direction, with constrained native modelling of the mounting flange as the proposed first implementation.

The macro experiment has produced a CAD proxy, but the definitive component-oriented FT17H reconstruction has not yet been built. Shape validity does not establish dimensional correspondence or physical conformance.

## Open questions and dependencies

1. Revisit the drawing and physical-unit photographs to establish evidence-backed component boundaries for the horn-incorporating case/rolled cage, rear housing, cover ring, three-screw joint and driver mechanism.
2. Verify the coordinate convention and drawing-derived flange dimensions before constructing its constrained sketch.
3. Determine the appropriate native Sketcher/PartDesign feature sequence for the flange and validate it against the drawing.
4. Reassess the rolled cage/case representation from the available views. Revolution, constrained section curves, BSplines, lofts or surface/shell approaches remain candidates; no tractrix profile is presumed.
5. Resolve the outer mounting-hole positions and through-cut in the generated experiment by explicit geometric inspection; record the separate save/reopen check.
6. Compare image-derived axial profile stations and inner-pattern radius with higher-resolution or registered evidence; retain their provisional status until checked.
7. Annotate the additional screw locations visible in `fostex_ft17h-ldsound.ru-4.jpg`; establish coordinates, axes and functions only to the level supported by evidence.
8. Check provenance and redistribution permissions; decide whether original drawing and photographs can be committed or otherwise referenced durably for clean-clone reproducibility.
9. Continue the non-invasive measurement register and identify which unknowns are decision-critical before any disassembly.
10. Preserve source identity, macro revision/hash, FreeCAD version, generated document identity, construction output and validation evidence for each subsequent model instance.

## Current next useful action

The next local observation is interactive inspection of the existing complete-driver and motor/phase-plug detail exploded presentations in FreeCAD 1.1.3. Confirm that the views are visually legible, components separate in the intended directions/order, no presentation offsets obscure interfaces, and switching/restoration behaves as expected in the user's GUI. Record the actual local FreeCAD version and whether the document was saved/reopened; do not infer this from hosted CI.

The next evidence-gated reconstruction task is the aluminium cover's underside/seat/bond interface. Obtain an edge-on or underside photograph of the loose annulus, a manufacturer section, or direct physical measurements before changing its builder. Keep the existing 0.5 mm return provisional and retain the 49.5 mm horn-mouth-to-rear-case datum. Do not treat diagnostic BRep common volumes as physical contact or fit acceptance. The original constrained-flange macro remains a historical construction step, not the current next action.

## Continuity pointers

- CAD workspace entry: docs/cad/README.md
- FT17H driver record: docs/cad/drivers/fostex-ft17h/README.md
- Model inputs: docs/cad/drivers/fostex-ft17h/model-input-inventory.md
- Axial profile and mounting-pattern specification: ../../drivers/fostex-ft17h/axial-profile-and-mounting-pattern.md
- FreeCAD construction macro and validation checklist: ../../drivers/fostex-ft17h/freecad/README.md
- Measurement and access plan: measurement-plan.md
- Calculation record: docs/cad/drivers/fostex-ft17h/calculations/mounting-pattern.md
- Continuation directory: continuation/README.md
- Modelling strategy: [MODELLING-STRATEGY.md](MODELLING-STRATEGY.md).
- Latest continuation trace: [2026-12-10 — constrained flange implementation](continuation/2026-12-10-constrained-flange-implementation.md). This is a trace of the current work unit, not a verbatim transcript.


## Current image-led reconstruction position — 2026-12-10

The user has now supplied a second visual source for the assembled unit, `fostex_ft17h-ldsound.ru-1.jpg`, and an isolated phase-plug source, `fostex_ft17h-phase-plug.jpg`, both in the Library folder `/fostex_FT17H`. They remain external to the repository.

The assembled photograph provides registration landmarks (flange perimeter and four outer mounting locations) and distinguishes the Ø65/Ø44 aluminium cover boundaries, the raised horn-mouth rim, recessed passage and central phase-plug assembly. The horn-mouth rim is proud of the cover; do not merge those surfaces or identify the cover's Ø44 inner boundary as the acoustic mouth.

The user supplied Ø44 mm cover ID, Ø65 mm cover OD and 11.5 mm combined cover-plus-flange axial thickness. A rough drawing-scale interpretation suggests a flange thickness near 4 mm, but this is provisional until the bevel/cover axial surfaces and physical stack datums are reconciled. Do not change the macro's 3.0 mm Pad yet.

The four outer holes are drawing-defined Ø4.5 mm through holes and are physically counterbored for non-tapered screw heads. Counterbore existence is observed; diameter and depth remain image-estimated/unresolved pending registration. Do not infer a fastener standard.

The isolated phase-plug image shows a bullet, three radial supports and an outer carrier/ring. Represent these as independently identifiable parametric features even when dimensions are estimated. The model is also a measurement-planning instrument: an estimated feature is a useful placeholder, not a reason to omit the feature. Keep values editable, mark provenance/status/uncertainty, propagate provisional status to dependent geometry, and derive a measurement list from unresolved parameters.

Earlier raster estimates (phase-plug boundary 16.8 mm, throat boundary 19.2 mm, and apparent 43.0 mm mouth) are not established dimensions. The 43 mm circle may instead be the Ø44 mm cover ID. A circular tractrix depth of about 11.8 mm is conditional on unconfirmed 43/19.2 mm diameters and is not a validated FT17H depth. The earlier area-equivalent-annulus depth is withdrawn as a horn-depth estimate. Keep a tractrix profile as a separate hypothesis, not as the asserted stock profile.

For registration, use the flange plane as the primary plane in the oblique assembly photograph. A single planar correction cannot remove parallax between the flange, cover, raised mouth and recessed throat. Register each depth level separately, use the orthographic drawing for axial constraints, and report landmark residuals/uncertainty. The isolated phase-plug photograph is useful for topology and correspondence, not a dimensioned source.

The next implementation is a separate parametric phase-plug assembly (bullet, three supports, carrier), with provisional parameters and an exposed measurement register. Position it provisionally relative to the throat and derive the annular passage from independently represented boundaries. Preserve the horn wall as an alternative profile family, including tractrix as a testable candidate.

See [the 2026-12-10 image-evidence continuation](continuation/2026-12-10-image-evidence-and-placeholder-modelling.md).


## Drive-unit internal registration — 2026-12-10 (revised 2026-12-11)

The user identifies the three fixing holes visible in `fostex_ft17h-bare-drive-with-phase-plug.jpg` as corresponding to the three hidden front-case fixing locations derived from the drawing and exposed-case photograph. The drawing establishes the nominal shared centreline for these inner fixing positions, the four outer mounting holes and the acoustic features. The same view locates the phase-plug assembly relative to those drive-unit landmarks.

The companion `fostex_ft17h-bare-drive-without-phase-plug.jpg` exposes the central dome/voice-coil carrier registration indentation and the magnetic-gap boundaries. The nominal 16 mm voice-coil dimension is not yet a direct local image calibration: the exact diameter convention and visible corresponding feature are unresolved. Measure both gap boundaries independently from the common centre. The typical 0.15–0.25 mm former-to-pole-piece radial clearance is external engineering context, not an FT17H specification; do not infer the other-side clearance or either gap diameter from it.

A reference-only FreeCAD macro and evidence record have been added:
- [Drive-unit registration specification](../../drivers/fostex-ft17h/drive-unit-registration.md)
- [Drive-unit registration macro](../../drivers/fostex-ft17h/freecad/build_ft17h_drive_unit_registration.FCMacro)

The macro originally used the ~7.1 mm central drawing-feature radius for the three photographed fixing landmarks; that association is now corrected. The macro's fixing landmarks use the first-pass photographed pattern radius of ~24.7 mm and phase ~281°, while the separate ~7.1 mm central drawing feature remains unresolved. The Ø16 mm circle is a candidate comparison annotation, not a validated coil diameter; other scaffold circles are not physical estimates.

The nominal drawing datum is shared; image-registration transforms must still retain measured centre/rotation residuals rather than suppressing them. The phase-plug centre can then be transferred from the drive-unit frame into the front-case frame. Axial placement remains a separate unknown. This registration increment precedes further bullet/horn-passage refinement.


## Drive-unit registration macro execution

The user confirms that the earlier registration macro runs in FreeCAD and displays three equally spaced screw-hole landmark markers plus concentric construction references. That earlier macro used a 7.1 mm fixing-pattern radius; this is now superseded by the corrected ~24.7 mm photographed fixing-pattern radius. The macro's construction/selectability report does not validate dimensional calibration or physical conformance.

## Shared nominal centreline and voice-coil-gap interpretation — 2026-12-11

Review of `fostex_FT17H.png` changes the status of the concentricity relationship. The drawing strongly indicates one nominal centreline shared by the four-hole flange mounting pattern and the acoustic geometry (throat, mouth and central phase-plug axis). The photographed three-screw driver-to-horn fixing pattern is also approximately centred on this axis, but its radius is established from photographs rather than a drawing callout. Adopt the flange/drawing centre as the primary XY datum. Model these features nominally concentric; retain photograph-derived centre offsets and per-landmark residuals as inspection quantities, not as independent nominal offsets. The drawing indicates intended nominal geometry but does not specify manufacturing tolerances.

The nominal 16 mm voice-coil dimension is not yet a valid image calibration because the exact physical diameter convention and corresponding visible image boundaries are unresolved. Measure the inner and outer magnetic-gap boundaries separately from the common datum. Keep the former-to-pole-piece clearance range of 0.15–0.25 mm as external typical engineering context only, not an FT17H-specific value. Former wall thickness, winding radial build and opposite-side clearance remain unknown. Front-view registration still does not establish axial placement.


## Three-screw image registration and diameter perturbation — 2026-12-11

The user requested a direct comparison of the central annular gap region against the three fixing screws, rather than relying on generic voice-coil clearance assumptions. The ferrofluid topic is explicitly out of scope for physical-unit CAD modelling.

A first-order pixel registration was performed using:
- the three rear-drive fixing screw centres in the without-phase-plug photograph;
- their user-identified corresponding three front-case fixing locations;
- the four outer flange mounting holes in the front-case photograph, calibrated from the drawing's Ø76 mm PCD.

Manual first-pass coordinates and calculations are preserved in [the screw-pattern registration trace](continuation/2026-12-11-screw-pattern-registration-and-coil-diameter-test.md). The resulting rear-drive scale estimate is approximately 6.72 px/mm. The central inner opening is approximately 12.2–13.1 mm; the outer boundary of the visible annular feature is approximately 16.7–17.3 mm.

This first-order comparison does not support 25 mm as the diameter of either selected central boundary. The approximately 17 mm outer boundary is closer to 16 mm, but the image does not yet prove that this edge is the voice-coil former or winding boundary. The owner-manual phrase “16 mm horn tweeter” is not an explicit voice-coil specification. Solen's product listing explicitly says 25 mm voice-coil diameter, so a source conflict remains. Keep 25 mm as a conflicting secondary-source claim and 16 mm as a candidate feature correspondence, not as validated physical voice-coil geometry.

The three-point circle fits and manual landmark selections are first-order only; a higher-confidence transform, explicit per-landmark residuals and fitted circle/ellipse edge measurements remain necessary. No solid dimensions were changed. No ferrofluid properties or volume are included.


## Corrected three-screw registration — 2026-12-11

A closer source-image/drawing comparison corrected the first-pass association between the small central three-part drawing feature and the three larger-radius fixing screws visible in the photographs. They are not the same feature. The ~7.1 mm drawing-raster radius must not be assigned to the photographed three-screw fixing pattern; the physical identity of the small central drawing feature remains unresolved.

Manual first-pass circle radii are ~126.8 px for the three exposed front-case fixing locations, ~177.0 px for the corresponding rear-drive screws, and ~195.1 px for the four outer flange mounting holes. Anchoring the latter to the drawing's Ø76 mm PCD gives ~5.13 px/mm in the front-case image, a photographed screw-pattern radius of ~24.7 mm, and a transferred rear-drive scale of ~7.16 px/mm. At this corrected scale, the rear-drive inner opening is ~11.2–12.3 mm and the outer annular boundary ~15.6–16.2 mm.

This remains a first-order manual registration: the similarity fit has ~10 px RMS landmark residual, while an affine transform through three point pairs has no independent residual degrees of freedom. Perspective and edge-selection uncertainty remain. The result continues to reject 25 mm as the diameter of either selected central boundary, while the outer annular edge is close to 16 mm; its correspondence to the actual former/winding remains unresolved. See the corrected calculation in [the screw-pattern registration trace](continuation/2026-12-11-screw-pattern-registration-and-coil-diameter-test.md).

The registration macro's three fixing landmarks are now specified at an image-derived radius of ~24.7 mm and provisional phase ~281° in the adopted front-view frame. The ~7.1 mm feature remains separate and unresolved. No FreeCAD solid dimensions changed; ferrofluid remains out of scope.


The radial edge pass centres the annular feature near (233.6, 201.2) px and finds median radii ~47.6 px and ~57.8 px for the inner and outer transitions. These are image-edge estimates affected by reflection/illumination, not metrology. The previous 11.2–12.3 mm inner-opening estimate is superseded. The outer edge remains close to 16 mm and far below 25 mm; physical coil-edge correspondence is still unresolved.


## Phase-plug image registration — 2026-12-11

The with-phase-plug photograph has been registered at first order using the corrected ~24.7 mm drive-unit fixing-pattern radius. Three fixing screw centres are approximately (185, 29), (73, 232), and (312, 226) px; the terminal-strip fastener is excluded. Their circumcentre is ~ (190.9, 164.6) px and radius ~135.8 px, giving ~5.50 px/mm for this 356 × 348 px image. The central carrier/ring appears centred near (193–195, 163–165) px and the phase-plug/bullet axis near (194–196, 158–161) px. These are manual visual estimates; the apparent ~0.4–0.8 mm carrier and ~0.6–1.1 mm phase-plug offsets from the screw-circle centre are not evidence of physical eccentricity because perspective, occlusion, reflection and non-coplanar features remain unresolved. Retain the common drawing-derived centreline as nominal CAD datum and record image centres as independent residual observations. No solid dimensions changed. See the phase-plug section in the [screw-pattern registration trace](continuation/2026-12-11-screw-pattern-registration-and-coil-diameter-test.md).


## Cross-view centre check — 2026-12-11

The two rear-drive photographs have been compared with a three-pair affine transform from the corresponding fixing screws. It maps a visually selected phase-plug axis near (195,163) px to ~ (239.6,201.7) px in the without-phase-plug image, versus the radial-pass annular centre ~ (233.6,201.2) px. The ~6 px (~0.8 mm) mismatch is not a physical eccentricity finding: the affine fit is exactly determined by three pairs, and the phase-plug axis pick is uncertain. A SIFT/RANSAC homography did not produce adequate central-assembly inliers and was rejected. Retain the mismatch as a registration residual; do not change the nominal centreline or solid geometry. See the cross-view affine check in the [dated registration trace](continuation/2026-12-11-screw-pattern-registration-and-coil-diameter-test.md).


## Front-case axial reference scaffold — 2026-12-11

Following merge of PR #61, the next modelling step is a reference-only axial sketch for the horn-incorporating front case. The new macro places the drawing-stated Ø87 mm flange outside reference and Ø65 mm front horn/waveguide reference diameter in the adopted axial frame. It also places the existing provisional horn-top station (-7.7 mm) and horn-rim radius (20.5 mm) as raster-derived references.

The sketch is construction geometry only. A straight segment between the Ø65 radial station and the provisional horn-rim station is a display interpolation, not an assertion of a straight-sided horn. The macro creates no solid, shell, internal passage, wall thickness, diaphragm clearance or tractrix geometry. It does not change the 49.5 mm drawing-stated axial relation.

The macro and [component record](../../drivers/fostex-ft17h/front-case-profile-scaffold.md) are authored on branch `investigation/ft17h-front-case-profile-scaffold`. FreeCAD 1.1.3 execution, sketch inspection, save/reopen persistence and drawing-overlay comparison remain pending. See the [2026-12-11 continuation trace](continuation/2026-12-11-front-case-profile-scaffold.md).


### Current working position — 2026-12-26: registered alpha phase-plug passage model

The analytical phase-plug model now exposes the candidate power-law meridian r_P=r_PT(1-u^alpha), with u measured base-to-tip and explicit base/tip axial positions relative to the horn-throat datum. The stock tractrix is retained and numerically inverted to obtain horn radius at each registered station. The model reports radial clearance and ideal annular area; optional first-order three-arm subtraction is enabled only when normal-plane arm width/height are supplied, and declared carrier/ring intersection zones invalidate that simplified correction. Alpha, axial registration and arm dimensions remain unselected/unresolved. No directivity rule or acoustically optimal alpha is asserted.

Pure-Python tests have been authored for the corrected alpha equation, endpoint/reversed-axis behaviour, tractrix inversion, registered area coupling, arm correction/invalid zones and geometric rejection. GitHub returned no workflow run for the test commit; these tests are not yet executed. No FreeCAD builder or production bullet geometry changed. The prior optional diaphragm-spline BRep failure/diagnostic remains a separate unvalidated issue. See [the 2026-12-26 continuation](continuation/2026-12-26-registered-alpha-phase-plug-passage-model.md).


### CI follow-up — 2026-12-26

PR validation run 51871318215 executed the pure-Python suite on Debian Testing / FreeCAD 1.1.3+dfsg-3: 98 passed, 1 failed, 6 subtests passed. The only failure was a stale architecture-test expectation for phase_plug bullet_length status ("preliminary"); the builder correctly records the derived, unsupported construction envelope as "scaffold_only". The alpha meridian and registered passage tests passed. The downstream BRep and assembly steps were skipped because the test step failed.

The stale assertion was corrected in commit 58d575a073af37520b5862f9112b0353f4404861. The continuation trace records the diagnosis. No workflow run has yet been observed for the corrected head 2c268aa608e798e90d43e58f06fde9de76fa5bb8; validation is pending. Do not treat the original run as validating the corrected head.


### Phase-plug visible-builder integration — 2026-12-26

The user reported that the pulled macro still displayed a completely conical nose. Source inspection found the cause: the analytical alpha-family passage model was not connected to the production component builder, which still revolved its old straight axis-to-shoulder segment. With the user's explicit approval, the builder now generates a sampled alpha=2 power-law nose, interpolates it as a BSpline meridian edge, and revolves it with the unchanged full-radius barrel. Alpha is tagged `provisional_model_choice`; it is not stock-profile metrology or an acoustic optimum. The 32-point sampling density is a construction parameter. The established support-contact station remains on the cylindrical barrel. The source-level architecture test now checks the progressive profile and preserved support contact. No FreeCAD execution, BRep validation or local GUI inspection has yet occurred. See [the 2026-12-26 progressive builder integration trace](continuation/2026-12-26-progressive-phase-plug-builder-integration.md).


### Phase-plug visibility regression — 2026-12-26

The user reports that the phase-plug bullet appears in the model tree but is not visible. The builder hides the editable bullet/support/carrier source objects after exposing a unified `Part::MultiFuse`; before this correction it did not validate that the source BReps or unified result were valid, non-empty solids. The spline insertion also converted the interpolated `Part.BSplineCurve` into a TopoShape Edge before passing it to `Sketcher::SketchObject.addGeometry`; it now passes the curve geometry directly. The builder validates all source solids and the single-solid unified result before hiding sources; failures raise explicit errors and preserve visible diagnostic sources. Assembly placement calculations were inspected and intentionally left unchanged: local component coordinates are transformed by distinct, interface-registered placements. Actual FreeCAD execution and visual confirmation remain pending. See the follow-up section in [the progressive phase-plug integration trace](continuation/2026-12-26-progressive-phase-plug-builder-integration.md).
