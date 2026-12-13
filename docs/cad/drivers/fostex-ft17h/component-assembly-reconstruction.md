# FT17H component assembly reconstruction

_Status: component-oriented FreeCAD macro extended through an initial motor-front/interface and rear-envelope representation; FreeCAD execution and drawing-overlay validation pending._

## Source and coordinate frame

Primary drawing: the user's Library file `/fostex_FT17H/fostex_FT17H.png` (front plan and side elevation). The model uses the established frame: X/Y are the front-view plane, Z=0 is the flange front face, +Z points rearwards, and the horn/cover projects into negative Z.

The two orthogonal views are interpreted together. The front view constrains concentric diameters and fixing patterns; the side elevation constrains axial stations, shoulders and external bevels. Photograph evidence is used for the phase-plug topology and the separate driver-to-horn screw pattern. The drawing-stated 49.5 mm overall depth and 38.5 mm rear depth are both retained. Together with the provisional 3.0 mm flange thickness, these locate the horn-mouth top at Z=-8.0 mm relative to the flange front-face datum: Z = 3.0 + 38.5 - 49.5. The axial station therefore inherits the provisional status of flange thickness.

## Components generated

| Component | FreeCAD representation | Evidence / boundary |
|---|---|---|
| Mounting flange | PartDesign Body, revolved XZ section and PartDesign Hole feature | Ø87 OD and 4 × Ø4.5 through-holes on Ø76 PCD are drawing-stated. The holes use a bevel-side ISO 4762 M4 socket-head-cap-screw counterbore definition in PartDesign Hole; M4 remains a provisional candidate, not an identified original fastener. The 3.0 mm plate thickness is raster-derived and may be insufficient to retain the standard counterbore floor. The plate retains Ø87 OD throughout. An integral annular shoulder on its front face slopes from Ø87 at the flange perimeter to Ø65 at the cover OD over 0.8 mm axial height; radial run 11.0 mm is derived from the two diameters. |
| Aluminium cover | Separate PartDesign Body and 360° Revolution | Ø65 OD, Ø41.5 ID and 7.1 mm axial section height are user-scaled measurements. Its own main external bevel is retained; the additional 0.8 mm bevel is not part of this component. |
| Tractrix horn passage | Separate PartDesign Body and 360° Revolution | Mouth ID Ø43.0 mm remains a provisional raster-derived reading. Throat ID is approximately Ø16.9 mm, identified by the user as the first concentric circle outside the phase plug in the front view. Circular tractrix expansion gives approximately 14.33 mm axial depth. A 0.8 mm normal-offset wall is a user-specified first-pass assumption. Not asserted as the manufacturer's actual flare. |
| Front case / horn-incorporating case | Separate hollow Part feature shell with terminal-board opening | Outer radius 30.0 mm and Z stations 3.0–23.5 mm are raster-derived. 1.0 mm wall is an established parameter placeholder, not a measured thickness. The 29.6 × 5.3 mm terminal opening is centred and located 22 mm from the rear datum; lower-side orientation is a photo-based visual placeholder. |
| Rear housing | Separate hollow cylindrical/tapered Part feature shell | Ø62.5 and 38.5 mm rear depth are drawing-stated. Intermediate station and rear-cap radius are raster-derived. 1.0 mm wall is the same parameterised placeholder; internal motor/chamber details remain approximate. |
| Initial motor representation | Separate Part feature with a cylindrical front interface and provisional rear envelope | Fit-constrained visual envelope; three blind bore placeholders at the registered fixing locations; annular carrier-surround recess and non-annular lead reliefs. Dimensions remain provisional; bores are not threaded. |
| Cardboard carrier surround | Separate annular Part feature | User-identified component and clamp relationship; radii and thickness are visual placeholders seated in the motor-front recess. |
| Phase-plug bullet | Separate PartDesign Revolution | Bullet topology is photograph-observed; profile values remain generic model-scaffold placeholders. Its base is placed 0.8 mm behind the throat plane and its profile extends rearwards (+Z); this axial offset is a scaffold placeholder. |
| Phase-plug supports | Three separate rectangular solids in a grouped Part feature | Three supports are photograph-observed; dimensions and phase remain scaffold placeholders. They are positioned behind the throat plane. |
| Phase-plug carrier | Separate PartDesign annular Pad | Ring topology is photograph-observed; dimensions and axial offset behind the throat remain scaffold placeholders. |
| Central front-view features | Separate construction-only reference sketch | Three features and 120° spacing are drawing-visible; approximately 7.1 mm radius is raster-derived. Exact slot/hole geometry and diameter remain unresolved. |
| Motor-front fixing holes | Three blind bore placeholders cut into the initial motor-front solid | Three locations are cross-identified in photographs; radius ≈24.7 mm and phase ≈281° are image-registration provisional. Ø2.5 × 2.5 mm is only a visible cut placeholder, not a tap-drill or thread specification. |
| Raised horn-mouth rim | Separate construction reference circle | Radius 21.5 mm follows the provisional Ø43.0 mm mouth ID; Z=-8.0 mm follows the overall/rear depth relation and provisional flange thickness. It remains separate from the aluminium cover. |

