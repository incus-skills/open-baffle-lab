# FT17H axial profile and mounting-pattern specification

_Status: drawing interpretation completed for initial external-envelope modelling; several profile stations and the inner fixing pattern remain raster-derived, not dimensioned._

## Purpose and model boundary

This record converts the supplied Fostex FT17H dimension drawing into a first parameterised FreeCAD input specification. It covers the external axial envelope and the two distinct front-view fixing patterns. It is intended to support an editable geometric reconstruction, not a manufacturing drawing, a validated internal construction, or an acoustic model.

The revolved profile is an external silhouette only. Do not infer hidden wall thicknesses, internal chambers, the diaphragm/phase-plug geometry, thread forms, or material properties from this drawing. Side-view terminal tabs and other non-axisymmetric details are not part of the initial revolution.

## Source and interpretation

Primary visual source: the user's Library image `/fostex_FT17H/fostex_FT17H.png` (1385 × 626 px), inspected at native resolution and in enlarged front/side crops on 2026-12-09. The drawing is reproduced from the Fostex user manual according to the existing source inventory. The image is not currently committed to this repository; a clean clone cannot independently inspect it.

The side view establishes the endpoints of the two axial dimensions:

- **49.5 mm overall depth:** from the raised horn top reference plane to the rear-most axial face at the bottom of the rear assembly.
- **38.5 mm rear depth:** from the rear face of the mounting flange to that same rear-most axial face.

The difference is **11.0 mm**, giving the axial distance from the raised horn top reference plane to the rear face of the flange. These are endpoint interpretations from the extension lines in the side view, not a claim that either dimension is the length of a single component.

The flange front face is adopted here as the modelling datum (z=0), with positive (z) towards the rear and negative (z) towards the horn. This is a CAD convention. Under that convention, if the flange thickness is (t_f), the rear-most face is at (z=t_f+38.5) mm and the horn-top reference plane is at (z=t_f-11.0) mm. The drawing does not separately dimension (t_f).

## Drawing-defined parameters

| Parameter | Value | Evidence status | Notes |
|---|---:|---|---|
| Flange outside diameter | 87 mm | Drawing-stated | Front and side views |
| Outer case mounting-hole count | 4 | Drawing-stated | Leader says 4-Ø4.5 |
| Outer case mounting-hole diameter | 4.5 mm | Drawing-stated | Applies to the four outer holes |
| Outer mounting pitch-circle diameter | 76 mm | Drawing-stated | Front view |
| Front horn/waveguide reference diameter | 65 mm | Drawing-stated | Side view; not the throat diameter |
| Rear housing diameter | 62.5 mm | Drawing-stated | Side view |
| Rear depth from flange rear face | 38.5 mm | Drawing-stated | Endpoint interpretation described above |
| Overall depth from horn-top reference plane | 49.5 mm | Drawing-stated | Endpoint interpretation described above |
| Inner fixing feature count | 3 | Directly visible in drawing | Three separate front-view features; not part of the four-hole pattern |
| Inner fixing angular spacing | 120° | Geometrically indicated by drawing | Equal-spacing pattern about the central axis |

## Coordinate frame and outer mounting pattern

Use a right-handed frame looking at the front of the driver:

- (z) is the driver axis; (z=0) is the flange front face.
- (+z) points rearwards.
- (+x) points right in the front view.
- (+y) points up in the front view.
- Angles are measured counter-clockwise from (+x).

The outer four-hole pattern is diagonal in the front view. With (D_{PCD}=76) mm, (R_o=38) mm and (	heta_i=45°,135°,225°,315°):

| Angle | X (mm) | Y (mm) |
|---:|---:|---:|
| 45° | +26.8701 | +26.8701 |
| 135° | -26.8701 | +26.8701 |
| 225° | -26.8701 | -26.8701 |
| 315° | +26.8701 | -26.8701 |

Each hole is Ø4.5 mm. These coordinates are derived from drawing-stated inputs and the visible diagonal arrangement. They are not new measurements.

## Inner three-feature fixing pattern

The front view shows three small rectangular/radial fixing features around the central opening. They are a distinct set from the four outer case mounting holes. The enlarged drawing places their centres approximately at the top, lower-left and lower-right positions. The top feature lies angularly midway between the two upper outer mounting holes. The three features are nominally equally spaced at 120°.

Digitising the feature centres against the drawing's central axes and the known outer Ø76 mm PCD gives an initial radius of approximately **7.1 mm** (nominal inner PCD approximately **14.2 mm**). This is an image-derived estimate from the raster, not a dimensioned callout. It should be treated as a convenient first CAD value only.

For an initial nominal sketch, use:

- count (N_i=3);
- angular phase (	heta_0=90°);
- spacing (120°);
- provisional radius (R_iapprox7.1) mm;
- nominal pattern centre ((0,0)), aligned to the drawing centre axes.

Approximate nominal centres for that provisional radius:

| Angle | X (mm) | Y (mm) | Status |
|---:|---:|---:|---|
| 90° | 0.00 | +7.10 | Image-digitised centre; radius provisional |
| 210° | -6.15 | -3.55 | Image-digitised centre; radius provisional |
| 330° | +6.15 | -3.55 | Image-digitised centre; radius provisional |

**Do not assign a Ø4.5 mm diameter to these inner features.** The Ø4.5 mm callout applies to the four outer mounting holes only. The drawing's inner features are represented as rectangular/radial details; their actual drilled-hole diameter, slot geometry, counterbore/countersink, screw-head form and fastening interface are not specified here. The three-screw fastening function is established by the user's physical description and the exposed-screw photograph, but the exact feature geometry remains unresolved.

