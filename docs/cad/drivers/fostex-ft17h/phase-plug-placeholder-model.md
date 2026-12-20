# FT17H phase-plug assembly — provisional parametric model

_Status: macro executed by user; first visual approximation reported as good; dimensional/image-registration validation remains pending._

## Purpose and boundary

This model establishes a separate, editable geometric placeholder for the phase-plug assembly. The isolated Library photograph `fostex_ft17h-phase-plug.jpg` supports the existence and broad topology of a central bullet, three radial supports and an outer carrier/ring. It is not a calibrated dimensioned source.

The model is deliberately a **scaffold**, not a dimensional reconstruction. Its numeric defaults exist only to instantiate editable geometry and expose parameter dependencies. They must not be described as measured or image-estimated physical dimensions. Replace them when a defensible registered measurement or physical observation becomes available.

The model does not include the horn wall, acoustic throat, mouth, aluminium cover or annular acoustic passage. Those remain independent geometry and evidence questions.

## Construction artefact

Macro: [`build_ft17h_phase_plug_placeholders.FCMacro`](freecad/build_ft17h_phase_plug_placeholders.FCMacro)

The macro creates three independently identifiable PartDesign Bodies:

1. `PhasePlugBullet`: revolved meridian sketch.
2. `PhasePlugSupports`: one sketch containing three radial support footprints, padded axially.
3. `PhasePlugCarrier`: annular sketch and Pad.

The local assembly axis is global Z. The bullet tip is at Z=0 and positive Z points towards its base. Support/carrier axial positions are provisional. The support count of three is photograph-observed; the equal 120° spacing and angular phase are not yet quantitatively registered.

The macro also creates `PhasePlugEvidence`, a spreadsheet that records parameter values and their evidence status. Spreadsheet cells are annotations, not live expressions driving geometry. The macro constants drive the generated Sketcher and PartDesign features; changing the constants requires rerunning the macro. Once the macro has been executed, the native sketches and features can also be inspected and edited directly in FreeCAD.

## Parameter status

| Parameter group | Current status | Evidence / next step |
|---|---|---|
| Bullet meridian profile | Scaffold-only | Register the isolated photograph; obtain side/profile views if possible |
| Bullet maximum radius and axial length | Scaffold-only | Calibrated image or physical measurement |
| Support count | Observed: three | Confirm against installed view |
| Support angular phase and spacing | Provisional | Register support centre-lines; do not hard-wire 120° as a measured fact |
| Support radial extent, width and thickness | Scaffold-only | Image registration / physical measurement |
| Carrier inner/outer radii and axial position | Scaffold-only | Register isolated and installed photographs |
| Horn throat boundary | Unresolved | Identify independently from the cover and mouth rim |
| Annular passage clearance | Unresolved, derived | Requires both plug and horn-wall profiles |

All dependent geometry must inherit the status of its parent parameters. A successful PartDesign recompute establishes only that the chosen scaffold geometry is constructible.

## Related diaphragm dome profile reference

The Library image `25.4mm_tweeter_diaphragm_example.jpg` is a qualitative reference for interpreting a dome meridian: skirt-to-crown transition, crown curvature and cap depth relative to the base chord. Its embossed pattern makes perspective and surface curvature easier to read. The generic example's 16 mm chord and 4 mm sagitta are not FT17H measurements and are not used as FT17H builder inputs.

The diaphragm itself is owned by `ft17h.components.voice_coil`, not by the phase-plug builder. Its current spherical-cap shell is an explicit provisional model choice using the existing FT17H reconstruction seeds: 20.0 mm skirt chord (10.0 mm radius), 4.5 mm cap sagitta and 9.5 mm inner shell radius. These values are not confirmed by the example image. The calculated outer sphere radius is 13.3611 mm, derived from provisional inputs. Actual FT17H dome meridian, skirt boundary and shell thickness remain unresolved.

The builder reports the dome profile model and derived geometry; the standalone voice-coil macro and top-level driver macro print that information for inspection. Both spherical-cap and station-defined B-spline implementations are available; the spherical cap remains the default. A measured FT17H meridian and a physically defensible shell-thickness model remain future work; do not imply the current spline seed is a measured or acoustically optimised profile.

