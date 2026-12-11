# FT17H drive-unit registration and internal-diameter scaffold

_Status: common nominal mechanical datum established; first-order three-screw cross-image registration performed; user-confirmed Ø16 mm nominal voice-coil diameter accepted for modelling, with radial clearance still unresolved._

## Purpose

Establish a shared front-view coordinate frame connecting the drive-unit internals to the horn-incorporating front case. This is a registration layer, not a new claim about the driver's internal construction and not a solid reconstruction.

The user identifies the three fixing holes visible in `fostex_ft17h-bare-drive-with-phase-plug.jpg` as corresponding to the three hidden front-case fixing locations previously derived from the drawing and exposed-case photograph. The phase-plug centre and supporting assembly are visible in the same drive-unit view. The companion photograph `fostex_ft17h-bare-drive-without-phase-plug.jpg` exposes the central carrier and annular magnetic-circuit region. The retailer-listed 25 mm voice-coil diameter conflicts with the approximately 17 mm outer annular boundary inferred from first-order screw-pattern registration; neither visible edge has yet been proven to be the former or winding boundary.

## Evidence roles

| Source | What it contributes | Limitation |
|---|---|---|
| `fostex_FT17H.png` | Drawing front view's small central three-part feature | Initial ~7.1 mm raster radius; not the photographed three-screw fixing pattern; physical role unresolved |
| `fostex_ft17h-bare-drive-with-phase-plug.jpg` | Three drive-unit fixing landmarks, phase-plug centre and their relationship | Photograph perspective; landmarks require centre/scale registration |
| `fostex_ft17h-bare-drive-without-phase-plug.jpg` | Exposed central carrier indentation and voice-coil gap | Exact pixel edges for the inner opening and outer annular boundary must be selected and fitted independently; neither is yet identified as the voice-coil boundary |
| `fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg` | Exposed front-case fixing locations and their relation to the case | Different view/plane; parallax and perspective remain |
| `fostex_ft17h-ldsound.ru-1.jpg` | Assembled outer flange/case registration context | Oblique assembled view; not a single-plane calibration for recessed internals |

The Library images are not committed to the repository. Their Library paths and source identities must remain in the evidence record.

## Coordinate frame and nominal concentricity datum

The technical drawing `fostex_FT17H.png` strongly indicates a common nominal centreline for the front-case and acoustic assembly. This is not merely an unconstrained working hypothesis: the four-hole flange pattern, three inner drive-unit fixing positions, and the concentric throat/mouth/phase-plug geometry are represented about the same drawing centre and centre axes. The three inner fixing positions are therefore interpreted as nominally concentric with the four outer mounting-hole pattern and the acoustic features.

Use the front-view frame already adopted in [the axial profile and mounting-pattern specification](axial-profile-and-mounting-pattern.md):

- origin: nominal centre of the driver/front case;
- +X: right in front view;
- +Y: up in front view;
- +Z: rearwards;
- angular phase measured counter-clockwise from +X.

The three drive-unit fixing landmarks and the three exposed front-case fixing locations are a user-identified correspondence. Their photographed pattern radius is approximately 24.7 mm from first-pass registration to the Ø76 mm flange PCD. The drawing's small central three-part feature is distinct and must not be conflated with these screws. The CAD nominal configuration should therefore use the shared flange/assembly origin: the three inner fixing positions, throat, mouth and phase-plug axis are nominally concentric with the four-hole mounting datum. This is the intended design geometry inferred from the drawing, not a claim about measured manufacturing tolerances.

Retain independent measured centre offsets and per-landmark residuals as *inspection/evidence quantities*, not as the default nominal design geometry. This allows photographs or physical inspection to reveal deviations without weakening the drawing-derived nominal datum. Preserve:
- the common nominal XY origin;
- independently recorded observed centre estimates and residuals for each image/pattern;
- independently adjustable pattern radius and angular phase where not dimensioned;
- image identity, selected pixel centres, calibration boundary and uncertainty.

The earlier approximately 7.1 mm raster radius belongs to a small central three-part drawing feature, not the photographed three-screw fixing pattern. Its physical role remains unresolved. The photographed fixing pattern has a first-pass radius of approximately 24.7 mm, with phase approximately 281° in the adopted front-view frame; both remain image-derived and should be refined from the photographs.

