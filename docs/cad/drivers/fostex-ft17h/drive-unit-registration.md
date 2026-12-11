# FT17H drive-unit registration and internal-diameter scaffold

_Status: common nominal mechanical datum established; first-order three-screw cross-image registration performed; annular edge correspondence and voice-coil diameter remain unresolved._

## Purpose

Establish a shared front-view coordinate frame connecting the drive-unit internals to the horn-incorporating front case. This is a registration layer, not a new claim about the driver's internal construction and not a solid reconstruction.

The user identifies the three fixing holes visible in `fostex_ft17h-bare-drive-with-phase-plug.jpg` as corresponding to the three hidden front-case fixing locations previously derived from the drawing and exposed-case photograph. The phase-plug centre and supporting assembly are visible in the same drive-unit view. The companion photograph `fostex_ft17h-bare-drive-without-phase-plug.jpg` exposes the central carrier and annular magnetic-circuit region. The retailer-listed 25 mm voice-coil diameter conflicts with the approximately 17 mm outer annular boundary inferred from first-order screw-pattern registration; neither visible edge has yet been proven to be the former or winding boundary.

## Evidence roles

| Source | What it contributes | Limitation |
|---|---|---|
| `fostex_FT17H.png` | Front-case inner three-feature pattern; initial radius about 7.1 mm and 120° spacing | Radius is raster-derived, not dimensioned |
| `fostex_ft17h-bare-drive-with-phase-plug.jpg` | Three drive-unit fixing landmarks, phase-plug centre and their relationship | Photograph perspective; landmarks require centre/scale registration |
| `fostex_ft17h-bare-drive-without-phase-plug.jpg` | Exposed central carrier indentation and voice-coil gap | Exact pixel edges corresponding to the nominal 16 mm dimension must be explicitly selected |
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

The three drive-unit fixing landmarks and the three front-case fixing features are a user-identified correspondence, and the drawing supplies the nominal common-centre relationship. The CAD nominal configuration should therefore use the shared flange/assembly origin: the three inner fixing positions, throat, mouth and phase-plug axis are nominally concentric with the four-hole mounting datum. This is the intended design geometry inferred from the drawing, not a claim about measured manufacturing tolerances.

Retain independent measured centre offsets and per-landmark residuals as *inspection/evidence quantities*, not as the default nominal design geometry. This allows photographs or physical inspection to reveal deviations without weakening the drawing-derived nominal datum. Preserve:
- the common nominal XY origin;
- independently recorded observed centre estimates and residuals for each image/pattern;
- independently adjustable pattern radius and angular phase where not dimensioned;
- image identity, selected pixel centres, calibration boundary and uncertainty.

The existing approximately 7.1 mm inner-pattern radius is an image-derived estimate from the drawing. It is not a dimensioned value. Cross-photo registration should test it. Do not silently replace it with a different radius or constrain the two patterns to coincide if the photographs show a residual.

## 16 mm voice-coil reference and internal envelope

The user identifies a nominal 16 mm voice-coil dimension in the photograph without the phase plug, but the corresponding physical boundary convention is not yet clear. The voice-coil diameter and radial clearances are not sufficiently identified in the drawing/photo pair to use the 16 mm value as a direct pixel calibration. Do not assign 16 mm to either annular gap boundary or to the radial width of the gap.

The typical former-to-pole-piece radial clearance of 0.15–0.25 mm supplied in the discussion is an external engineering plausibility range, not an FT17H-specific specification. It does not resolve the opposite-side clearance, former wall thickness, winding build or the exact 16 mm diameter convention. Treat it as a qualified plausibility constraint only, not as a calibration datum.

Use the nominal common centre to measure the inner and outer magnetic-gap boundaries as separate radii. Record their eccentricity relative to the drawing datum. Only use 16 mm for scale if a physical diameter with an unambiguous correspondence is identified in the same image plane.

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
- an independent nominal Ø16 mm calibration reference;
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
6. Keep the nominal 16 mm voice-coil dimension separate from those gap boundaries until its diameter convention and physical edge correspondence are resolved. Record former thickness, winding build and both radial clearances as separate unknowns.
7. Mark the dome/carrier registration indentation's inner and outer boundaries independently.
8. Mark the drive-unit external envelope boundary, taking care not to include connector tabs or shadows.
9. Establish image scale from a drawing dimension or another unambiguous same-plane reference; do not derive it from an ambiguous 16 mm interpretation.
10. Compare the measured drive-unit fixing-pattern radius/phase with the drawing-derived front-case pattern. Report each landmark residual and the fitted transform; do not suppress non-rigid residuals.
11. Locate the phase-plug centre relative to the drive-unit pattern, then test it against the drawing's common acoustic axis.
12. Keep axial placement as a separate unknown. Front-view registration does not establish Z position.