## Established component inventory and current macro coverage

The assembly macro is a partial component projection, not yet a complete representation of all previously established FT17H features. The following inventory preserves the distinctions made during the drawing/photo registration work:

| Established component or feature | Current macro representation | Coverage status |
|---|---|---|
| Mounting flange and four flange fixing holes | Revolved flange Body and PartDesign Hole feature | Present; hole geometry still requires live validation |
| Aluminium cover, including its external bevel | Separate revolved Body | Present as a provisional section |
| Raised horn-mouth rim | Construction reference circle only | Reference present; physical rim component/section not modelled |
| Internal acoustic horn passage | Separate tractrix revolved wall | Present as an unverified first-pass profile; curvature interpretation is under review |
| Front case / horn-incorporating case | External cylindrical surface only | Partial; no complete case solid or internal interfaces |
| Rear housing | External cylindrical and tapered surfaces only | Partial; no complete housing solid or internal motor/chamber |
| Initial motor representation | Separate Part feature combining a provisional motor-front plate and rear cylindrical envelope | Present as a fit-constrained visual placeholder; outer radius and axial extent are not measured or manufacturer-defined |
| Three drive-unit fixing holes / registration landmarks | Three blind bore placeholders in the motor-front solid at provisional radius 24.7 mm and phase ≈281° | Physical hole locations represented; bore diameter/depth are visual placeholders; thread, tap-drill and engagement remain unresolved |
| Voice-coil gap | No dedicated Ø16 reference or physical feature | Missing; earlier registration scaffold included a nominal Ø16 reference, with its physical interpretation still provisional |
| Cardboard carrier surround | Separate annular placeholder seated in the motor-front locating recess | Present as a topology/interface placeholder; radii and thickness are not measured |
| Dome / diaphragm | Not modelled | Still missing as a component; remains an identified physical part with insufficient section dimensions for a solid |
| Dome/carrier registration indentation | No dedicated Ø22 reference or geometry | Missing; earlier registration scaffold included a Ø22 placeholder |
| Phase-plug bullet | Separate revolved placeholder | Present; profile remains generic |
| Phase-plug three arms/supports | Three rectangular solids | Present; geometry remains generic |
| Phase-plug carrier | Separate annular Pad | Present; dimensions remain generic |
| Three central front-view features | Construction-only reference sketch | Reference present; exact slot/hole form and dimensions unresolved |
| Driver-to-horn screw positions | Three physical blind bore placeholders in the initial motor-front solid; a separate sketch retains their centres | Locations represented as geometry; screw solids and thread specification are not modelled |
| Terminal tabs and original fasteners | Not modelled | Missing; require source/physical evidence before geometry is asserted |

