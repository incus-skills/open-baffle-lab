# FT17H measurement and access plan

_Status: initial planning record; measurements not yet taken from a physical unit_

## Purpose

Use the parameterised FreeCAD reconstruction as a measurement-planning instrument, not merely as a way to reproduce the externally visible driver. The model should expose unknowns, distinguish evidence from assumptions, and help identify which observations and dimensions are needed before deciding whether to disassemble a physical FT17H.

The user has physical FT17H units and prefers not to disassemble them without an advance list of missing information. This plan is intended to reduce exploratory disassembly and capture useful assembly-state evidence before any component is disturbed.

## Investigation boundary: three linked but distinct questions

Do not collapse the following into a single target model or assume that the original horn and housing must be retained in the eventual loudspeaker.

1. **As-manufactured reconstruction** — understand and represent the original external assembly, housing, horn, fasteners and visible interfaces. This provides a reference configuration.
2. **Electroacoustic mechanism characterisation** — represent the reusable driver mechanism separately from its external housing and original horn. The mechanism may include the diaphragm assembly, phase plug, magnetic circuit and associated supports/interfaces. Exact component boundaries and internal construction remain subject to evidence.
3. **Alternative acoustic integration** — investigate candidate use of the mechanism with a custom horn, or in an open-baffle arrangement with a different acoustic termination/mounting strategy. These are possible projections, not design decisions.

The as-manufactured reconstruction is useful context, but is not a prerequisite to preserving alternative architectures. Conversely, a photograph showing separated components does not establish that the internal mechanism will operate correctly without its original horn or acoustic termination.

## Evidence classes

Use explicit statuses for each parameter and observation:

- **Drawing-stated** — dimension or annotation explicitly present in a source drawing.
- **Directly observed** — visible in an identified photograph or on an identified physical unit.
- **Derived** — calculated from identified inputs, with operation and conventions preserved.
- **Estimated** — numeric placeholder used for a model or analysis, not directly established.
- **Unresolved** — known to be needed, but value or interpretation not established.
- **Physical measurement** — measured on an identified unit, with datum, method, instrument and uncertainty recorded.

Do not let a numeric FreeCAD property erase its evidence status. An unresolved value should remain visibly unresolved even if a provisional numeric proxy is required by the CAD kernel.

## Photograph-based structural observations

The Library photograph `fostex_ft17h-ldsound.ru-4.jpg` shows separated parts of the physical assembly. The user's direct description clarifies the construction: the case incorporates the horn; a brushed-aluminium ring is attached to the case/horn assembly with adhesive and covers three screws; those three screws secure the driver assembly to the horn. The driver internals comprise a magnet/motor, an aluminium dome diaphragm and a bullet-shaped aluminium phase plug.

This description refines the earlier provisional interpretation. The ring is an adhesive-attached cover, not the primary three-screw fastening mechanism. The three screws form the driver-assembly-to-horn joint. Keep the horn-incorporating case, cover ring, three-screw joint and driver assembly as distinct entities in the CAD/assembly model. Treat the user's description as direct owner-provided physical knowledge; do not infer undocumented dimensions, thread details, screw axes or hidden locating features from it.

The photograph also reveals the screw locations. Record their positions as photograph-observed until measured or dimensioned. For every screw location, record:
- image identity and visible location;
- position relative to an identified view datum or centreline, if recoverable;
- apparent axis/access direction;
- visible head form and approximate appearance, without assigning an unsupported standard;
- the components it appears to connect or retain;
- whether the function is observed, inferred or unknown;
- the additional evidence needed to confirm its role.

Do not assume that all visible screws are identical, that they share a thread, or that their locations are symmetric unless the evidence supports it.

## Parameter and unknown register

Maintain a live register linking each model parameter to its evidence, status, dependent features and measurement requirement. Initial candidates include:

| Parameter / observation | Current status | Why it matters | Access |
|---|---|---|---|
| Flange diameter, mounting-hole diameter/count and PCD | Drawing-stated | External mounting interface | Drawing; verify on unit if needed |
| Horn reference diameter and external projection/profile | Partly drawing-stated; profile may be incomplete | Original acoustic termination and custom-horn interface | Drawing and external inspection |
| 38.5 mm and 49.5 mm axial dimension endpoints | Drawing-stated; endpoints interpreted from side-view extension lines | Correct axial envelope and component placement | Drawing interpretation completed; verify against physical unit if required |
| Rear housing envelope and wall/step transitions | Partly drawing-stated / visually observed | Housing model and internal clearance | Drawing and external inspection |
| Three screws securing driver assembly to horn | User-described fastening function; three inner fixing features visible in drawing; nominal 120° pattern and approximate 7.1 mm radius raster-derived | Driver-to-horn joint and separable mechanism interface | Drawing raster and exposed-screw photograph; hole/slot size and thread details unresolved |
| Brushed-aluminium cover ring | User-described material/attachment and cover function; detailed geometry unresolved | Conceals three-screw joint; removal may affect evidence/finish | External inspection; adhesive interface may require careful assessment |
| Screw head dimensions and recess/drive details | Unresolved | Access, tool clearance and fastening identification | External inspection |
| Screw thread, engagement length and blind/through status | Unresolved | Fastener and joint reconstruction | May require removal or existing specification |
| Housing-to-mechanism locating surfaces | Photograph-observed in part; geometry unresolved | Mechanism positioning and repeatable assembly | External inspection; possibly after opening |
| Internal mechanism envelope and mounting face | Unresolved | Reusable mechanism model and alternative integration | Likely disassembly-dependent |
| Diaphragm/phase-plug assembly envelope and axial position | Unresolved | Acoustic interface and custom termination feasibility | Likely disassembly-dependent; preserve delicate-part caution |
| Magnetic circuit envelope and mounting interfaces | Partly visually observed; dimensions unresolved | Mechanism support and mounting | External inspection and possibly disassembly |
| Original horn-to-mechanism acoustic interface | Unresolved in detail | Custom horn feasibility and acoustic continuity | Drawing, inspection and possibly disassembly |
| Terminal arrangement and electrical interface | Visually observed in photographs; dimensions/specification incomplete | Electrical connection and packaging | External inspection |

This is an initial register, not a claim that every item must be measured. Prioritise by which candidate integration decision or model adequacy question it informs.

## Measurement stages and dependencies

### Stage A — non-invasive, before any disassembly

Capture as much as possible while the driver is in its assembled state:

- Identify each physical unit separately; record any markings, revisions or visible differences.
- Photograph all sides with scale references and consistent orientation.
- Record external envelope dimensions and accessible datums.
- Record screw/fastener centre locations, head dimensions, orientation and access direction where accessible.
- Record visible seams, joint lines, alignment marks, protrusions, recesses and gaps.
- Record terminal positions, orientation and connection details.
- Record the original horn/flange mounting interface and any accessible rear mounting interfaces.
- Note measurement instrument, resolution, method, datum and estimated uncertainty.

These observations may be lost or become harder to interpret after separation. Capture them first.

### Stage B — model-led gap analysis

Use the external reconstruction and the photograph-based component decomposition to identify which unknowns materially prevent:
- a sufficiently constrained as-manufactured assembly model;
- a separate reusable electroacoustic mechanism model;
- evaluation of a custom horn interface;
- evaluation of a possible open-baffle mounting/integration concept.

For each unknown, record whether it can be inferred from existing evidence, measured externally, obtained from a manufacturer/source document, or requires disassembly. Do not disassemble merely to improve visual completeness if the missing dimension does not affect a relevant question.

### Stage C — disassembly-dependent measurements, only if justified

Before opening a unit, prepare a unit-specific procedure and a complete capture checklist. Depending on the actual joint arrangement, this may include:
- the three driver-to-horn screws: head form/diameter, centre positions, axes, thread, length, engagement depth and whether they thread into the horn or an intermediate part;
- how the adhesive-attached brushed-aluminium cover ring is bonded, its contact area/thickness and whether removal is reversible without damage;
- any locating register, shoulder, gasket or spacer at the driver-to-horn interface;
- housing internal dimensions, shoulders, locating registers and contact surfaces;
- mechanism mounting-face dimensions and datum relationships;
- mechanism-to-housing clearance and axial position;
- diaphragm/phase-plug assembly dimensions and orientation, where safely accessible;
- magnetic circuit dimensions and mechanical support interfaces;
- horn throat/exit and mechanism acoustic-interface geometry;
- gaskets, spacers, shims, seals, adhesives or other interface materials;
- assembly order, orientation marks and any preload-sensitive or delicate interfaces.

The exact list must be revised after Stage A and after the fastener/interface topology is better understood. Do not assume that every listed item is safely measurable or that the diaphragm assembly should be disturbed.

## Measurement record minimum

