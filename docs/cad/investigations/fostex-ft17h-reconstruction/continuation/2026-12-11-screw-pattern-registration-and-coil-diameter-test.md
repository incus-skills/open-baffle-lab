# FT17H — screw-pattern registration and voice-coil diameter test

_Date: 2026-12-11_  
_Working branch: `investigation/ft17h-constrained-mounting-flange`  
_Status: first-order cross-image registration performed; 16 mm is geometrically more consistent with the visible annular feature than 25 mm, pending higher-confidence edge and landmark measurement._

## Question

Test the retailer-listed 25 mm voice-coil diameter against the visible magnetic-gap/carrier geometry by using the three drive-unit fixing screws as common landmarks between the exposed rear drive photograph and the exposed front-case photograph. The user explicitly directs that ferrofluid is outside the scope of this physical-geometry reconstruction.

## Source assets

The following original Library images were materialized for direct pixel inspection; they remain Library assets and were not copied into the repository:

- `/fostex_FT17H/fostex_ft17h-bare-drive-without-phase-plug.jpg` — 444 × 439 px.
- `/fostex_FT17H/fostex_ft17h-bare-drive-with-phase-plug.jpg` — 356 × 348 px.
- `/fostex_FT17H/fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg` — 460 × 458 px.
- `/fostex_FT17H/fostex_FT17H.png` — 1385 × 626 px dimension drawing.

The dimension drawing gives the outer four-hole mounting PCD as Ø76 mm. The owner-manual drawing also labels the FT17H as a “16 mm horn tweeter”; this wording does not itself specify a voice-coil diameter. The Solen retailer page explicitly lists a 25 mm voice-coil diameter. These are distinct source claims and should not be conflated.

## Landmark selection and first-order registration

Approximate manually selected pixel centres in the front-case photograph:

- Three inner driver-fixing locations: (245, 85), (106, 270), (331, 291) px.
- Four outer flange mounting-hole centres: (116, 73), (382, 108), (76, 342), (347, 382) px.

A least-squares circle through the four outer-hole centres gives an approximate centre (231.1, 227.8) px and radius 192.8 px. Using the drawing's Ø76 mm PCD (38 mm radius), the front-case image scale is approximately 5.07 px/mm.

Approximate manually selected centres in the bare-drive-without-phase-plug photograph for the three corresponding fixing screws are (220, 30), (94, 291), and (399, 278) px. Their circumcircle has centre approximately (243.0, 202.0) px and radius 173.5 px.

The three front-case fixing landmarks have a circumradius of approximately 131.0 px. Treating the three landmarks as the same physical pattern gives a first-order rear/front image scale ratio of 173.5/131.0 ≈ 1.324. The inferred rear-drive image scale is therefore approximately 6.72 px/mm.

This is a similarity-scale estimate, not a completed homography or a precision calibration. Landmark coordinates are manual selections; the photographs are not orthographic, and the rear plate, exposed gap and front-case features may occupy different axial planes. The three-point circumcircle fits do not provide an independent residual test: three points define a circle exactly. The fourth outer mounting holes provide the independent drawing-based scale anchor in the front-case image.

## Annular feature measurements

In the without-phase-plug photograph, the central annular feature is approximately centred near (230–233, 179–182) px. First-pass visual edge selections give:

- inner opening diameter: approximately 82–88 px;
- outer boundary of the dark/metallic annular feature: approximately 112–116 px.

At 6.72 px/mm these correspond to:

- inner opening: approximately 12.2–13.1 mm;
- outer annular boundary: approximately 16.7–17.3 mm.

The edge ranges are deliberately retained rather than reporting false precision. The visible annulus is not yet proven to be the two actual magnetic-gap boundaries; it may include a carrier or pole-piece transition. A dedicated edge-selection pass is still required.

## Interpretation

The first-order screw-pattern registration does **not** support a 25 mm diameter for either of the two central circular boundaries currently visible in the bare-drive photograph: 25 mm would correspond to about 168 px at the inferred scale, substantially larger than the observed 112–116 px outer annular boundary.

The observed outer annular boundary is instead close to 16 mm. This makes the 16 mm figure a plausible description of that central feature, but does not prove it is the voice-coil diameter. The owner-manual wording “16 mm horn tweeter” is not an explicit voice-coil specification. Conversely, the Solen 25 mm voice-coil listing remains a conflicting secondary-source claim; the retailer's 25 mm field may refer to a diaphragm/dome class or may be an incorrect generic specification. Do not silently choose either interpretation.

The present result is sufficient to reject using 25 mm as the pixel calibration for the visible outer annular boundary. It is not sufficient to declare the physical voice coil itself 16 mm or to identify the former/winding convention.

## Modelling consequences