The macro also contains a raised-rim reference circle. The three driver-to-horn fixing locations are no longer construction markers alone: they are represented by blind bore placeholders in the motor-front solid, while their separate sketch remains an inspection reference. Do not conflate this pattern with the four flange mounting holes or the three central front-view features.

This inventory is a coverage audit, not an instruction to invent dimensions. Unresolved parameters are retained as named editable placeholders where possible; the dome/diaphragm, voice-coil gap, magnetic circuit, terminal tabs and detailed internal motor parts remain outside this initial representation.
## Flange-to-cover bevel correction

The user clarified the location and endpoints of the additional 0.8 mm bevel: it starts at the **Ø87 mm outside diameter of the mounting flange** and connects to the **Ø65 mm outside diameter of the aluminium cover**. It belongs on the top of the flange at the cover-mating transition, not on the aluminium cover.

The first implementation was wrong: it used the sloping segment as the flange's outer boundary, reducing the flange OD across the axial section, and its slope was inverted. That implementation is superseded.

The corrected macro retains a full Ø87 mm flange plate throughout its 3.0 mm provisional thickness. It adds the bevel as an integral annular shoulder on the front face: the shoulder runs from the flange perimeter at radius 43.5 mm to the cover perimeter at radius 32.5 mm, with the inner end 0.8 mm forward of the flange face. The 11.0 mm radial run is derived from the two diameters. The cover is positioned so its Ø65 mm outer edge meets the inner end of this shoulder. The aluminium cover no longer carries the extra short bevel; its own main external contour remains distinct.

The side elevation supports this orientation: the flange remains full-width, while the sloping transition is confined to the annular front-face region between the Ø87 flange perimeter and Ø65 cover edge. The flange thickness (3.0 mm) and some cover section stations remain provisional. FreeCAD execution and visual overlay comparison are still required; the corrected profile has not yet been recomputed in FreeCAD.

## First-pass tractrix horn geometry

The horn passage is now represented as a separate revolved wall rather than left entirely unmodelled. The front-view concentric boundaries are provisionally interpreted as Ø43.0 mm mouth ID and approximately Ø16.9 mm throat ID. The user identifies the first concentric circle outside the phase plug as the throat; this is an approximate view-derived dimension, not a labelled drawing callout. They must be checked against the two views and the photographs before being treated as measured values.

For a circular tractrix with mouth radius `R` and local radius `r`, the axial distance measured rearwards from the mouth plane is:

`z(r) = R ln((R + sqrt(R² - r²))/r) - sqrt(R² - r²)`

Using `R=21.5 mm` and `r=8.45 mm` gives a revised first-pass throat depth of approximately **14.33 mm**. With the mouth top located at `Z=-8.0 mm`, the throat plane is approximately `Z=+6.33 mm` relative to the flange front-face datum. The mouth top location uses the 49.5 mm overall depth, 38.5 mm rear depth and provisional 3.0 mm flange thickness.

The phase plug is positioned below/behind the throat, not used to define the throat diameter. The macro places the bullet base 0.8 mm behind the calculated throat plane (approximately Z=+6.33 mm), at approximately Z=+7.13 mm, and extends its provisional profile rearwards (+Z). The three supports and carrier are also placed behind the throat plane using separate provisional axial offsets (0.8 mm and 0.4 mm respectively). These offsets are scaffold placements only: their exact seating, dimensions and interfaces remain unresolved. The throat remains Ø16.9 mm, measured to the first concentric boundary outside the phase plug in the plan view. The outer horn wall is generated by offsetting the sampled inner tractrix profile by **0.8 mm along its local meridian normal**. This is a constant-normal-thickness geometric approximation, not a wall dimension found in the drawing. The current model does not yet establish the horn's attachment to the front case, throat termination, phase-plug clearance, lip details or whether the physical flare is truly tractrix.