For every physical measurement, record:
- unit identifier and condition;
- component and feature;
- measured quantity and value, with units;
- datum and measurement endpoints;
- instrument and method;
- resolution and estimated uncertainty;
- access state (assembled, partially separated, disassembled);
- operator/date if relevant;
- photograph or sketch reference;
- repeat readings and discrepancy notes;
- resulting CAD parameter(s) and dependent features.

A measurement does not automatically become an exact truth. Preserve uncertainty and any conflict with drawing or other units.

## CAD model implications

The CAD representation should keep the following separately identifiable and revisable:
- external housing/enclosure;
- front horn and flange;
- brushed-aluminium cover ring, modelled as an adhesive-attached cover distinct from the fastening joint;
- three driver-to-horn screws as a separate fastening group;
- driver assembly, with magnet/motor, aluminium dome diaphragm and bullet-shaped aluminium phase plug represented as distinct physical elements at the appropriate level of detail;
- horn-incorporating case as a separate external acoustic/structural component;
- fasteners and locating interfaces, with photograph-observed positions distinguished from dimensioned geometry.

Do not model the housing as if it were the driver mechanism, or fill it with an unsupported solid. Do not bind the reusable mechanism model to the original horn/housing as an inseparable object. Preserve the mechanical and acoustic interfaces between them as explicit unknowns where necessary.

The model should be able to host alternative projections: original horn retained, mechanism coupled to a custom horn, and mechanism investigated for open-baffle integration. Alternative configurations should reuse shared mechanism/interface parameters where justified, while keeping configuration-specific geometry and assumptions separate.

## Relationship to acoustic and electrical evidence

Mechanical reconstruction does not establish acoustic suitability. The choice between the original horn, a custom horn and open-baffle integration must remain dependent on measured and simulated driver behaviour and on the feasibility of the relevant acoustic termination.

Relevant evidence may include impedance, frequency response, sensitivity, distortion versus frequency and level, phase/time behaviour, directivity/polar response and repeatable measurements of the original configuration. The measurement plan should identify which mechanical observations are needed to interpret or reproduce those acoustic tests.

Do not assume that removing the original horn leaves a conventional bare compression driver that can be used directly on a flat baffle. The diaphragm, phase plug, rear chamber and acoustic termination may form a coupled system. Their interfaces and operating constraints require evidence.

## Current next actions

1. Correctly index the drawing and physical-unit photographs as distinct source types.
2. Compare the raster-derived inner three-feature radius and axial profile stations against a registered physical view or direct non-invasive measurements if those values become decision-critical.
3. Build the external envelope and separate housing/mechanism placeholders in FreeCAD without inventing internal detail. Use the [axial profile and mounting-pattern specification](../../drivers/fostex-ft17h/axial-profile-and-mounting-pattern.md) as the current geometric input.
4. Run the model-led gap analysis and prioritise non-invasive measurements.
5. Only if a relevant unknown remains decision-critical, prepare a unit-specific disassembly and measurement procedure before opening the driver.

## Status boundary

No new physical measurements have been taken. No FT17H has been disassembled as part of this record. The screw locations and component distinctions are photograph-based observations. The custom-horn and open-baffle configurations are candidate investigations only; no acoustic or mechanical suitability is claimed.


## Image-led placeholder parameters and measurement register — 2026-12-10

The parametric model is explicitly intended to contain identifiable features whose dimensions are estimated or unresolved. Such placeholders are valuable because they expose dependencies and produce a concrete measurement list. Do not omit a supported feature merely because its dimensions are not yet known. Keep placeholder values editable, provenance/status visible, and uncertainty attached; propagate provisional status to dependent geometry.

New image evidence:
- `fostex_ft17h-ldsound.ru-1.jpg`: assembled oblique front photograph; flange/hole registration landmarks, separate cover boundaries, raised horn-mouth rim, recessed passage and phase-plug assembly.
- `fostex_ft17h-phase-plug.jpg`: isolated phase-plug photograph showing bullet, three supports and outer carrier/ring.
Both remain in the user's Library, not the repository.

### Model-led measurement list

