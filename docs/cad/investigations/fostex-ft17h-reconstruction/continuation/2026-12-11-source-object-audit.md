# FT17H source-level object and feature audit

_Date: 2026-12-11_  
_Branch: `investigation/ft17h-modular-assembly`  
_Scope: repository source audit of the integrated assembly macro and retained component macros._

## Audit boundary

This is a source-level audit of the committed FreeCAD macro definitions. It is **not** an audit of the user's current saved `.FCStd` document or live FreeCAD object tree. No current saved document was available to inspect in this session. The source audit must not override the user's direct clarification of what has since been constructed in FreeCAD.

The integrated reference macro is:

`docs/cad/drivers/fostex-ft17h/freecad/build_ft17h_component_assembly.FCMacro`

It is 721 lines and constructs a new document named `FT17H_Component_Assembly`. It closes an existing same-named document before recreating it. This behaviour is acceptable only as a legacy one-shot reference macro; it is explicitly excluded from the non-destructive component-builder update contract.

## Object/feature inventory in the integrated macro

| Top-level object | FreeCAD type / feature chain | Source geometry and current boundary |
|---|---|---|
| `FT17HAssembly` | `App::Part` | Parent assembly container. |
| `MountingFlange` | `PartDesign::Body` → `FlangeSection` sketch → `FlangeRevolution` → `FlangeMountingHoles` sketch → `FlangeMountingHole` PartDesign Hole | Full flange with integral bevel and four Ø4.5 mounting holes. The M4 / ISO 4762 counterbore is a provisional screw-cut selection; macro metadata warns its nominal ~4 mm depth conflicts with the provisional 3 mm flange thickness and may break through. |
| `AluminiumCover` | `PartDesign::Body` → `CoverSection` sketch → `CoverRevolution` | Separate annular cover; body placement shifted -0.8 mm in Z. |
| `TractrixHorn` | `PartDesign::Body` → `TractrixHornSection` sketch → `TractrixHornRevolution` | First-pass tractrix wall, normal-offset 0.8 mm. IDs and axial datum are provisional/raster-derived. |
| `FrontCaseOuterEnvelope` | `Part::Feature` | Hollow cylindrical shell, 1.0 mm wall placeholder, with a 29.6 × 5.3 mm terminal opening cut into its lower (-Y) side. |
| `RearHousingOuterEnvelope` | `Part::Feature` | Hollow cylindrical/tapered shell, 1.0 mm wall placeholder. |
| `TerminalBoardPlaceholder` | `Part::Feature` | Separate 29.6 × 5.3 mm × 1.0 mm visual board placeholder positioned at the case opening. It has no terminals, pads, solder details or lead attachments. This is not the terminal carrier PCB described by the user. |
| `PhasePlugBullet` | `PartDesign::Body` → `BulletProfile` sketch → `BulletRevolution` | Separate free-standing bullet approximation; profile stations are generic scaffold values. |
| `PhasePlugSupports` | `Part::Feature` containing a compound of three rotated boxes | Three distinct support solids grouped in one feature; dimensions and phase are scaffold values. |
| `PhasePlugCarrier` | `PartDesign::Body` → `CarrierAnnulus` sketch → `CarrierPad` | Separate annular carrier approximation. |
| `InitialMotorRepresentation` | `Part::Feature` | Fused cylindrical front plate/rear envelope with annular locating recess, three blind Ø2.5 × 2.5 mm visual bore cuts and three non-annular lead-relief cuts. This source object explicitly says it does not include a pole piece, winding, magnet stack, voice-coil gap or detailed motor internals. |
| `CardboardCarrierSurround` | `Part::Feature` | Separate annular surround placeholder with lead reliefs, seated at the motor-front locating recess. |
| `MechanicalReferences` | `App::DocumentObjectGroup` | Contains construction-only reference sketches: `DriverToHornScrewCentres`, `VoiceCoilNominalReference`, `CentralThreeFeatureReferences`, `HornMouthRimReference`. These are not physical solids. |
| `AssemblyEvidence` | `Spreadsheet::Sheet` | Evidence ledger; values are written as text and are not expression-linked to geometry. |

## Source-level dependencies and ownership observations