### Expansion and convexity checks

The classical tractrix-horn construction is based on the assumption that wavefronts are spherical, have constant radius equal to the mouth radius, and remain tangent to the horn wall. The tractrix contour follows from this construction; it is not merely any convex flare. See Bjørn Kolbrek, “Horn Theory: An Introduction, Part 1,” “Curved Wave-Fronts” and “Tractrix Horn”: https://www.grc.com/acoustics/an-introduction-to-horn-theory.pdf (pp. 7–9). The same source cautions that actual wavefronts do not remain perfectly spherical/hemispherical at the mouth at all frequencies.

For an axisymmetric passage, the physical cross-sectional area is A(s)=πr(s)². This area must increase from throat toward mouth for the passage to expand. That condition is distinct from profile curvature: other horn profiles can expand without being tractrix. For the selected circular-tractrix branch, the meridian must also have the correct convex orientation when represented as radius r versus axial distance s measured forward from throat toward mouth; successive sampled secant slopes Δr/Δs must increase.

A further tractrix-specific geometric property is that the tangent from a meridian point to the axis has constant length equal to the mouth radius. This corresponds to the classical constant-radius spherical-wavefront construction. The macro now checks three conditions independently: (1) strictly increasing throat-to-mouth radius and circular area, (2) increasing meridian secant slope (convexity in the stated coordinate convention), and (3) numerical tangent length remaining within tolerance of the mouth radius. It raises a runtime error if any check fails.

With the provisional Ø16.9 mm throat and Ø43.0 mm mouth, the circular mouth/throat area ratio is approximately **6.474:1**. The current 41-point profile's numerically estimated tangent length differs from the 21.5 mm mouth radius by at most approximately 0.035 mm; the macro tolerance is the greater of 0.05 mm or 0.5% of mouth radius. These are geometric checks, not an acoustic simulation or proof that the physical FT17H horn is tractrix. They do not replace FreeCAD recompute/solid checks, drawing comparison or acoustic measurement. The macro records the check results and ratio on the horn object, in the evidence spreadsheet and in its console output.

## Flange mounting-hole and fastener definition\n\nThe four mounting-hole centres remain drawing-defined: 4 × Ø4.5 mm on the Ø76 mm PCD. They are modelled with a PartDesign Hole feature rather than a generic Pocket. The hole profile is placed at the bevel surface at the PCD radius (Z=-0.4 mm in the current shoulder geometry), so the counterbore opens on the bevel/front side; the hole axes remain parallel to the global Z axis.\n\nThe selected cut definition is ISO metric M4 with a Counterbore head cut, which uses FreeCAD's ISO 4762 socket-head-cap-screw counterbore dimensions. The M4 socket-head cap screw is only the provisional candidate agreed for driving the hole definition; it is not evidence of the original FT17H screw identity. The Ø4.5 mm through-hole is retained from the drawing rather than replaced by a threaded/tap-drill hole.\n\nThe flange thickness is currently 3.0 mm and raster-derived. Check the Hole feature's computed counterbore depth and resulting shape: if the standard counterbore breaks through the rear face, the model has exposed a conflict between the provisional flange thickness and the selected fastener definition. Do not silently shorten the standard counterbore or promote the provisional flange thickness to confirmed. The actual fastener and seating geometry require source/physical confirmation.\n\n## What is deliberately not modelled

- Hidden front-case geometry, throat termination, phase-plug clearance or the horn-to-case joint.
- Magnet/motor internals and dome diaphragm, for which the current drawing does not provide sufficient section dimensions.
- Original fastener identity and physical seat correspondence remain unverified. The current M4 / ISO 4762 counterbore is a screw-definition-driven provisional model; compare its computed depth with the flange thickness before treating the recess as a usable seat.
- Terminal-tab geometry and unshown rear details.
- Adhesive layer, material properties, manufacturing tolerances or edge radii.