| Parameter | Current state | Preferred acquisition |
|---|---|---|
| Flange thickness | Approximately 4 mm drawing-scale candidate; not confirmed | Physical measurement between flange faces; record datum and method |
| Cover axial profile/thickness | Ø44 ID, Ø65 OD; axial bevel profile unresolved | Side-on calibrated photograph or direct depth/height measurements |
| Cover bevel radial run and rise | Image-estimated, not registered | Drawing/photo registration with separate cover-plane landmarks |
| Counterbore diameter | Feature observed; value unresolved | Calibrated front/orthographic image or direct measurement |
| Counterbore depth | Feature observed; value unresolved | Depth gauge or suitable direct measurement; image estimate is secondary |
| Acoustic mouth boundary and plane | Unresolved; do not substitute cover ID | Registered drawing/photo edge identification |
| Horn throat outer boundary and plane | Unresolved | Registered view; physical measurement if accessible |
| Phase-plug bullet maximum diameter | Placeholder only | Calibrated isolated image, then physical measurement if needed |
| Phase-plug bullet axial length/profile | Placeholder only | Multi-view registration or physical measurement |
| Support count/phase/spacing | Three supports observed; 120° provisional | Register support centre-lines and angular phase |
| Support cross-section and axial position | Unresolved | Calibrated oblique/side views; physical measurement if decision-relevant |
| Carrier inner/outer diameters and axial position | Ring observed; dimensions unresolved | Register isolated and installed photographs |
| Annular throat clearance | Derived from plug and horn boundaries; currently provisional | Improve both parent profiles; measure clearance only if necessary |

### Registration caution

Use the flange plane as the primary plane for the assembled oblique photograph. A single planar homography does not remove parallax between flange, cover, raised mouth and recessed throat. Treat these as separate depth levels and use the orthographic drawing for axial constraints. The isolated phase-plug photograph supports topology/correspondence, not absolute scale unless a shared calibrated dimension is visible.

Prioritise non-invasive image registration and accessible physical measurements. Do not disassemble merely to resolve every parameter; first determine which uncertainties affect the model's intended use or a specific integration decision.


## Drive-unit internal registration and local image calibration

The user identifies the three fixing holes in the bare-drive photograph with phase plug as corresponding to the three hidden front-case fixing locations. The companion bare-drive photograph without phase plug exposes the dome/carrier registration indentation and the nominal 16 mm voice-coil gap.

Add the following non-invasive image-registration tasks before considering disassembly:

| Parameter / observation | Current status | Why it matters | Access |
|---|---|---|---|
| Three drive-unit fixing-hole pixel centres | User-identified landmarks; coordinates not digitised | Establish drive-unit frame and registration transform | Bare-drive photograph with phase plug |
| Corresponding front-case landmark centres | User-identified correspondence; coordinates not digitised | Transfer internal geometry into front-case frame | Exposed front-case photograph and drawing |
| Drive-unit fixing-pattern radius/phase | Drawing raster estimate ~7.1 mm / 120°; cross-photo validation pending | Tests the correspondence and existing drawing interpretation | Register all three images; retain residuals |
| Nominal voice-coil gap | User-identified 16 mm | Local scale for internal-drive photograph | Bare-drive photograph without phase plug |
| Exact calibration-edge pixel diameter | Unresolved | Prevents ambiguous or arbitrary scaling | Select and document the two boundaries to which 16 mm applies |
| Dome/carrier registration indentation boundaries | Directly visible; diameter unresolved | Establish diaphragm/carrier locating geometry | Same photograph; calibrate only after selecting edges |
| Drive-unit outer envelope boundary | Visible; diameter unresolved | Approximate internal drive-unit diameter | Same photograph; exclude connector tabs, shadows and unrelated perimeter edges |
| Phase-plug centre relative to fixing pattern | Visible relationship; not digitised | Transfers phase plug into front-case coordinates | With-phase-plug photograph |
| Three-hole registration residual | Unresolved | Reveals mismatch, perspective or incorrect correspondence | Fit centre/rotation and retain each landmark residual |
| Axial position of drive-unit/phase-plug assembly | Unresolved | Required for 3D assembly, not determined by front view | Side view, drawing endpoints or physical measurement |

For a selected voice-coil reference pixel diameter (d_{VC,px}), calculate the first-order local scale (s=16/d_{VC,px}) mm/px. Apply it only to boundaries in a compatible image plane; note perspective/lens limitations. Derive the indentation and drive-envelope diameters from their own independently selected pixel boundaries. Do not treat the 16 mm gap as the indentation diameter.

See [drive-unit registration](../../drivers/fostex-ft17h/drive-unit-registration.md) for the registration frame, evidence limits and measurement sequence. Do not disassemble to resolve these values until the image-based measurement and uncertainty assessment shows that the remaining unknowns are decision-critical.
