# FT17H CAD model-input inventory

_Status: dimensioned drawing inspected; transcription checked against the Library source image; CAD model implementation still pending_

## Source drawing

The original dimension drawing is available in the user's ChatGPT Library at:

- Folder: `/fostex_FT17H`
- File: `fostex_FT17H.png` (PNG, 196,229 bytes; inspected 2026-12-09)

The drawing is the direct source for the dimension callouts below. The source image is not yet stored in this Git repository, so a clean Git clone cannot independently inspect it. The Library copy was visually inspected for this record. The four-hole layout is drawn diagonally around the centreline.

## Drawing-defined dimensions

| Feature | Drawing callout | Status | Notes |
|---|---:|---|---|
| Mounting flange outside diameter | Ø87 mm | Drawing-stated; visually checked | Front and side views |
| Mounting holes | 4 × Ø4.5 mm | Drawing-stated; visually checked | Four holes visible in front view |
| Mounting pitch-circle diameter | Ø76 mm | Drawing-stated; visually checked | Front view |
| Front horn/waveguide reference diameter | Ø65 mm | Drawing-stated; visually checked | Side view; do not relabel as throat diameter |
| Rear housing diameter | Ø62.5 mm | Drawing-stated; visually checked | Side view |
| Rear housing depth dimension | 38.5 mm | Drawing-stated; visually checked | Preserve the drawing's endpoints/datum interpretation when modelling |
| Overall depth dimension | 49.5 mm | Drawing-stated; visually checked | Preserve the drawing's endpoints/datum interpretation when modelling |

These are drawing dimensions, not measurements taken from a physical FT17H unit. The drawing image should be added to the repository's source-artifact records if the project wants clean-clone, offline reproducibility; until then, the Library location is an external dependency.

## Additional original photographs

The same Library folder contains the following original third-party photographs, inspected as visual evidence of external construction and disassembly:

- `fostex_ft17h-ldsound.ru-1.jpg`: front view of assembled driver and horn assembly.
- `fostex_ft17h-ldsound.ru-3.jpg`: two front assemblies and a detached horn ring.
- `fostex_ft17h-ldsound.ru-4.jpg`: front assembly, exposed central body, rear motor assembly and detached ring.
- `fostex_ft17h-ldsound.ru-5.jpg`: rear motor/terminal area and separated diaphragm/phase-plug-related components.

These photographs support component separation and visible-feature interpretation. In particular, `fostex_ft17h-ldsound.ru-4.jpg` reveals the three screw locations. The user's direct physical description establishes that the case incorporates the horn, a brushed-aluminium ring is adhesively attached to cover the three screws, and the screws secure the driver assembly to the horn. The driver internals are described as a magnet/motor, an aluminium dome diaphragm and a bullet-shaped aluminium phase plug. The screw locations are photograph-observed, while their exact coordinates, axes, thread details and joint dimensions remain unresolved. The photographs do not provide scale-calibrated dimensions or prove the hidden construction of every part. The dimension drawing is sourced from the PDF user manual; the photographs depict physical drive units. Keep these source types distinct. The LdSound page reproducing the physical-unit photographs is https://ldsound.info/fostex-ft17h/; the specific disassembly photograph discussed here is https://ldsound.info/wp-content/uploads/2019/02/fostex_ft17h-ldsound.ru-4.jpg. These URLs identify the reproduced photographs, not the original photographer. Record any further source attribution and permissions before redistribution into Git.

## Isolated component photographs and cross-source geometric constraints

Four newer Library images isolate features from the earlier photographic collection. They were inspected on 2026-12-09 and are in the same `/fostex_FT17H` folder:

- `fostex_ft17h-phase-plug.jpg`: isolated bullet-shaped phase plug.
- `fostex_ft17h-bare-drive-with-phase-plug.jpg`: exposed drive assembly with the phase plug installed.
- `fostex_ft17h-bare-drive-without-phase-plug.jpg`: exposed drive assembly with the phase plug absent.
- `fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg`: front case/horn view with the cover ring removed and the three driver-to-horn fixing locations exposed.