The front-case and rear-housing objects are now hollow solids, using the established 1.0 mm wall-thickness placeholder. This is a visual/parametric construction assumption, not a measured manufactured thickness. The internal volume is deliberately simplified; detailed motor/chamber geometry remains a separate reconstruction task.

## FreeCAD artefact

Macro: [build_ft17h_component_assembly.FCMacro](freecad/build_ft17h_component_assembly.FCMacro)

The macro creates a single assembly document containing the flange, aluminium cover, horn, front and rear case shells, phase-plug bullet/supports/carrier, cardboard carrier-surround placeholder, initial motor-front/rear-envelope representation, terminal-board placeholder, construction references and an evidence spreadsheet. It checks that the flange, cover, horn, front case, rear housing, terminal board, phase-plug bullet, carrier, initial motor and surround each produce one valid solid, and checks the flange/cover bounding dimensions. The case wall and motor-interface parameters are explicit macro inputs.

The assembly macro now generates the first-pass tractrix horn wall and an initial motor-front/interface plus rear-envelope placeholder, and includes them in the one-solid validity checks. The current execution environment does not contain the FreeCAD Python module, so no FreeCAD recompute, shape-validity result, save/reopen result or visual conformance is claimed. Run it in FreeCAD 1.1.3 and save as `FT17H_Component_Assembly.FCStd`.

## Validation after execution

1. Confirm the macro completes without a PartDesign or OpenCASCADE error.
2. Confirm the flange sketch is fully constrained and the Pad is one valid solid.
3. Confirm the cover is one valid revolved solid with Ø65 × 7.1 mm bounding dimensions and a visible upper bevel.
4. Confirm the tractrix horn is one valid revolved solid, inspect the Ø43.0 mm mouth and Ø16.9 mm throat openings, and compare the inner and outer profiles against both drawing views.
4. Inspect the cover in side view against the original drawing, especially the main bevel, upper bevel and top-land transition.
5. Confirm the front-case and rear-housing are hollow one-solid shells with nominal 1.0 mm walls; inspect the terminal-board opening and separate board placeholder in the lower-side view.
6. Inspect the phase-plug bullet, supports and carrier relative to the throat; inspect the cardboard surround in the motor-front recess and the three motor fixing bores at the registered phase. Verify the non-annular lead reliefs and rear motor envelope in side view. Keep all scaffold dimensions provisional.
7. Save, close and reopen the FCStd; record persistence separately from dimensional correspondence.
8. Compare front and side projections with the original drawing. CAD validity and reconstruction validity remain separate outcomes.

## Method correction

The modelling task is now to construct component geometry from the orthogonal views, rather than continue expanding a reference-only specification. The FreeCAD Scripts skill informs the use of Sketcher, PartDesign Revolution/Pad and analytic surface objects; it does not substitute for drawing interpretation. Geometry that is not established by the source remains a visible, editable placeholder or an explicitly omitted interior.

## Development approach

The project supports two complementary modelling modes: live-document, agent-driven iteration through FreeCAD RPC/NEKA MCP, and macro-driven reproducible reconstruction. Live iteration is preferred for feature diagnosis and exploratory edits; the macro is the reproducible build/regression artefact after a change is understood and validated. See [FreeCAD development workflow](../../investigations/fostex-ft17h-reconstruction/freecad-development-workflow.md) for the inspect–modify–recompute–test–persist cycle and its evidence rules.


## Motor-front interface and terminal-board breakout — 2026-12-11

The user clarified the mechanical relationship between the motor, carrier and phase-plug support. The circular phase-plug support bears on the cardboard surround of the dome/voice-coil carrier. Tightening the three mounting screws clamps that surround against its locating recess in the front of the motor. The forward motor/carrier/phase-plug relationship is therefore a **clamped interface stack**, not an arbitrary axial placement:

`horn throat / phase-plug support ring → cardboard carrier surround → motor-front locating recess`