## Voice-coil dome meridian alternatives

The diaphragm dome is owned by `ft17h.components.voice_coil`, not by the phase-plug builder. Its profile selector now offers `spherical_cap` (the unchanged default) and `meridian_spline` (an editable normalized station table). The latter interpolates a B-spline through skirt-to-apex stations and revolves the resulting closed meridian section to construct the shell.

Station pairs are `(radius_fraction, depth_fraction)`, beginning at (1, 0) and ending at (0, 1). The initial station table is calculated from the existing provisional 10.0 mm skirt radius and 4.5 mm sagitta; it is a convenient alternative representation of that seed, not a new measured profile or an extraction from the generic example photograph.

For both models the inner profile is the same normalized depth curve radially scaled to the provisional 9.5 mm inner skirt radius. It is not a constant-thickness offset. The actual diaphragm meridian and wall-thickness distribution remain unresolved. The generic example image continues to inform qualitative interpretation only; its 16 mm / 4 mm example dimensions are not transferred.

## What this model is for

The placeholder is useful even before its dimensions are known because it:

- preserves the feature topology;
- makes the bullet, supports and carrier separately addressable;
- exposes the parameter set that needs measurement;
- provides a location for later image-registered dimensions;
- gives a provisional assembly envelope for comparison with the installed photograph;
- makes the dependency on the horn throat explicit.

It must not be used to infer acoustic performance or validate the stock horn's flare.

## Registration and measurement

Use the assembled photograph's flange plane as the primary registration plane. Register the cover, raised horn-mouth rim and recessed throat separately because they occupy different axial planes and exhibit parallax.

Use the isolated phase-plug photograph to identify bullet/support/carrier correspondence and relative topology. Do not transfer absolute dimensions without a shared scale reference or a defensible cross-image registration.

The next measurement targets are bullet maximum diameter, bullet axial length/profile, support angular phase and cross-section, carrier inner/outer diameters and axial position. The throat clearance is derived only after the horn wall and phase-plug boundary are independently reconstructed.

## Validation status

- Macro authored on branch `investigation/ft17h-constrained-mounting-flange`.
- User reports the macro runs successfully and generates a good first approximation of the phase plug, supporting ring and arms.
- This is an initial qualitative visual assessment, not yet a dimensional validation or a claim of exact physical correspondence.
- Detailed shape-validity, save/reopen and registered image-comparison results have not been reported.
- No native FCStd document is committed.
- No native FCStd document is committed.


## User execution feedback

The user reports that the macro runs and generates a good first approximation of the phase plug, supporting ring and arms. This confirms that the scaffold is useful as a first geometric representation and that the component decomposition is directionally appropriate. It does not upgrade the generic numeric defaults to measured or image-derived dimensions. Preserve their scaffold-only status until registration or physical measurement supports specific values.

Next validation is visual correspondence against the isolated phase-plug photograph and installed assembly photograph. Record any observed differences as parameter-level refinements (bullet profile, support footprint/section and carrier ring), not as a wholesale replacement of the component structure.


## Drive-unit registration dependency

The phase-plug centre must now be located first in the drive-unit frame, then transferred into the front-case frame through the three fixing landmarks. The user identifies the three holes in `fostex_ft17h-bare-drive-with-phase-plug.jpg` as corresponding to the three hidden front-case fixing locations. The companion `fostex_ft17h-bare-drive-without-phase-plug.jpg` exposes the dome/carrier registration indentation and the nominal 16 mm voice-coil gap.

This registration is documented separately in [drive-unit registration](drive-unit-registration.md) and represented by [the reference macro](freecad/build_ft17h_drive_unit_registration.FCMacro). It does not change the current phase-plug scaffold dimensions. In particular, keep bullet, support and carrier numeric defaults scaffold-only until image registration supports upgrades.

The nominal 16 mm feature can provide a local image scale only after its exact two image boundaries have been selected. Do not conflate the voice-coil gap with the adjacent dome/carrier indentation. Drive-unit outer diameter and indentation diameter remain unresolved until those edges and the outer envelope are marked and measured. Front-view registration does not establish axial placement.