- Keep the shared nominal centreline as the CAD datum.
- Retain the 25 mm retailer claim as a conflicting source assertion, not a driving geometric constraint.
- Retain 16 mm as a candidate nominal diameter associated with the approximately 17 mm outer annular feature, with correspondence still unresolved.
- Mark the prior Ø16 mm macro circle as a candidate annotation, not a validated voice-coil boundary.
- Do not change physical solids or assign either annular edge as the winding/coil edge until the ring topology is resolved.
- Ignore ferrofluid properties and volume for this geometry task.

## Next measurement pass

1. Select the three screw centres more precisely (hole centres rather than screw-head highlights) in both views and compute a least-squares similarity transform with per-landmark residuals.
2. Use the front-case four-hole Ø76 PCD to validate scale and orientation; retain perspective residuals rather than forcing the pattern.
3. Fit the inner and outer visible annular boundaries independently in the rear photograph (circle/ellipse as warranted), with edge-selection uncertainty.
4. Compare the measured annular boundaries with the transformed centre and with the phase-plug centre in the companion image.
5. Determine whether the outer annular edge is the voice-coil winding/former boundary, a magnetic pole/top-plate boundary, or a carrier transition. Only then promote a voice-coil diameter convention.
6. If the retailer's 25 mm value is retained, identify the physical feature it could describe in the actual assembly; do not use it as a gap scale merely because the product listing labels it “voice coil diameter”.

No FreeCAD solid dimensions were changed in this work unit. No ferrofluid modelling was undertaken.


## Registration correction — 2026-12-11

A closer inspection of the dimension drawing and source photographs exposed a feature-association error in the first-pass note above. The drawing's three small central rectangular features are not the three drive-unit fixing screws visible in the exposed front-case photograph. The earlier approximately 7.1 mm raster radius therefore must not be used as the radius of the photographed three-screw fixing pattern. It belongs to a different central drawing feature and its physical role remains to be identified.

The three user-identified corresponding fixing locations are the larger-radius three-screw pattern visible in the exposed front-case and rear-drive photographs. Manual first-pass centre selections are:

- Front-case fixing centres: (245, 90), (105, 265), (331, 278) px.
- Rear-drive screw centres: (220, 30), (82, 295), (397, 278) px.
- Front-case outer flange mounting-hole centres: (85, 72), (378, 110), (74, 331), (347, 379) px.

A least-squares circle fit gives approximate radii of 126.8 px for the front-case three-screw pattern, 177.0 px for the rear-drive three-screw pattern, and 195.1 px for the front-case outer four-hole pattern. The drawing's Ø76 mm PCD has 38 mm radius. The front-case scale is therefore approximately 195.1/38 = 5.13 px/mm. The corresponding physical three-screw radius is approximately 126.8/195.1 × 38 = 24.7 mm. Transferring that pattern radius to the rear-drive image gives approximately 177.0/24.7 = 7.16 px/mm (about 7.17 px/mm using unrounded values).

The three-point similarity fit has roughly 10 px RMS landmark residual with these manual picks. The affine fit absorbs all three pairs exactly and is therefore not an independent residual test; its principal scales are approximately 1.48 and 1.32, indicating perspective/selection distortion. The pattern-radius ratio is retained as a first-order isotropic scale estimate, not a precision camera calibration. The four outer mounting-hole centres also have several-pixel radial residuals, so the Ø76-based scale inherits manual selection and perspective uncertainty.

Revised annular diameters at approximately 7.16 px/mm:
- inner opening, approximately 80–88 px: 11.2–12.3 mm;
- outer annular boundary, approximately 112–116 px: 15.6–16.2 mm.

The conclusion is unchanged but the numerical estimates are corrected: 25 mm is substantially larger than either visible central boundary; the outer annular boundary is close to 16 mm. This still does not prove that the outer edge is the former or winding boundary. The 16 mm manual product-type wording is not an explicit coil specification; Solen's 25 mm coil listing remains a conflicting secondary-source assertion.

The registration macro's three fixing landmarks must use an approximately 24.7 mm radius, not 7.1 mm. The image-derived front-case phase is approximately 281° in the adopted +X-right/+Y-up frame; retain it as provisional. The earlier 7.1 mm central feature must remain separately represented/unresolved rather than being conflated with the fixing pattern.

No physical solid dimensions were changed. Ferrofluid remains outside the user's modelling scope.


## Annular edge refinement — 2026-12-11

A radial intensity-gradient pass was run on the without-phase-plug photograph, sampling 360 radial directions about the fitted annular centre (approximately x=233.6, y=201.2 px). The strongest inner transition has median radius ~47.6 px (10th–90th percentile ~45.5–50.0 px); the outer transition has median radius ~57.8 px (10th–90th percentile ~56.0–61.3 px). These are edge-transition picks, not machined-edge metrology; the annulus is reflective and non-uniform, so angular variation includes illumination and edge ambiguity.