These images are not independent dimensioned sources. Their value is that visible landmarks can be corresponded with the earlier photographs and the dimensioned manual drawing. The user identifies the following geometric relationship from those correspondences:

- The three driver-assembly-to-horn fixing holes are equally spaced (120°) and their centres lie on a common bolt circle.
- One of the three hole centres is angularly centred between two adjacent holes of the four-hole case mounting pattern.
- This midpoint correspondence constrains the angular phase of the three-hole pattern relative to the four-hole pattern. The other two positions follow from the 120° spacing; do not additionally constrain them to the remaining four-hole midpoints without evidence.

Treat this as a user-identified cross-source geometric constraint, not yet as a quantitatively registered measurement. The dimension drawing's front view independently shows the three inner fixing features around its central axes. A first raster digitisation places their centres at approximately 7.1 mm radius, with nominal phase 90° and 120° spacing. This is an image-derived estimate, not a dimensioned PCD. The inner feature diameter/slot geometry remains unresolved. The drawing suggests a common nominal centre; retain independent centre-offset parameters so concentricity is not hard-wired when comparing the physical photographs or a measured unit.

The dimensioned drawing provides calibration landmarks including the Ø87 flange perimeter, Ø76 four-hole pitch circle and four mounting-hole centres. A future registration record should identify corresponding landmarks in each isolated image, establish the transformation justified by the image plane/perspective, estimate residuals and uncertainty, and derive only those dimensions supported by image quality. Keep the original images unchanged and preserve their Library identity and provenance. They are not yet committed to Git, so a clean clone cannot inspect them.

See [Image-to-Geometry Registration](../../../../skills/image-to-geometry-registration/SKILL.md) for the reusable agent procedure. This FT17H case is an example, not a template that assumes every component uses circular or symmetric geometry.

## Coordinate convention

The proposed initial model convention is:
- flange front face at z = 0;
- positive z points rearwards;
- horn projection extends in negative z;
- rear housing extends from the rear flange face towards positive z.

This is a modelling convention, not a physical datum established by Fostex. The drawing's dimension extension lines have now been interpreted: 38.5 mm runs from the flange rear face to the rear-most face; 49.5 mm runs from the raised horn-top reference plane to the same rear-most face. The difference is 11.0 mm from horn-top reference plane to flange rear face. See [axial profile and mounting-pattern specification](axial-profile-and-mounting-pattern.md).

## Provisional construction assumptions

The following values appeared in an earlier proposed FreeCAD construction scenario. They are estimates/placeholders, not drawing dimensions:

| Feature | Placeholder | Status |
|---|---:|---|
| Flange thickness | 3.5 mm | Earlier estimated placeholder; superseded by approximately 3.0 mm raster reading |
| Horn projection | 7.5 mm | Earlier estimated placeholder; current side-view raster reading is approximately 7.7–8.0 mm from flange front datum |
| Horn throat reference diameter | 16 mm | Estimated |
| Horn shell radial wall | 2 mm | Estimated |
| Centre clearance | 16 mm | Estimated |
| Terminal block geometry | Unspecified simple blocks | Estimated placeholder |

Do not treat the horn as a validated exponential, tractrix or other acoustic profile. The initial conical shell is only a geometric placeholder.

## Proposed coordinate placement scenario

The earlier 3.5 mm flange / -7.5 mm horn placement is retained here as historical proposal only and is superseded for the first drawing-based envelope by the more explicit endpoint interpretation in [axial profile and mounting-pattern specification](axial-profile-and-mounting-pattern.md). Do not use the old stack as the current nominal axial placement.

## Current geometric specification

See [FT17H axial profile and mounting-pattern specification](axial-profile-and-mounting-pattern.md) for the interpreted axial endpoints, drawing-defined dimensions, outer four-hole coordinates, raster-derived inner three-feature coordinates, initial revolved profile stations and FreeCAD parameter recommendations. This newer record supersedes the earlier unresolved axial-datum statement and the earlier rough flange/horn placement scenario. It does not convert raster-derived values into drawing dimensions.

## Re-entry conditions

