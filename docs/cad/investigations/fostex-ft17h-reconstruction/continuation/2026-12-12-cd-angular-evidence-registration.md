# 2026-12-12 — C/D angular evidence registration: bare-drive front view

## Question and evidence boundary

The user identified the Library image `fostex_ft17h-bare-drive-without-phase-plug.jpg` as the front-view evidence source for registering the two motor-front wire-relief features C and D.

The original JPEG was retrieved from `Library → fostex_FT17H` and inspected at native resolution: **444 × 439 px**. The image remains in the user's Library and is not copied into Git.

The image is useful for feature correspondence and an image-local angular estimate. It is not a calibrated drawing or a physical measurement. The front view is not perfectly registered: the centre estimated from the central concentric A/B features is visibly offset from the centre of the outer motor plate/case. This may reflect camera perspective, parallax between axial planes, or imperfect centre selection. No perspective correction, scale calibration or physical datum transfer is available.

## Candidate feature interpretation

The photograph shows the two lower semicircular interruptions/protrusions at the lower boundary of the concentric carrier-locating feature B, adjacent to the purple terminal carrier. These are treated as candidate C and D landmarks because their count, position at the lower boundary of B, and relation to the carrier/terminal region are consistent with the user's A–D topology description.

This remains a visual correspondence, not proof of the detailed machined profile or of which visible edge is the exact tangent construction point. The pixel picks below are deliberately recorded as manual candidates, not metrology.

## Manual image-space picks

Coordinate convention: source-image pixels, origin at upper-left, +X to the right, +Y down. For angular calculation, the image Y coordinate is inverted so +Y points upward. The central A reference centre is provisionally picked at approximately (236, 203) px from the concentric circular boundaries.

| Landmark | Candidate pixel point | Centre-relative vector (image +Y up) | Image-local angle |
|---|---:|---:|---:|
| A centre | (236, 203) px | (0, 0) px | — |
| C candidate farthest point | (193, 303) px | (-43, -100) px | 246.7° |
| D candidate farthest point | (302, 283) px | (+66, -80) px | 309.5° |

Angles use `atan2(y_up, x)`, modulo 360°, measured counter-clockwise from image-right. They are **image-local candidate rays**, not CAD angles. The approximate angular separation is 62.8°.

The picks carry several-pixel uncertainty from glare, edge ambiguity and the unresolved exact tangent-point definition. A ±4 px perturbation at this radius corresponds to a few degrees of angular variation; the figures should therefore be read as approximately 247° and 310°, not as precise angular dimensions.

## Comparison with existing CAD parameters

The motor builder currently retains C/D angle seeds of 281° and 101°. These are explicitly marked construction placeholders. The photograph does not support retaining them as image-registered angles: the manually selected image-local candidate rays differ materially, and the image's orientation has not been tied to the motor builder's local XY datum.

**No CAD parameter was changed in this increment.** In particular, the existing 281°/101° values remain untouched and must not be relabelled as measured or image-derived. The current geometry can still be inspected with those placeholders, but the values are not evidence-backed registration.

## What is required before changing the builder

1. Confirm that the two selected lower semicircular features are indeed C and D, rather than adjacent carrier/edge details.
2. Establish the exact tangent-point convention on the visible feature boundary. The current points are manual outermost-point candidates.
3. Establish a reproducible image-to-component orientation datum. The image-right/image-up frame is not yet mapped to the motor builder's local +X/+Y axes.
4. Prefer a second view or physical inspection to resolve the apparent centre offset between the central A/B features and outer motor plate. If a second image is used, register it independently and report residuals; do not force a fit.
5. Only then update the two independent angular parameters and the corresponding motor/carrier-surround shared geometry. Keep C and D independent; do not impose diametric opposition.

## Status

- Image retrieved and visually inspected: yes.
- Native resolution preserved: yes.
- Candidate C/D feature correspondence: provisional.
- Manual image-local centre and tangent-point picks: recorded above.
- Image-local angular estimates: provisional, approximately 246.7° and 309.5°.
- Image-to-CAD orientation transform: unresolved.
- Perspective/parallax correction: not performed.
- Physical dimensions or millimetre scale: not inferred.
- Motor or carrier-surround CAD source changed: no.
- FreeCAD execution/CI triggered: no; this is an evidence-registration record only.

## Resume point

Obtain confirmation of the C/D feature identities and a stable component orientation datum before changing the builder. If either remains ambiguous, preserve the current placeholder angles and add a measurement/observation requirement rather than manufacturing certainty from this single photograph.
