# FT17H drive-unit registration and internal-diameter scaffold

_Status: evidence relationship identified; reference macro authored; quantitative cross-image registration pending._

## Purpose

Establish a shared front-view coordinate frame connecting the drive-unit internals to the horn-incorporating front case. This is a registration layer, not a new claim about the driver's internal construction and not a solid reconstruction.

The user identifies the three fixing holes visible in `fostex_ft17h-bare-drive-with-phase-plug.jpg` as corresponding to the three hidden front-case fixing locations previously derived from the drawing and exposed-case photograph. The phase-plug centre and supporting assembly are visible in the same drive-unit view. The companion photograph `fostex_ft17h-bare-drive-without-phase-plug.jpg` exposes the central dome/voice-coil carrier registration indentation and the nominal 16 mm voice-coil gap.

## Evidence roles

| Source | What it contributes | Limitation |
|---|---|---|
| `fostex_FT17H.png` | Front-case inner three-feature pattern; initial radius about 7.1 mm and 120° spacing | Radius is raster-derived, not dimensioned |
| `fostex_ft17h-bare-drive-with-phase-plug.jpg` | Three drive-unit fixing landmarks, phase-plug centre and their relationship | Photograph perspective; landmarks require centre/scale registration |
| `fostex_ft17h-bare-drive-without-phase-plug.jpg` | Exposed central carrier indentation and voice-coil gap | Exact pixel edges corresponding to the nominal 16 mm dimension must be explicitly selected |
| `fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg` | Exposed front-case fixing locations and their relation to the case | Different view/plane; parallax and perspective remain |
| `fostex_ft17h-ldsound.ru-1.jpg` | Assembled outer flange/case registration context | Oblique assembled view; not a single-plane calibration for recessed internals |

The Library images are not committed to the repository. Their Library paths and source identities must remain in the evidence record.

## Coordinate frame and registration hypothesis

Use the front-view frame already adopted in [the axial profile and mounting-pattern specification](axial-profile-and-mounting-pattern.md):

- origin: nominal centre of the driver/front case;
- +X: right in front view;
- +Y: up in front view;
- +Z: rearwards;
- angular phase measured counter-clockwise from +X.

The three drive-unit fixing landmarks and the three front-case fixing features are a user-identified correspondence. Treat the correspondence as a testable registration constraint, not as permission to force exact coincidence. Preserve:
- independent drive-pattern and front-case-pattern centre offsets;
- independently adjustable pattern radius and angular phase;
- residuals for each matched landmark;
- image identity, selected pixel centres, calibration boundary and uncertainty.

The existing approximately 7.1 mm inner-pattern radius is an image-derived estimate from the drawing. It is not a dimensioned value. Cross-photo registration should test it. Do not silently replace it with a different radius or constrain the two patterns to coincide if the photographs show a residual.

## 16 mm voice-coil reference and internal envelope

The user identifies a nominal 16 mm voice-coil gap in the photograph without the phase plug. Use this as a local image calibration only after selecting the two exact visible boundaries to which the 16 mm specification applies.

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
4. Identify the two exact image boundaries represented by the nominal 16 mm voice-coil gap in the without-phase-plug image; record pixel diameter and edge-selection rationale.
5. Mark the dome/carrier registration indentation's inner and outer boundaries independently.
6. Mark the drive-unit external envelope boundary, taking care not to include connector tabs or shadows.
7. Calculate a first-order local scale from the selected 16 mm reference; derive the indentation and envelope diameters with uncertainty.
8. Compare the drive-unit fixing-pattern radius/phase with the front-case pattern. Report each landmark residual and the fitted centre/rotation; do not suppress non-rigid residuals.
9. Locate the phase-plug centre relative to the drive-unit pattern, then transfer it into the front-case frame using the measured registration transform.
10. Keep axial placement as a separate unknown. Front-view registration does not establish Z position.

## Current parameter status

| Parameter | Status | Next evidence |
|---|---|---|
| Three drive-unit fixing landmarks | User-identified correspondence | Pixel centres in source photograph |
| Front-case three-feature pattern count and 120° arrangement | Drawing-visible | Confirm individual centre coordinates |
| Front-case pattern radius ~7.1 mm | Image-estimated | Cross-photo residual check |
| Voice-coil gap nominal 16 mm | User-identified | Confirm exact image edges and nominal dimension convention |
| Voice-coil calibration pixel diameter | Unresolved | Image edge selection |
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