## Conflicting 16 mm and 25 mm diameter claims

The owner's manual describes the FT17H as a “16 mm horn tweeter”; this is a product/type description, not an explicit voice-coil diameter specification. Solen's retailer page explicitly lists a 25 mm voice-coil diameter. Corrected first-order registration distinguishes the photographed screw pattern from the separate ~7.1 mm central drawing feature. The front-case three-screw radius is ~126.8 px; the rear-drive radius is ~177.0 px; the front-case Ø76 mm PCD radius is ~195.1 px. This gives a rear-drive scale of approximately 7.16 px/mm. The visible inner opening is approximately 11.2–12.3 mm and the outer annular boundary approximately 15.6–16.2 mm.

The corrected outer annular boundary remains much closer to 16 mm than 25 mm, and 25 mm does not fit either of the two currently selected central boundaries. This does not prove that the outer annular edge is the former or winding boundary. Keep 16 mm as a candidate correspondence and 25 mm as a conflicting secondary-source claim; neither is yet a validated physical voice-coil diameter. Do not use either claim as image calibration until the physical edge convention is established.

The user's current modelling scope excludes ferrofluid. Do not model fluid type, volume or damping. Measure the inner and outer visible annular boundaries independently from the shared centre, record eccentricity and edge-selection uncertainty, and determine which transition corresponds to the former/winding only after the annular topology is resolved.

For selected pixel diameter (d_{VC,px}):

[
s = rac{16 mathrm{mm}}{d_{VC,px}}
]

For a separately selected drive-unit outer-envelope pixel diameter (d_{OD,px}):

[
D_{OD} = s,d_{OD,px}
]

Likewise, the dome/carrier registration-indentation diameter is derived from its own selected pixel boundaries. Do not assume the indentation edge is the voice-coil-gap edge, or that the voice-coil nominal dimension is the diameter of every visible concentric ring.

Until the exact calibration and envelope boundaries are identified, the indentation and drive-unit envelope remain scaffold-only in the macro. No numerical internal-drive diameter is promoted to image-estimated status yet.

The photograph is not a calibrated orthographic view. A single local scale is a first-order estimate; assess lens/perspective distortion and whether the relevant edges lie in the same physical plane. If the selected features occupy different axial planes, preserve that limitation and avoid treating the result as a precision measurement.

## Parametric reference artefact

Macro: [`build_ft17h_drive_unit_registration.FCMacro`](freecad/build_ft17h_drive_unit_registration.FCMacro)

The macro creates a reference-only Sketcher construction drawing and an evidence spreadsheet. It contains:
- three fixing-landmark markers at the provisional drawing-derived radius and phase;
- an independent Ø16 mm candidate reference circle (annotation only; not a validated voice-coil boundary or image-scale datum);
- separate generic scaffold circles for the dome/carrier indentation and drive-unit envelope;
- independent X/Y pattern-centre offsets;
- unresolved pixel-diameter and registration-residual fields.

The three landmark marker diameter, indentation diameter and drive-unit envelope diameter are generic display values, not physical estimates. The spreadsheet is an evidence annotation, not a live expression system. Macro constants drive the sketch; edit constants and rerun to change the generated reference.

## Measurement and registration sequence

1. Mark the centre of each of the three fixing holes in the with-phase-plug image.
2. Mark the corresponding three locations in the exposed front-case image.
3. Mark the three front-case features in the dimension drawing.
4. Use the drawing-derived common centre as the nominal datum and identify the three screw-hole centres in both drive-unit and front-case images; fit image transforms and retain individual residuals.
5. In the without-phase-plug image, mark the inner and outer magnetic-gap boundaries independently as concentric/radial features about the common datum; record measured pixel radii, edge-selection rationale and any eccentricity.
6. Compare the approximately 12–13 mm inner opening and 17 mm outer annular boundary with the conflicting 16 mm manual type label and 25 mm retailer voice-coil claim; do not assign either visible edge to the coil until its physical role is established.
7. Mark the dome/carrier registration indentation's inner and outer boundaries independently.
8. Mark the drive-unit external envelope boundary, taking care not to include connector tabs or shadows.
9. Use the preliminary three-screw registration scale only as a first-order estimate; refine the transform and annular edge fits before promoting derived dimensions.
10. Compare the measured drive-unit fixing-pattern radius/phase with the drawing-derived front-case pattern. Report each landmark residual and the fitted transform; do not suppress non-rigid residuals.
11. Locate the phase-plug centre relative to the drive-unit pattern, then test it against the drawing's common acoustic axis.
12. Keep axial placement as a separate unknown. Front-view registration does not establish Z position.