The three screw locations provide the clamping interface. The motor-front recess is not a simple uninterrupted annulus: local non-annular reliefs allow the voice-coil lead wires to leave the coil region and reach the PCB/terminal board. The terminal board is a distinct component; it is not to be fused into the motor body.

### Accepted and user-specified dimensions

| Parameter | Value | Status |
|---|---:|---|
| Voice-coil nominal diameter | Ø16.0 mm | User-confirmed accepted nominal; 25 mm retailer claim rejected |
| Voice-coil radial clearance | Unspecified | Required, but numeric value remains unresolved |
| Terminal-board case cutout | 29.6 × 5.3 mm | User-specified |
| Cutout horizontal location | Centred | User-specified |
| Cutout centreline from rear datum | 22 mm | User-corrected; supersedes the earlier 19.3 mm measurement |

The macro records the Ø16 mm nominal as construction geometry only and records the terminal cutout dimensions/location in the evidence ledger. It does not fabricate a pole-piece diameter, coil clearance, terminal-board thickness, cutout face/orientation, or motor axial depth. The cutout's location in the current axial coordinate frame is represented as a derived reference only if the drawing rear-face datum is the referenced “back” datum; its physical face and orientation still need confirmation before a solid case cut is made.

### Geometry and evidence boundaries

- Keep the motor body, pole piece, carrier/cardboard surround, phase-plug support ring, PCB and terminal board as distinct components/interfaces.
- Represent the motor-front locating recess and its wire-breakout reliefs as a future motor-front feature set. Their diameters, depths and exact angular positions remain unmeasured.
- Preserve the lead-wire route from the coil region through the non-annular reliefs to the terminal board.
- Keep the terminal-board cutout separate from the board itself. Do not assume board thickness or mounting details.
- The Ø62.5 mm drawing-stated rear external housing feature is not re-labelled as the pole-piece diameter.
- Do not promote the ~16.2 mm image-derived outer annular transition to a pole-piece dimension merely because it is close to the accepted Ø16 mm coil nominal.

The current macro now includes a first motor-front/interface and rear-envelope representation with explicit placeholder geometry. It is not a dimensionally complete motor and does not validate the thread specification, internal magnetic circuit or terminal opening orientation. Those remain separate evidence questions.


## Integrated visual assembly and 1 mm case-wall placeholder — 2026-12-11

The user clarified the immediate modelling objective: keep all previously modelled components together in one macro and prioritise a close visual representation of the photographed/drawn features. Do not let unresolved dimensions prevent visible placeholder geometry from being built. Placeholder dimensions must be centralised as parameters and their provisional status retained.

The current macro has therefore been advanced from zero-thickness case envelopes to visible hollow case components:

- Front case: hollow cylindrical shell using the existing raster-derived Ø60 mm external envelope and axial stations. Wall thickness is controlled by `CASE_WALL_THICKNESS = 1.0` mm.
- Rear housing: hollow cylindrical/tapered shell using the drawing-stated Ø62.5 mm rear external diameter and 38.5 mm depth relation, with raster-derived intermediate/taper stations. It uses the same 1.0 mm wall parameter.
- Terminal opening: 29.6 × 5.3 mm, horizontally centred, with centreline 22 mm from the rear datum. A lower-side (-Y) orientation is used as a photo-based visual placeholder; this orientation still needs comparison against the photographs.
- Terminal board: separate visible 29.6 × 5.3 mm placeholder, with 1.0 mm thickness as a visual parameter seed only.
- Existing flange, aluminium cover, horn, phase-plug bullet, three supports, carrier, screw/feature references and evidence spreadsheet remain in the same assembly macro.

The 1.0 mm wall is an established modelling placeholder for parameterisation, not a measured case specification. The board thickness is likewise a visual placeholder. The macro has not yet been run in FreeCAD 1.1.3; shell validity, cutout placement, fit, and overall visual correspondence must be checked in the live document. Do not describe this as validated geometry until that inspection is complete.