## Current parameter status

| Parameter | Status | Next evidence |
|---|---|---|
| Three drive-unit fixing landmarks | User-identified correspondence | Pixel centres in source photograph |
| Front-case three-feature pattern count and 120° arrangement | Drawing-visible | Confirm individual centre coordinates |
| Front-case pattern radius ~7.1 mm | Image-estimated | Cross-photo residual check |
| Voice-coil nominal diameter/dimension | User-identified nominal 16 mm; convention unresolved | Establish whether it denotes former OD, winding OD or another nominal reference |
| Inner magnetic-gap boundary | Photograph-observed; diameter unresolved | Measure radius from common datum and retain eccentricity |
| Outer magnetic-gap boundary | Photograph-observed; diameter unresolved | Measure radius from common datum and retain eccentricity |
| Radial clearances | Typical former-to-pole-piece range 0.15–0.25 mm supplied as external context; FT17H-specific values unresolved | Establish both sides separately, including former/winding build |
| Voice-coil calibration pixel diameter | Unresolved; 16 mm not currently a valid direct calibration | Identify an unambiguous physical diameter and image-plane correspondence |
| Dome/carrier indentation diameter | Observed; dimension unresolved | Pixel boundaries and local scale |
| Drive-unit outer diameter | Observed; dimension unresolved | Envelope pixel boundary and local scale |
| Phase-plug centre relative to drive-unit fixing pattern | Observable relationship | Registered pixel centres |
| Drive-unit-to-front-case transform | Hypothesised correspondence | Fit and residuals |
| Axial/Z placement | Unresolved | Side view, drawing constraint or physical measurement |

## Interpretation boundary

This registration layer should precede detailed bullet and horn-passage refinement. It establishes where the internal assembly belongs relative to the case, while leaving the acoustic geometry independently reconstructable.

Do not infer a fastener standard, hole diameter, screw axis, thread, engagement length, or hidden shoulder from the landmark correspondence. Do not assume the phase-plug centre is exactly concentric with the fixing pattern; make the offset measurable.

A successful sketch or macro execution proves only that the reference artefact is constructible. It does not validate the selected image edges, the 16 mm interpretation, the derived drive-unit diameter or physical conformance.


## Macro execution report — 2026-12-10

The user ran `build_ft17h_drive_unit_registration.FCMacro` in FreeCAD and confirmed that it executes and displays two concentric dotted circles plus three equally spaced fixing-landmark markers. The authored macro defines three concentric construction circles (nominal Ø16 mm voice-coil reference, Ø22 mm dome/carrier indentation scaffold and Ø50 mm drive-envelope scaffold). The user's report of two visible circles is retained as observed UI output; do not assume which circle is absent or hidden. Resolve this display discrepancy before interpreting the sketch as showing all three references. Macro execution is confirmed; image calibration and dimensional validation remain pending.


## Datum interpretation update — 2026-12-11

Review of the original Library drawing `fostex_FT17H.png` establishes the shared centreline as the nominal design datum for the front-case assembly. The four outer mounting holes define the flange pattern around the drawing centre; the three inner fixing positions are drawn around that same centre; and the throat, mouth and central phase-plug geometry are represented on the same axis. The CAD nominal model should encode this concentricity. Photograph-derived offsets are retained as measured residuals/uncertainty, not as independent nominal offsets.

This drawing interpretation does not provide a manufacturing concentricity tolerance. It establishes intended nominal geometry, while actual deviations remain measurable.

The nominal 16 mm voice-coil dimension is not yet an image-scale reference. The two visible magnetic-gap boundaries must be measured independently from the common centre. The 0.15–0.25 mm radial clearance range is external typical engineering context only; it is not an FT17H specification and cannot resolve both gap boundaries without the former and winding geometry.