## Current parameter status

| Parameter | Status | Next evidence |
|---|---|---|
| Three drive-unit fixing landmarks | User-identified correspondence | Pixel centres in source photograph |
| Front-case three-feature pattern count and 120° arrangement | Drawing-visible | Confirm individual centre coordinates |
| Photographed three-screw fixing-pattern radius ~24.7 mm | Image-estimated from Ø76 PCD registration | Refine centre picks, phase and cross-image residuals |
| Small central three-part drawing feature radius ~7.1 mm | Raster-estimated; physical role unresolved | Identify feature; do not conflate with fixing screws |
| Voice-coil nominal diameter | Conflicting: Solen lists 25 mm; manual says “16 mm horn tweeter” but does not specify coil diameter | Identify the physical former/winding boundary; neither claim is yet validated |
| Inner magnetic-gap boundary | Photograph-observed; diameter unresolved | Measure radius from common datum and retain eccentricity |
| Outer magnetic-gap boundary | Photograph-observed; diameter unresolved | Measure radius from common datum and retain eccentricity |
| Radial clearances | Not required for the current image-registration decision; FT17H-specific values unresolved | Defer unless physical coil/gap reconstruction requires them |
| Voice-coil calibration pixel diameter | Unresolved; neither 16 mm nor 25 mm is accepted as calibration | Identify the physical former/winding boundary and its diameter convention |
| Dome/carrier indentation diameter | Observed; dimension unresolved | Pixel boundaries and local scale |
| Drive-unit outer diameter | Observed; dimension unresolved | Envelope pixel boundary and local scale |
| Phase-plug centre relative to drive-unit fixing pattern | Observable relationship | Registered pixel centres |
| Drive-unit-to-front-case transform | Hypothesised correspondence | Fit and residuals |
| Axial/Z placement | Unresolved | Side view, drawing constraint or physical measurement |

## Interpretation boundary

This registration layer should precede detailed bullet and horn-passage refinement. It establishes where the internal assembly belongs relative to the case, while leaving the acoustic geometry independently reconstructable.

Do not infer a fastener standard, hole diameter, screw axis, thread, engagement length, or hidden shoulder from the landmark correspondence. Do not assume the phase-plug centre is exactly concentric with the fixing pattern; make the offset measurable.

A successful sketch or macro execution proves only that the reference artefact is constructible. It does not validate the selected image edges, either conflicting diameter claim, the derived drive-unit diameter or physical conformance.


## Macro execution report — 2026-12-10

The user ran `build_ft17h_drive_unit_registration.FCMacro` in FreeCAD and confirmed that it executes and displays two concentric dotted circles plus three equally spaced fixing-landmark markers. The authored macro defines three concentric construction circles (Ø16 mm candidate reference annotation, Ø22 mm dome/carrier indentation scaffold and Ø50 mm drive-envelope scaffold). The user's report of two visible circles is retained as observed UI output; do not assume which circle is absent or hidden. Resolve this display discrepancy before interpreting the sketch as showing all three references. Macro execution is confirmed; image calibration and dimensional validation remain pending.


## Datum interpretation update — 2026-12-11

Review of the original Library drawing `fostex_FT17H.png` establishes the shared centreline as the nominal design datum for the front-case assembly. The four outer mounting holes define the flange pattern around the drawing centre; the three inner fixing positions are drawn around that same centre; and the throat, mouth and central phase-plug geometry are represented on the same axis. The CAD nominal model should encode this concentricity. Photograph-derived offsets are retained as measured residuals/uncertainty, not as independent nominal offsets.

This drawing interpretation does not provide a manufacturing concentricity tolerance. It establishes intended nominal geometry, while actual deviations remain measurable.