## 2026-12-14 — Unified connected part and revised bullet profile

The isolated `fostex_ft17h-phase-plug.jpg` shows the bullet with a full-diameter cylindrical barrel behind a rounded taper to the forward tip, connected by three radial arms to the annular ring. The assembly builder now retains the bullet/support/ring as editable construction sources but creates one Boolean-fused `PhasePlugUnified` output for the physical part. The exploded view moves that unified output as one object; it no longer separates the bullet, arms and ring.

The provisional bullet profile is now a 2.0 mm rounded-tip transition into a 4.0 mm constant-radius barrel, Ø8.4 mm scaffold diameter, 6.0 mm total axial length. The 4.0 mm barrel height is user-requested; the tip length and maximum diameter remain generic preliminary values, not photo-calibrated dimensions. The meridian closes on the rear axis plane to avoid an unintended diagonal closure across the bullet interior.

The drawing's top elevation has three close concentric horn-mouth lines. Scaling the innermost line against the Ø87 flange gives approximately Ø40 mm, while the next/outer lines correspond to the separate 0.8 mm wall offset and 0.8 mm flat annular land. The tractrix's internal mouth diameter is therefore changed from the previous Ø43 mm outer-ring interpretation to 40.0 mm, with status still preliminary/raster-derived. This remains an approximate raster reading, not a measured manufactured diameter.

Validation must establish that the fused FreeCAD BRep is valid and contains exactly one solid, that the support arms overlap both bullet and annular ring, that the 4 mm cylindrical barrel is present, and that save/reopen preserves the unified object. Do not promote the provisional tip length, diameter or mouth diameter to physical measurements.

## 2026-12-19 — Single-piece profile adaptation and acoustic area descriptor

The current adaptation is deliberately limited to the bullet meridian of the existing single-piece central phase plug. It is not a change to the phase-plug architecture. Preserve the observed bullet / three radial supports / annular carrier topology, the unified physical-part representation and the shared +Y / 12-o'clock angular registration. Do not substitute the patent's annular multi-slot architecture.

The current component builder represents the bullet as a pointed straight taper followed by a full-radius cylindrical barrel. The three-point meridian and all associated numeric dimensions remain provisional. The cylindrical barrel continues through the support engagement station; the bullet must not narrow to the support plane. This profile is a current editable reconstruction candidate, not a measured stock meridian. The next geometric refinement requires direct comparison with the available phase-plug photographs or physical measurement; do not replace the pointed taper with a rounded spline merely because it appears more plausible.

The pure-Python acoustic model now includes `annular_passage_area` and `annular_passage_area_profile`. These calculate the ideal axisymmetric clear area from matched axial stations containing horn inner radius and phase-plug outer radius. They deliberately require the caller to provide radii already registered to a common axial datum. They do not infer horn/plug axial registration, include the radial support blockage, calculate three separate channels, or predict acoustic impedance, phase or performance. The existing throat-only axisymmetric clear-area estimate retains the same limitation.

This is an analytical descriptor update, not a FreeCAD bullet BRep change. The current CAD geometry and its profile parameters remain unchanged pending a defensible profile correction. Pure-Python regression tests have been added; exact-head CI and any FreeCAD GUI/BRep or acoustic simulation result must be checked separately.

### Source-photo limitation recorded — 2026-12-19

Re-inspected the Library photograph `fostex_ft17h-phase-plug.jpg`. It supports the central raised bullet, three radial supports and surrounding annular carrier as observed topology. The view is predominantly axial/top-down and perspective-affected; it does not establish the bullet's axial meridian, tip curvature, length or diameter. It therefore cannot justify replacing the current pointed-taper-plus-barrel profile with a rounded or spline profile, nor calibrate the current provisional stations. The current profile remains an editable candidate pending a side/profile observation, defensible multi-view registration or physical measurement.

## 2026-12-19 — Bullet meridian downgraded to unsupported scaffold

The current three-point bullet meridian is not defensible as a stock reconstruction. Its straight line from an artificial pointed axis apex to the maximum-radius barrel is a convenient CAD construction, not an observed stock profile, a measured profile or a reliable extraction from the available images. The former wording that attributed this profile to the angled-left PNG is withdrawn: that PNG is an existing CAD view, not independent physical evidence of the stock meridian.