1. Keep the original drawing and photographs identifiable; add copies to repository source records only after checking provenance and redistribution permissions.
2. Compare the provisional profile and inner-pattern estimates against a registered source image or physical measurements when decision-critical.
3. Separate drawing-defined envelope geometry from estimated internal/horn geometry.
4. Record any changed transcription as a new observation, not a silent edit.


## Image-led component evidence and provisional geometry — 2026-12-10

Additional Library sources (not committed to Git):

- `fostex_ft17h-ldsound.ru-1.jpg`: oblique front photograph of the assembled unit.
- `fostex_ft17h-phase-plug.jpg`: isolated phase-plug photograph.

The assembled photograph supplies flange and mounting-hole registration landmarks and distinguishes the aluminium cover, raised horn-mouth rim, recessed passage and central phase-plug assembly. The horn-mouth rim is visibly proud of the cover. The cover is a separate component from the acoustic mouth.

| Parameter / feature | Current value or observation | Evidence status | Notes / next measurement |
|---|---|---|---|
| Aluminium cover inner diameter | 44 mm | User-supplied physical/drawing-correspondence value | Confirm edge correspondence in registered views |
| Aluminium cover outer diameter | 65 mm | User-supplied physical/drawing-correspondence value | Confirm edge correspondence in registered views |
| Cover + flange axial stack | 11.5 mm | User-supplied physical measurement | Exact contact and measurement datums to be recorded |
| Flange thickness | approximately 4 mm candidate | Drawing-scale-derived provisional estimate | Do not replace 3.0 mm macro Pad until bevel and stack datums are reconciled |
| Outer mounting-hole counterbore existence | Present; cylindrical, flat-bottom seating for non-tapered screw heads | User physical observation, corroborated by photograph | Keep separate from Ø4.5 mm through-hole definition |
| Counterbore diameter | No accepted value | Image-estimated / unresolved | Register four recess boundaries against flange plane |
| Counterbore depth | No accepted value | Image-estimated / unresolved | Estimate from oblique photograph only after perspective registration |
| Horn-mouth rim | Separate raised rim, proud of cover | Drawing/photo observation | Identify acoustic boundary and axial plane independently |
| Acoustic mouth diameter | Unresolved | Earlier ~43 mm estimate withdrawn as established value | May have confused cover ID Ø44 mm with acoustic mouth |
| Phase-plug bullet | Present, separate visible solid | Photograph-observed | Estimate contour, max diameter and axial length as editable placeholders |
| Phase-plug supports | Three radial supports visible | Photograph-observed | 120° arrangement may be used provisionally; register angular phase and cross-section |
| Phase-plug carrier/ring | Separate outer ring visible | Photograph-observed | Inner/outer diameters and axial position unresolved |
| Throat outer boundary | Unresolved | Earlier ~19.2 mm raster estimate not accepted | Re-identify after registration |
| Annular passage | Exists between plug assembly and horn wall | Geometric/physical relationship | Derived geometry; inherits uncertainty of both boundaries |

### Registration constraints

Use the flange plane and four outer mounting locations as primary registration landmarks in the oblique assembled photograph. Register cover boundaries separately. Because the cover, raised mouth and recessed throat occupy different axial planes, do not apply one planar homography to all of them as if they were coplanar. Use the technical drawing for orthographic and axial constraints, and the isolated phase-plug image for topology and feature correspondence.

### Conditional tractrix calculation

The earlier circular-tractrix calculation (approximately 11.8 mm) used assumed 43.0 mm mouth and 19.2 mm throat diameters. Those boundaries are not established; the apparent 43 mm circle may be the cover's Ø44 mm inner boundary. Retain the calculation only as a conditional mathematical example, not as an FT17H dimension. The area-equivalent-annulus calculation is not a valid geometric horn-depth estimate and is withdrawn for that purpose.

### Placeholder principle

Do not omit a feature because one or more dimensions are unresolved. Create an editable placeholder when feature existence/topology is supported, mark each parameter's provenance and status, and preserve dependencies. Dependent features inherit provisional status. The unresolved parameter list should be generated from the model/inventory and become the non-invasive measurement list; it is not a demand to measure every unknown or disassemble the unit.