The drawing's centre axes suggest a common nominal centre for the inner pattern and the central geometry. Keep the inner-pattern centre offset as independently editable CAD parameters (for example (c_{ix},c_{iy})) rather than hard-wiring concentricity into the model. The nominal drawing placement can start at zero offset; image/photo registration and physical inspection must determine whether that is adequate for the as-manufactured assembly. The photo-based registration is across separated physical planes and must not be treated as a single-plane homography problem.

## Axial profile: initial external-envelope stations

The drawing does not dimension every transition in the silhouette. The following stations are a first digitisation of the side-view outline using the known Ø87, Ø65, Ø62.5 and axial callouts as scale references. They are deliberately split into drawing-defined anchors and image-derived stations. The latter are approximate and should remain editable.

| Station / feature | Approx. radius (mm) | Approx. z (mm) | Status / modelling note |
|---|---:|---:|---|
| Horn top raised rim outer edge | 20–21 | -7.7 | Raster-derived; top reference plane is part of 49.5 mm dimension |
| Horn sloping outer profile at flange front | 32.5 | 0 | Ø65 drawing reference; exact local profile junction is raster-read |
| Flange outer front edge | 43.5 | 0 | Ø87 / 2, drawing-derived |
| Flange outer rear edge | 43.5 | about +3.0 | Flange thickness raster-derived; not dimensioned |
| Upper rear housing barrel | about 30 | about +3 to +23.5 | Raster-derived envelope; not separately dimensioned |
| Housing shoulder / maximum lower housing | 31.25 | about +23.5 | Ø62.5 / 2 at the dimensioned lower housing |
| Lower housing outer wall | 31.25 | about +23.5 to +39.5 | Raster-derived axial extent |
| Rear housing rounded corner / transition | about 30–31 | about +40.5 | Raster-derived; use a simple editable fillet/arc |
| Rear terminal-cap/lip outline | about 25–26 | about +41.5 | Raster-derived; rear-most face anchored by 38.5 mm from flange rear |

The axial values above use an approximately 3.0 mm raster-derived flange thickness. The dimensioned rear-most face is therefore provisionally at (z\approx41.5) mm. The horn-top reference plane is approximately (z\approx-7.7) mm from the same raster reading. Their separation is approximately 49.2 mm, within about 0.3 mm of the 49.5 mm callout; this small closure discrepancy is consistent with reading thick raster lines and must not be “corrected” by silently changing a drawing dimension. For a CAD master parameter set, preserve the exact dimensioned relation (z_{rear}-z_{horn-top}=49.5) mm and leave the flange thickness/profile station values provisional until better source geometry or a physical measurement is available.

The drawing's Ø62.5 mm leader refers to the lower rear housing outline, not every cylindrical section of the rear assembly. The upper barrel is visibly narrower. The drawing does not define the internal shape or the exact rear-cap construction.

## Suggested FreeCAD parameter set and feature separation

Create a spreadsheet or equivalent parameter object with at least:

| Parameter | Initial value | Status |
|---|---:|---|
| `Flange_OD` | 87 mm | Drawing-stated |
| `Outer_PCD` | 76 mm | Drawing-stated |
| `Outer_Hole_Dia` | 4.5 mm | Drawing-stated |
| `Outer_Hole_Count` | 4 | Drawing-stated |
| `Horn_Reference_Dia` | 65 mm | Drawing-stated |
| `Rear_Housing_Dia` | 62.5 mm | Drawing-stated |
| `Depth_From_Flange_Rear` | 38.5 mm | Drawing-stated |
| `Overall_Depth_HornTop_To_Rear` | 49.5 mm | Drawing-stated |
| `Flange_Thickness` | about 3.0 mm | Raster-derived placeholder |
| `Inner_Hole_Count` | 3 | Drawing-visible |
| `Inner_Pattern_Radius` | about 7.1 mm | Raster-derived placeholder |
| `Inner_Pattern_Phase` | 90° | Drawing-visible / coordinate convention |
| `Inner_Centre_X`, `Inner_Centre_Y` | 0, 0 mm nominal | Nominal drawing centre; retain as free parameters |
| `Horn_Rim_Radius` | about 20–21 mm | Raster-derived |
| Rear profile transition stations | see table | Raster-derived placeholders |

Recommended feature decomposition:

1. Revolve an axial half-profile for the horn-incorporating front case and flange, using constrained arcs/lines and named station parameters.
2. Represent the rear housing as a separate body or a separately identifiable feature, even if initially fused for an envelope view. Its actual joint boundary should follow evidence, not convenience.
3. Create the four outer Ø4.5 mm mounting holes in their own sketch/pattern on the Ø76 mm PCD.
4. Create the three inner fixing features in a separate sketch/pattern with independent count, radius, phase and centre parameters. Until hole/slot geometry is established, represent their centres or simple non-manufacturing placeholder geometry; do not invent a drill diameter.
5. Keep the cover ring and the three driver-to-horn screws as separate assembly components when their geometry is introduced. The ring is adhesive-attached and covers the screws; it is not the fastening mechanism.

## Verification and unresolved work

- Check the axial extension-line endpoints against the original source image before changing the interpretation.
- Compare the initial revolved silhouette with the drawing side view using an overlay; do not tune the model solely by visual impression.
- Verify the outer hole centres against the exact calculated coordinates and the front-view drawing.
- Verify that exactly three inner features exist, separated by 120°, and that no inner feature has been confused with an outer mounting hole.
- Compare the provisional inner radius and centre against the exposed-screw photograph only with a registration model appropriate to the different physical planes.
- Measure the flange thickness, horn projection, rear profile transitions and inner fixing geometry on a physical unit if those values become decision-critical.
- Record model validity, dimensional comparison and physical conformance as separate validation outcomes.

No FreeCAD model, script, save/reopen test or physical measurement is claimed by this specification.