- The flange and cover are independently owned PartDesign bodies. The flange hole sketch is placed on the bevel surface at the Ø76 PCD radius; the Hole feature follows the flange revolution.
- The cover's axial placement is applied to the body after its Revolution is built.
- The horn is an independent PartDesign body. Its meridian is calculated in the macro from the mouth/throat parameters and then revolved.
- Front and rear case shells are direct Part shapes, not PartDesign feature histories. The terminal opening is cut into the front shell before it is assigned to the `Part::Feature`.
- The board placeholder is a separately assigned Part shape. It is positioned by coordinates calculated from the same cutout constants, but there is no explicit mating constraint or parametric link to the case cut.
- The phase-plug bullet and carrier are PartDesign bodies; supports are a compound Part feature. Their axial positions are calculated from the tractrix throat plane.
- The motor and carrier surround are separate Part features built from direct Part booleans. The motor shape contains its three bore cuts and three lead-relief cuts; the surround independently repeats the relief geometry. The screw reference sketch is separate construction geometry.
- The spreadsheet and custom string properties are evidence annotations, not a live parameter-expression system. Editing a spreadsheet cell does not update the model.

## Cross-check against retained component macros and records

- `build_ft17h_mounting_flange.FCMacro` is an earlier standalone flange construction using a plan sketch and Pad. It is not the same feature history as the integrated assembly macro's revolved section plus Hole feature. Do not assume the two object trees are interchangeable without comparing resulting geometry.
- `build_ft17h_phase_plug_placeholders.FCMacro` is an earlier standalone phase-plug construction. The integrated assembly macro independently reconstructs bullet, supports and carrier as separate objects. The user's current free-standing phase-plug approximation remains an extraction target, not a reason to rebuild it.
- `build_ft17h_drive_unit_registration.FCMacro` creates a reference-only Sketcher drawing and evidence spreadsheet. It does not create a pole piece or motor solid.
- `build_ft17h_front_case_profile_scaffold.FCMacro` creates a construction-only axial reference sketch, not the later hollow case or motor assembly.
- The integrated assembly macro contains a motor envelope and registration/recess/relief geometry, but its own model boundary explicitly excludes a pole piece. The user's later clarification says a motor and pole piece with registration relief have since been constructed. That later geometry is not represented by the audited macro source and must be inspected in the actual saved document or its newer construction source before extraction. Do not replace it with `InitialMotorRepresentation`.

## Reconciliation with the user's latest component status

The user's latest direct account remains authoritative for the current FreeCAD model:

**Already constructed and to be preserved**
- free-standing phase-plug approximation;
- aluminium cover;
- mounting flange including bevel;
- three hidden-screw locations;
- motor and pole piece with registration relief;
- outer case with provisional wall thickness.

**Still to construct**
- dome and voice-coil former;
- hidden screw solids and the final coordinated hole/counterbore definition;
- actual terminal carrier PCB, including its relationship to the coil leads and case slot.

Important distinctions exposed by this source audit:

1. The integrated macro's `TerminalBoardPlaceholder` is only a plain rectangular visual block. It does not satisfy the actual PCB requirement.
2. The integrated macro's motor has three small blind visual bore cuts at the fixing locations, but no screw solids. These cuts are not a verified final hole/counterbore design and must not be mistaken for the user's outstanding fastener work.
3. The macro's motor object does not contain the pole piece described by the user as already constructed. Its absence from this source is a source/document divergence, not evidence that the user's current pole piece is absent.
4. The three hidden motor screws are distinct from the four flange mounting holes.
5. The macro's `CardboardCarrierSurround` is an annular placeholder; the user's clarification of the phase-plug support's retaining/clamping role remains the governing interface interpretation.

## Extraction implications

The integrated macro is useful as a source for dimensions, feature recipes and provisional relationships, but it is not a safe canonical document to rebuild from blindly. The first extraction target cannot yet be selected from source code alone because the user's current saved geometry may contain later features absent from this macro.

Once the actual document is available, record for every object:
- internal name, label, type and owning Body/Part/group;
- Shape validity, solid count and bounding box;
- Placement in global coordinates and parent-relative placement;
- BaseFeature/Profile/Support/Link dependencies and visibility;
- parameter properties and expressions;
- whether it is physical geometry, construction/reference geometry or evidence annotation.

Then map the existing objects to stable component IDs without changing their shape or placement. The pilot builder should be selected from a component with a verified ownership boundary and minimal external dependencies. The current source suggests the cover or phase-plug bodies may be tractable extraction candidates, but that is only a hypothesis until the live object tree is inspected.

## Validation boundary

This audit reads source definitions only. It does not establish that the integrated macro has been executed successfully in FreeCAD 1.1.3, that its booleans/revolutions recompute, or that its generated shapes fit. The user's earlier execution of the separate front-case profile scaffold does not validate the integrated macro.

The next required artefact is the current saved `.FCStd` document (or a live FreeCAD/Neko inspection session). Without it, an object-level audit of the current model and a shape-preserving extraction plan cannot be honestly completed.
