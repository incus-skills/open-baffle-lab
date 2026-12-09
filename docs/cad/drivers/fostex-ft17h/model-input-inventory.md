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

## Coordinate convention

The proposed initial model convention is:
- flange front face at z = 0;
- positive z points rearwards;
- horn projection extends in negative z;
- rear housing extends from the rear flange face towards positive z.

This is a modelling convention, not a physical datum established by Fostex. Align its datums to the dimension drawing before finalising axial placements.

## Provisional construction assumptions

The following values appeared in an earlier proposed FreeCAD construction scenario. They are estimates/placeholders, not drawing dimensions:

| Feature | Placeholder | Status |
|---|---:|---|
| Flange thickness | 3.5 mm | Estimated |
| Horn projection | 7.5 mm | Estimated |
| Horn throat reference diameter | 16 mm | Estimated |
| Horn shell radial wall | 2 mm | Estimated |
| Centre clearance | 16 mm | Estimated |
| Terminal block geometry | Unspecified simple blocks | Estimated placeholder |

Do not treat the horn as a validated exponential, tractrix or other acoustic profile. The initial conical shell is only a geometric placeholder.

## Proposed coordinate placement scenario

The earlier construction proposal used:
- flange from z = 0 to z = 3.5 mm;
- rear housing from z = 3.5 mm to z = 42.0 mm;
- horn mouth plane at z = -7.5 mm.

These positions are derived from the estimated flange thickness and horn projection combined with the proposed coordinate convention. They are not independent drawing dimensions. The arithmetic stack closes to 49.5 mm only under this particular datum arrangement; do not treat that closure as validation of the drawing's axial datums or hidden component geometry.

## Re-entry conditions

1. Keep the original drawing and photographs identifiable; add copies to repository source records only after checking provenance and redistribution permissions.
2. Establish exact axial dimension endpoints from the drawing before positioning the rear housing and horn.
3. Confirm the hole-centre angular arrangement from the drawing and compare it with the nominal calculation.
4. Separate drawing-defined envelope geometry from estimated internal/horn geometry.
5. Record any changed transcription as a new observation, not a silent edit.