## Terminal carrier PCB / case-slot pairing — 2026-12-12

The next extraction increment follows the same interface-ownership rule as the motor/voice-coil fit: the front case owns its slot, while the terminal PCB builder derives its outline from the case-owned opening. The two parts are not dimensioned independently and reconciled later.

The existing front-case parameters preserve the user-confirmed opening: 29.6 × 5.3 mm, horizontally centred, with centreline 22.0 mm from the rear datum. The earlier 19.3 mm value remains superseded. The opening position and geometry remain case-owned and are not moved to accommodate the PCB.

The user corrected the earlier carrier placeholder: it had the wrong orientation and outline. The PCB face is parallel to the motor-front XY plane (normal +Z), with its centre registered to the case-opening centre in the front-case local datum. The centre is therefore (0, -30.0, 16.5) mm locally, with the axial coordinate derived from the user-confirmed 22.0 mm distance from the rear datum. The PCB receives the same assembly placement as the case; the PCB builder does not alter the case geometry.

The current editable construction is 29.2 mm X width, 8.0 mm Y depth and 1.0 mm Z thickness. X width is derived from the user-confirmed 29.6 mm opening width with a preliminary 0.2 mm allowance on each X edge. Y depth is a provisional/image-derived estimate: approximately 0.27 of the visible carrier width in `fostex_ft17h-bare-drive-with-phase-plug.jpg`, scaled to the opening-constrained 29.2 mm width. The photograph is not calibrated and its edge picks/perspective do not establish a physical dimension. Z thickness remains a 1.0 mm placeholder. The old 29.2 × 4.9 × 1.0 mm plate, standing in the opening plane, is superseded.

The photograph establishes the purple carrier-board topology, its orientation parallel to the motor-front plane and qualitative footprint; it does not establish laminate thickness, terminal positions, pad geometry, solder joints or coil-lead routing. This increment therefore constructs the carrier plate only. Electrical terminal/contact details and the route from the motor-front lead reliefs remain unresolved.

A standalone inspection entry point is `build_ft17h_front_case_terminal_interface.FCMacro`. Source-level tests cover the opening-derived X width, independently provisional image-derived Y depth, centre registration and board orientation. The headless FreeCAD 1.1.3 smoke test checks the local bounding-box orientation/centre, case-wall BRep clearance and save/reopen persistence. These tests still require execution on the new source head.



## Motor-front A–D topology and shared A-gap fit — 2026-12-12

The user's by-eye feature definition supersedes any earlier three-relief motor-front description:

- A is the central voice-coil magnetic gap.
- B is the next concentric feature, locating the dome/voice-coil carrier; depth is a user-supplied 1.0 mm placeholder.
- C and D are two distinct wire-relief features at the floor of B; each has a user-supplied additional depth of 0.5 mm and intersects the lower circumference of B.

The motor builder now cuts A as an annular clearance from the front plate and returns a separate clearance reference. The voice-coil builder receives the motor's pole-piece OD, outer gap ID and axial stations from the front acoustic assembly. Current preliminary values (pole-piece OD 13.3 mm, former ID/OD 13.7/14.1 mm, winding OD 15.8 mm, outer gap ID 16.2 mm) calculate 0.2 mm radial clearance on each side. These values are not physical measurements or manufacturing tolerances.

C/D have independent angular construction placeholders (currently 281° and 101°), not image-registered and not evidence of diametric opposition. Their width and radial extension are also placeholders. The previous three-slot/120-degree arrangement is superseded. The carrier-surround builder uses the same C/D parameters. The cardboard carrier surround is not assumed to be identical to the dome/voice-coil carrier.

Source tests were updated but not executed in this session. FreeCAD 1.1.3 Boolean validity, visual intersections, shape continuity, assembly seating, recompute and save/reopen remain outstanding. See the 2026-12-12 hidden-fastener/A–D continuation record.