The 16 mm manual type label is not a voice-coil specification. The Solen 25 mm voice-coil listing conflicts with the first-pass approximately 17 mm outer annular boundary. Neither is promoted to physical coil geometry. The two visible annular boundaries must be measured independently from the common centre; ferrofluid and generic clearance assumptions are outside the current modelling scope.


### Annular edge refinement — 2026-12-11

A 360-direction radial intensity-gradient pass about the annular centre (~233.6, 201.2 px) gives median inner/outer transition radii of ~47.6/~57.8 px. At ~7.16 px/mm, median diameters are ~13.3/~16.2 mm, with approximate angular 10th–90th percentile ranges ~12.7–14.0/~15.6–17.1 mm. The outer edge remains close to 16 mm and is inconsistent with 25 mm. Reflective surface/illumination variation affects edge selection; neither edge is yet identified as the former or winding boundary. The earlier 11.2–12.3 mm inner-opening estimate is superseded.


## Phase-plug view registration — 2026-12-11

The companion with-phase-plug photograph (356 × 348 px) has now been checked against the corrected ~24.7 mm three-screw pattern. The relevant screw centres are approximately (185, 29), (73, 232), and (312, 226) px; the small fastener on the terminal strip is not part of this fixing pattern. Their circumcentre is approximately (190.9, 164.6) px with radius ~135.8 px, giving ~5.50 px/mm for this smaller raster image.

The central carrier/ring centre is visually around (193–195, 163–165) px; the phase-plug/bullet axis is around (194–196, 158–161) px. These manual estimates put the carrier within roughly 0.4–0.8 mm of the screw-circle centre and the apparent phase-plug axis roughly 0.6–1.1 mm above it in the image plane. This is not yet a physical eccentricity measurement: reflection, occlusion, perspective, different axial planes and manual centre selection remain material uncertainties.

Keep the drawing-derived common acoustic/flange centreline as the nominal CAD datum. Store the screw-circle centre and phase-plug centre as independent image observations/residuals. Do not force the observed offset to zero, but do not promote it to a physical deviation or modify solid geometry without improved projective registration or physical measurement.


## Cross-view centre check — 2026-12-11

A direct affine comparison of the with-phase-plug and without-phase-plug photographs was made from the three corresponding screw centres. The current manual pairs are (185,29)→(220,30), (73,232)→(82,295), and (312,226)→(397,278) px. The affine linear part has principal scale magnitudes ~1.32 and ~1.28. Applying it maps a visually selected phase-plug/bullet axis near (195,163) px to ~ (239.6,201.7) px, compared with the without-phase-plug annular centre ~ (233.6,201.2) px. The ~6 px (~0.8 mm) rightward mismatch is only a registration residual: the affine transform is exactly determined by three pairs, with no independent residual degrees of freedom, and the phase-plug axis pick is visually uncertain. A SIFT/RANSAC homography was rejected because its inliers did not adequately cover the central assembly. Do not interpret this as physical eccentricity or alter the nominal CAD datum. Additional independently verified landmarks or a controlled near-normal calibrated photograph are needed.


## User confirmation — accepted voice-coil nominal and rejection of 25 mm

The user has now explicitly confirmed that **Ø16 mm is the nearer and accepted nominal voice-coil diameter, with clearance**. The 25 mm Solen retailer value is incorrect for this reconstruction and is rejected as a dimensional input. This supersedes the earlier provisional wording that treated 16 mm and 25 mm as unresolved competing candidates.

The distinction between nominal coil diameter and the required surrounding clearance remains important:

- Accepted nominal voice-coil diameter: **Ø16.0 mm**.
- Radial clearance: required, but no numeric value is yet established in the available evidence.
- The Ø16 mm nominal is not automatically the pole-piece OD, magnetic-gap OD, former OD, or winding envelope. Those remain separate physical boundaries unless a drawing or direct measurement establishes correspondence.
- The ~13.3 mm inner and ~16.2 mm outer image-derived annular transitions remain observations. They must not be used to override the user's confirmed nominal, nor should either be silently equated to the pole piece.
- The 25 mm retailer claim is retained only as provenance for the rejected source assertion; it is not a live candidate.

The CAD reference layer now records an Ø16 mm construction circle, explicitly labelled as a nominal voice-coil reference and not a physical gap boundary. The clearance remains a separate unresolved parameter. No internal motor solid or pole-piece diameter is inferred from this decision.