The available physical photographs establish useful topology and assembly context: a central raised bullet, three radial supports and an annular carrier; they do not provide a sufficiently controlled side/profile view to establish the bullet's axial meridian. The ldsound.ru dome/carrier/former photographs concern the diaphragm/carrier assembly and do not supply the missing bullet side profile. The patent's schematic geometry is not evidence for the FT17H profile.

The FreeCAD builder now marks the bullet meridian and its associated tip length, total length and maximum radius as scaffold-only/unresolved. The existing geometry is retained temporarily so the component and assembly remain buildable. Its pointed nose must not be described as stock-like or used as the baseline for acoustic interpretation. This is a metadata/provenance correction; no replacement curve has been invented and no BRep geometry has changed.

The support engagement barrel, three radial supports, annular carrier, unified physical-part output and registered +Y support datum remain unchanged. The next profile update requires either a genuine side/profile view with a usable scale and known orientation, a defensible multi-view reconstruction, or physical measurement. Until then, the correct stock meridian is unresolved.

## 2026-12-19 — Additional installed view provides bullet silhouette and registration landmarks

The Library image `fostex_ft17h-ldsound.ru-9_002.jpg` has now been identified as an important source for the bullet meridian investigation. It shows the exposed central phase-plug tip inside the dark horn interior. The contrast between the metallic bullet and black background makes the visible projected silhouette substantially easier to identify than in the previously considered axial close-up. The four flange mounting holes provide four registration landmarks on the flange plane.

This changes the evidence assessment: a useful image-derived silhouette is available and should be reconstructed before asking for another photograph. It does not yet make the silhouette a calibrated physical meridian. The camera view is oblique; the bullet lies behind the flange plane, and the horn mouth/rim and bullet occupy different depths. A planar registration derived from the four flange holes can correct the flange plane and establish its orientation, but cannot by itself remove perspective/parallax from the recessed bullet. The bullet's axial orientation and projected profile must be interpreted with this depth difference in mind.

Recommended extraction sequence:
1. Mark the four flange-hole centres and the flange outer boundary.
2. Register the flange plane using the known flange geometry and the four hole centres; record the residual and uncertainty.
3. Identify the bullet tip and both visible silhouette boundaries against the dark horn interior.
4. Establish the image camera/view direction relative to the flange plane and estimate the bullet's axial depth from other known geometry or an independent view.
5. Separate what is directly visible (projected silhouette) from any reconstructed meridian (a geometric inference from the projection).
6. Only then define candidate meridian stations, with image-derived estimates and uncertainty kept separate from measured dimensions.

The existing pointed-taper CAD profile remains scaffold-only. No new meridian or numeric dimensions are promoted in this update. The four holes are registration references, not by themselves a scale for the recessed bullet unless camera pose and depth are accounted for.

## 2026-12-20 — First installed-image silhouette trace

A first manual image-space trace has now been made from `fostex_ft17h-ldsound.ru-9_002.jpg`. In the original 500 × 440 px image, the approximate flange-hole centres are H1 (109,73), H2 (387,71), H3 (90,267) and H4 (410,266); the visible bullet tip is approximately (249,164). The first-pass left and right projected bullet boundaries are recorded, with pixel-space uncertainty and occlusion caveats, in the [2026-12-20 continuation trace](../../investigations/fostex-ft17h-reconstruction/continuation/2026-12-20-installed-phase-plug-silhouette-registration.md).

These coordinates are manual image observations, not dimensioned geometry. The four hole centres do not by themselves provide a metric projective calibration unless their corresponding flange-plane coordinates are independently known. The flange outer diameter may contribute an additional geometric constraint, but it must be fitted rather than approximated by an illustrative ellipse. Even a rectified flange plane does not remove parallax from the recessed bullet.

The lower silhouette approaches the near horn-rim boundary and is partly occluded. The trace therefore does not identify the bullet base, barrel termination or complete axial meridian. No FreeCAD profile or parameter has been changed. The pointed-taper builder geometry remains an unsupported buildable scaffold only.
