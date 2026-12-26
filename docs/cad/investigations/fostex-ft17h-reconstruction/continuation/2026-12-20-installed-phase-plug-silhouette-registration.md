# 2026-12-20 — Installed phase-plug silhouette: first image-space trace

## Working position

This is a bounded image-analysis continuation of the 2026-12-19 identification of `fostex_ft17h-ldsound.ru-9_002.jpg`. The task is to extract what the photograph actually shows before attempting a calibrated meridian or changing the FreeCAD profile.

The source is a 500 × 440 px oblique installed-driver photograph. It shows the central metallic phase-plug projection against the dark horn interior and four flange mounting holes. An annotated 2× image was generated for review in the conversation; the annotation is a working aid, not a calibrated measurement artifact.

## Manual image-space landmarks

Approximate coordinates below refer to the original 500 × 440 px source image, origin at the top-left, with +X right and +Y down.

| Landmark | Approximate pixel coordinate | Interpretation |
|---|---:|---|
| H1 | (109, 73) | Upper-left flange-hole centre |
| H2 | (387, 71) | Upper-right flange-hole centre |
| H3 | (90, 267) | Lower-left flange-hole centre |
| H4 | (410, 266) | Lower-right flange-hole centre |
| T | (249, 164) | Visible phase-plug tip |

The hole centres are manually estimated from the visible recesses; use an initial uncertainty of approximately ±3–4 px, not sub-pixel precision. The tip landmark is approximately ±2–3 px, depending on the exact highlight/edge convention.

A first-pass projected silhouette trace, also in original-image pixels, is:

- Left boundary, tip toward the partly occluded base: (249,164), (244,166), (235,173), (226,184), (218,196), (211,207).
- Right boundary: (249,164), (256,168), (265,181), (274,195), (283,207).

These are hand-traced image points, with local contour uncertainty of approximately ±3–5 px. They describe only the visible projected edges. The lower ends approach the near horn-rim boundary and are partly occluded; they must not be interpreted as the bullet's complete base contour or barrel termination.

## What the image establishes

- A visible central tip and two high-contrast projected flanks are present.
- The tip is approximately centred in the photographed horn opening.
- Four flange-hole centres are available as planar registration landmarks.
- The lower bullet boundary is not fully visible in this view.
- The installed photograph is materially more useful for the projected bullet outline than the earlier axial isolated phase-plug photograph.

## What remains unresolved

The four hole centres are not, by themselves, a complete metric calibration. A planar projective rectification requires known corresponding in-plane coordinates or additional constraints from known flange geometry. The nominal flange outer diameter can contribute a scale/shape constraint, but its photographed edge must itself be fitted and the assumptions recorded. A simple ellipse overlay is not a substitute for a fitted projective model.

Even a successful flange-plane rectification does not rectify the recessed bullet. The bullet, horn rim and flange occupy different depths; camera pose and parallax therefore remain. The projected silhouette cannot yet be converted directly into an axial meridian, nor used to claim bullet length, maximum radius, barrel length, tip curvature or a curvature law.

## Next analysis steps

1. Refine the four hole centres and flange outer boundary with a repeatable edge/centre fitting method; retain raw pixel coordinates and residuals.
2. Establish the flange's known in-plane geometry from the driver drawing or another independently supported source. Do not infer an unknown hole pattern solely from apparent symmetry.
3. Fit a flange-plane homography and report residuals and sensitivity to landmark placement.
4. Estimate camera/view direction and the axial depth separation between flange, horn opening and bullet using independent geometry or another view.
5. Determine which part of the bullet contour can be reconstructed after accounting for the view geometry; explicitly mark occluded/unrecoverable regions.
6. Only then propose image-derived meridian stations with uncertainty intervals and provenance. Keep those distinct from physical measurements and calculated relationships.

## CAD and validation boundary

No FreeCAD geometry or parameter values were changed in this increment. The existing pointed-taper meridian remains an unsupported buildable scaffold, not a stock-profile assumption. Preserve the three radial supports, annular carrier, support engagement barrel, unified physical-part representation and +Y / 12-o'clock registration. No acoustic or BRep validation is claimed by this image analysis.

## Result

The photograph supports a manually traceable projected bullet silhouette and approximate flange-plane landmarks. It does not yet support a calibrated axial meridian. The next bounded action is geometric registration and view/depth analysis, not a CAD profile replacement.