Using the corrected rear-drive scale ~7.16 px/mm gives median diameters of approximately 13.3 mm for the inner transition and 16.2 mm for the outer transition. Approximate 10th–90th percentile diameter ranges are 12.7–14.0 mm and 15.6–17.1 mm respectively. The outer boundary remains close to 16 mm and far below 25 mm. The inner opening is larger than the earlier 11.2–12.3 mm estimate; that earlier inner-edge estimate is superseded by this radial-profile pass. The coil/former/winding correspondence of either edge remains unresolved.



## Phase-plug view registration — 2026-12-11

The companion `fostex_ft17h-bare-drive-with-phase-plug.jpg` (356 × 348 px) was inspected separately. The three drive-unit fixing screw centres are the upper screw and the two lateral/lower screws on the exposed circular plate. They are approximately (185, 29), (73, 232), and (312, 226) px. The small central fastener on the terminal strip is **not** one of these three fixing screws; an earlier tentative pick of the terminal hardware would produce a misleading circle centre.

A circle through the three selected screw centres gives:
- centre: approximately (190.9, 164.6) px;
- radius: approximately 135.8 px.

Using the already established physical screw-pattern radius of ~24.7 mm gives a local scale of ~5.50 px/mm for this smaller source image. This is internally consistent with its reduced raster size relative to the 444 × 439 px without-phase-plug image.

The central circular carrier/ring appears centred close to (193–195, 163–165) px. The visible phase-plug/bullet axis is approximately (194–196, 158–161) px. These are manual visual centre estimates, not sub-pixel fits: the surface is reflective, partly occluded by the phase plug/support arms, and the photograph is oblique. Relative to the three-screw circumcentre, the carrier centre is within roughly 0.4–0.8 mm; the apparent phase-plug centre is displaced upward by roughly 0.6–1.1 mm in the image plane. That apparent offset is not yet evidence of a physical eccentricity: perspective, non-coplanar features, occlusion, and manual centre selection are comparable explanations.

The result supports a useful distinction:
1. the nominal CAD datum remains the common acoustic/flange centreline inferred from the dimension drawing;
2. the screw-circle centre is a photograph-derived registration estimate;
3. the visible phase-plug centre is a separate observation whose small apparent offset must be retained as a residual, not silently forced to zero or promoted to a manufacturing deviation.

The phase-plug image therefore does not overturn the nominal concentricity datum. It gives a first-order check that the phase-plug/carrier assembly is located near the drive-unit fixing pattern centre. Refine with a projective registration and better edge/axis picks before assigning an offset parameter. No solid dimensions were changed.


## Cross-view affine centre check — 2026-12-11

The phase-plug and without-phase-plug photographs were compared directly using the three corresponding fixing-screw centres. The current manual correspondences are:

| Feature | With phase plug (px) | Without phase plug (px) |
|---|---:|---:|
| Upper fixing screw | (185, 29) | (220, 30) |
| Left/lower fixing screw | (73, 232) | (82, 295) |
| Right/lower fixing screw | (312, 226) | (397, 278) |

The three pairs define an affine transform from the with-phase-plug image into the without-phase-plug image. Its linear part has principal scale magnitudes approximately 1.32 and 1.28, with modest shear/rotation. This is compatible with the different image sizes and modest view/perspective differences, but the three-point fit has zero independent residual degrees of freedom: it cannot validate the landmark picks or the transform.

Applying this transform:
- A visually selected phase-plug/bullet axis near (195, 163) px maps to approximately (239.6, 201.7) px.
- The without-phase-plug annular centre from the radial edge pass is approximately (233.6, 201.2) px.
- The transformed phase-plug axis is therefore about 6 px (~0.8 mm at the without-phase-plug scale) to the right of the annular centre.
- The transformed three-screw circumcentre maps close to the annular centre, but that comparison is not independent because both derive from the same three screw picks.

This small centre mismatch is not sufficient to establish a real offset. The selected phase-plug axis is visually uncertain because the reflective bullet is partly occluded by its support arms; the two images are not calibrated orthographic views; and the affine transform is exactly determined by only three pairs. The result is best treated as a *registration residual to investigate*, not a physical eccentricity or a reason to move the nominal CAD axis.

A feature-based SIFT/RANSAC homography attempt was also tested. The inliers clustered mainly on background texture and the terminal region, not sufficiently around the central assembly; it is rejected as an independent central-geometry registration. A useful next registration needs additional manually verified common landmarks on the drive plate (e.g. outer perimeter/edge transitions and terminal-block geometry), or a controlled near-normal photograph with a scale in the same plane.

No solid geometry or nominal datum was changed. The phase-plug centre, annular centre and screw-pattern centre remain separate evidence quantities.
