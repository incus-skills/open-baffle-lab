# FT17H component extraction inventory

This inventory distinguishes geometry state from parameter certainty. A component can be constructed while some dimensions remain preliminary. The restructure is preservation and extraction of existing macro-defined geometry, followed by construction of genuinely missing parts. Do not redraw existing components merely to make them modular.

## Target component builders

| Stable builder ID | Builder ownership | Current geometry state | Source mapping / notes |
|---|---|---|---|
| `mounting_flange` | Flange, external conical transition, bevel and flange-owned mounting-hole features | Constructed; one-solid assembly fusion passed pinned headless CI; local GUI/physical validation pending | Integrated macro's `MountingFlange`; the visible external slope now starts at the placed horn passage's outer mouth-land edge (derived from horn mouth ID, normal-offset wall, radial land and horn placement) and reaches the Ø65 base at z=0. The 7.5 mm raster estimate is retained separately; a 0.3 mm construction-only overlap is buried inside the horn land for the assembly Boolean union. Four flange holes remain distinct from hidden motor screws. See the 2026-12-18 overhang/junction continuation. |
| `aluminium_cover` | Cover profile and bevels | Constructed | Integrated macro's `AluminiumCover` and standalone source history if applicable. Preserve its own axial placement/interface. |
| `front_case` | Front case shell, tractrix horn passage source BRep and their references | Constructed; wall/profile parameters partly provisional | `FrontCaseOuterEnvelope`, terminal opening, `TractrixHorn`, horn-mouth reference and front-case scaffold source. The horn passage remains owned by this builder but is fused with the flange source BRep at assembly composition into the single `front_horn_flange` physical member. Keep case slot as an explicit PCB interface. |
| `rear_housing` | Rear shell, concentric rear projection and interfaces | Constructed provisional shell plus separately identifiable rear projection | `RearHousingOuterEnvelope` and `RearHousingConcentricRearFeature`. The user-confirmed rear feature is Ø51 mm and projects 2 mm beyond the shell's rear surface; its internal section/material continuity remains unresolved. |
| `phase_plug` | Bullet, three radial supports and annular carrier as distinct but physically joined outputs | Constructed connected provisional approximation | `PhasePlugBullet`, `PhasePlugSupports`, `PhasePlugCarrier` and standalone phase-plug macro. Supports overlap the bullet at the provisional wider-section contact station and overlap the carrier annulus; the three identities remain separate for provenance and assembly ownership. All contact dimensions and placements remain preliminary. See the 2026-12-13 connected-subassembly continuation trace. |
| `motor` | Motor, pole piece, gap references, carrier-surround recess and lead reliefs | Constructed preliminary | Modular motor.py uses the PR #61 image-registration radial profile for provisional pole/gap boundaries and owns the shared annular carrier recess, two lead-relief cuts, and three motor-fixing through-bores/rear-facing counterbores. The three screw centres are the unchanged bare-drive/front-case registered pattern derived relative to the four drawing-defined flange holes: r=24.7 mm, phase=84.2° in FreeCAD +Y-up (126.8/195.1 × 38 mm). This remains image-derived preliminary, not metrology. Rear magnet stack and axial section remain unresolved. |
| `carrier_surround` | Annular surround and locating/clamping interface | Constructed provisional representation | carrier_surround.py preserves the legacy annulus and three lead interruptions. It consumes the motor builder's recess/relief parameters. Through-thickness reliefs may segment the ring into three solids; material continuity is unresolved. |
| `voice_coil` | Dome, former and winding-clearance envelope | Constructed preliminary | Separate hollow former, dome cap and winding-clearance reference envelope; dimensions and magnetic-gap fit remain preliminary. Stable nested presentation identities `voice_coil_dome` and `voice_coil_former` keep the dome separate from the former; the winding envelope follows the former as a non-physical clearance representation. |
| `terminal_pcb` | PCB carrier plate, riveted spade terminals, rivets, retaining-screw reference and case-slot relationship | Constructed preliminary carrier plate and shaped male spade-tab solids | `terminal_pcb.py` retains the case-owned 29.6 × 5.3 mm opening and 22.0 mm rear-datum centre. Board width (29.2 mm), depth (8.0 mm), thickness (1.0 mm), 1.0 mm external corner radius and central terminal-edge relief (8.5 × 1.4 mm) remain preliminary. The rounded carrier now includes the central edge relief observed in Library image fostex_ft17h-terminals.jpg; the relief is placed on the terminal-facing edge by the user-confirmed 180° carrier rotation. The carrier, two male flat quick-connect spade tabs, rivets and retaining-screw reference are rotated together by 180° about the carrier centre so the tabs point outward. Each tab has a 4 mm riveted attachment land, a tapered transition to a 3 mm blade, a 45° side bend and a 35° top-view splay from its rivet-centred radial line. The 3 mm blade width, 4 mm attachment width and angles are user-confirmed; the 0.5 mm sheet gauge, shoulder/tip contour, Ø1.6 mm rivets and 2.0 mm attachment length remain provisional. The separate PCB retaining-screw centre reference remains approximate; screw identity/size, exact laminate outline, pads, solder joints, lead routing and mating receptacle fit remain unresolved. |
| `fasteners` | Hidden motor-fixing location references; eventual screw solids and shared fastener definitions | Three reference vertices constructed; physical solids absent | `components/fasteners.py` inherits the same three-point pattern and constructs three separate provisional Phillips candidate solids. Their heads seat on the rear-facing side of `MotorFrontPlate` at local Z=`front_plate_depth`; shanks point forward in -Z through the motor face toward the carrier/dome/phase-ring/horn stack. `MotorFrontPlate` owns the matching through-bores and rear-entry counterbores. Pattern centres remain r=24.7 mm / phase=84.2° (+Y-up), image-derived preliminary from the three bare-drive heads registered to the three larger front-case apertures and four drawing-defined Ø76 PCD flange holes. They are distinct from the Ø7.1 mm central datum and four flange fasteners. M2.5 candidate identity, head/bore dimensions, receiving thread and engagement remain provisional/unresolved. |

## Derived physical-member representation

`front_horn_flange` is the single physical-member representation produced by `assembly/driver.py` from the builder-owned `MountingFlange` and `TractrixHorn` source BReps. The derived `FrontHornFlangeIntegral` Part::Feature is required to be one valid solid with a positive-volume source overlap. Exact source/test head `725b88e1c96a94ea03355f4e16c7eff8216c2df4` passed Debian Testing / FreeCAD `1.1.3+dfsg-3` run [#50390935895](https://github.com/incus-skills/open-baffle-lab/actions/runs/50390935895): common volume 16.849932198 mm³; joined volume 22601.768069202 mm³; save/reopen and exploded restore/save/reopen passed. The two source Bodies remain hidden construction objects in GUI mode so their independent builders, parameters, provenance and feature histories are preserved; they are not presented as two separately replaceable physical parts. The headless run cannot inspect `ViewObject` visibility or local viewport appearance. The removable aluminium cover remains a separate physical component. This assembly-level fusion does not transfer component-builder ownership or make the derived Part::Feature a source of truth. Physical continuity and dimensions remain unverified.

## Preserved subcomponents and references

These are separately identifiable outputs or reference objects within their owning builder; they are not necessarily separate top-level macros:

- phase-plug bullet, three supports and carrier;
- front-case horn passage, shell, terminal opening and an explicit planar 0.8 mm radial annular mouth land; the drawing-governed top-level assembly places the horn-mouth land 0.1 mm beyond the aluminium-cover rear reference face. This is calculated from the operator-confirmed 49.5 mm horn-mouth-to-rear-case dimension; the former 1.0 mm projection is superseded historical evidence (0.9 mm difference), not an active placement constraint;
- motor front/pole-piece features, rear housing shell and Ø51 × 2 mm concentric rear projection, plus the flange-registered three-point motor-fixing bores/counterbores and central datum references;
- voice-coil dome and hollow former as separate outputs, with the winding-clearance envelope following the former for exploded presentation;
- central front-feature references and horn-mouth rim;
- carrier-surround locating and clamping features.

Keep construction references distinct from physical solids. Do not turn a reference sketch into a physical component or lose its provenance during extraction.

## Parameter and evidence policy

Every component builder is parameter-driven. Geometry is generated from named parameters rather than dimensions scattered through construction code.

Each parameter record must retain:
- stable parameter name and owning component;
- value and unit (or an explicit unknown value);
- epistemic status: drawing-specified, user-confirmed, measured, observed, derived, preliminary or unknown;
- provenance/reference and a concise note explaining its basis or unresolved question;
- dependencies where a value is derived from other parameters.

Preliminary values are first-class model inputs. They may be estimates, image-derived values, nominal placeholders or convenient construction values. They must be marked preliminary and easy to replace. Replacing a parameter should recompute dependent geometry; it should not require rewriting the builder or reconstructing unrelated components.

Do not silently promote a placeholder to measured, treat an absent value as zero, or allow a derived value to appear more certain than its inputs. Geometry state and parameter evidence state are separate axes.

## Source audit and extraction sequence

1. Audit repository macro source and parameter definitions. Map source objects/features and their dependencies to the builder boundaries above. No saved `.FCStd` document is required for this source audit.
2. Reconcile competing source definitions, especially the standalone versus integrated flange feature histories. The extracted flange uses the integrated revolved/bevelled geometry; the earlier standalone plan-only Pad remains historical evidence.
3. Ten callable component builders are now present (nine physical component builders plus the provisional screw-solid builder): `mounting_flange`, `aluminium_cover`, `phase_plug`, `rear_housing`, `front_case`, `motor`, `carrier_surround`, `voice_coil`, `terminal_pcb` and `fasteners` (three provisional Phillips candidate solids). The first five preserve geometry extracted from the integrated macro; the motor and voice-coil builders use their respective registration/fit records, the carrier-surround builder extracts the legacy annular surround, and the terminal-PCB builder derives its carrier outline from the case-owned cutout; the fastener builder creates provisional screw solids from motor-owned fixing centres, while host-seat geometry remains owned by `motor.py`. The phase plug retains bullet, supports and carrier as separate outputs. The front case returns the hollow shell and separate horn passage. The rear shell and front-case/horn outputs use local coordinates and expose reference placements for assembly composition.
4. The motor builder is now present as a preliminary reconstruction informed by the PR #61 image-registration records. Its radial boundaries are provisional image-derived construction parameters; the axial section and rear motor stack remain unresolved.
5. The carrier surround is extracted and composed with the motor and phase-plug carrier. The terminal carrier plate is constructed from the front-case opening contract; riveted spade terminal geometry and a retaining-screw reference are now represented with evidence-aware parameters. Host builders own their own holes/counterbores; fastener interfaces coordinate them.
7. Add complete-driver and motor/phase-plug exploded presentations as presentation transforms over verified assembled placements.
8. Compare modular output with the integrated reference in FreeCAD 1.1.3 before retiring or reducing the legacy macro.

## Required builder evidence

For each extracted builder, record:
- source macro path and revision, exact source object/feature names;
- geometry state and parameter evidence states independently;
- owned and explicitly non-owned objects;
- named inputs, units, provenance, status and dependencies;
- stable output object names and expected topology;
- declared interfaces and assembled placement responsibility;
- successful FreeCAD 1.1.3 execution, recompute and save/reopen observations;
- comparison against the integrated reference output.

Static inspection and analytic prechecks do not establish FreeCAD execution or physical correspondence.


## New visual evidence for the motor outline

**Primary pole-piece close-up:** `fostex_ft17h-bare-drive-without-phase-plug.jpg` (Library image; user-identified as the best current pole-piece view).

Use this image to refine the in-progress motor-front outline with a distinct central circular pole-piece feature and its surrounding concentric boundary/annular step. Preserve the broader outer plate as a separate surrounding region. The purple carrier and terminal board at the lower edge are separate electrical/mechanical components, not part of the pole-piece profile.

Evidence level: **observed topology only**. The photograph does not establish exact diameters, axial section, bore-versus-face continuation, voice-coil gap, winding, magnet stack or magnetic-circuit details. Keep any pixel-derived ratios as image observations until calibrated against a dimensioned feature in the same view. Do not silently assign millimetre dimensions or promote them to measured values.

This gives the work-in-progress motor outline a more informative front-face topology, but does not make the integrated macro's `InitialMotorRepresentation` a suitable motor builder. Keep that macro unchanged as the regression reference; incorporate the pole-piece feature only in the in-progress motor reconstruction and retain the unresolved dimensional parameters explicitly.


### Construction-parameter interpretation (clarification)

The absence of calibrated dimensions in the photograph is **not** a reason to defer modelling or to leave the pole-piece outline dimensionless. The visible features are accepted as existing topology. Assign provisional, editable millimetre parameters to construct them now, using the photograph's relative proportions as the initial guide and the known motor-front/case envelope and adjacent interfaces as active geometric constraints. These values are construction parameters, not claims of measurement. Record their status as `preliminary` (or `derived` where a value follows from an explicit envelope/interface constraint), and preserve the evidence link and constraint rationale. Refine them as further views, fit information or measurements become available. The case envelope therefore constrains the parameter choices during construction; it is not merely a later pass/fail check.

The modelling objective is a coherent, editable work-in-progress motor-front geometry. Do not confuse provisional dimensions with false dimensional certainty, and do not use uncertainty as a reason to omit visible features.


### Coupled voice-coil / magnetic-gap interface

The voice-coil former and the motor's magnetic gap are a **paired fit**, in the same sense that the terminal carrier PCB and its case cutout are a paired interface. Do not dimension either side in isolation and defer fit until assembly.

Ownership is split across the two physical components:
- `voice_coil` owns the former, former wall, winding build and the resulting moving-coil envelope.
- `motor` owns the pole-piece surface, top-plate/gap boundary and magnetic-gap geometry.
- The assembly/interface definition owns their relative radial and axial registration and evaluates the combined fit. It must not duplicate either component's geometry.

The interface parameter set must keep distinct, as applicable:
- former inner and outer diameters and wall thickness;
- winding radial build and its inner/outer envelope (do not substitute former OD for the winding envelope);
- magnetic-gap inner and outer boundaries and radial width;
- clearance from the moving winding envelope to each opposing magnetic boundary, including the inner and outer radial clearances;
- concentricity/eccentricity allowance and the axial overlap/registration of winding within the gap.

These are construction parameters and constraints, not assertions that the photograph or nominal reference supplies their measured values. Use editable `preliminary` values where needed to construct a coherent model; mark explicitly constrained values `derived` with their dependencies. The nominal Ø16 mm voice-coil reference is not, by itself, a former diameter, winding envelope, gap diameter or clearance specification. Do not infer those equivalences.

The motor-front topology and case envelope constrain the available space, while the former/winding-to-gap fit constrains the pole-piece and gap dimensions in return. Preserve this as a coupled dependency/interface relationship so changing a former or winding parameter updates the required gap/clearance checks, and changing the motor gap updates the fit assessment. A preliminary fit is acceptable; an unrecorded or silently assumed fit is not.


## Voice-coil / magnetic-gap construction update

The former and magnetic gap are now represented as a coupled mechanical fit rather than unrelated component dimensions.

A new FreeCAD-independent interface contract is provided at `python/ft17h/interfaces/voice_coil_gap.py`. It evaluates:
- inner radial clearance between the pole-piece OD and former ID;
- outer radial clearance between winding OD and the outer gap boundary;
- axial overlap between the winding envelope and the gap.

The current editable construction seed is explicitly preliminary: pole-piece OD 13.3 mm, former ID/OD 13.7/14.1 mm, winding OD 15.8 mm and outer gap ID 16.2 mm. This yields 0.2 mm inner and 0.2 mm outer radial clearances. The earlier 15.0/15.4/15.8/16.6/17.2 mm seed is superseded. The axial seed provides 2.5 mm winding/gap overlap. These numbers are not measurements or manufacturing tolerances; they are a coherent starting geometry for iteration. The nominal Ø16 mm reference is not treated as the former or winding diameter.

A new `voice_coil` builder creates three distinct outputs: hollow former, dome cap and winding-clearance envelope. The winding envelope is a reference solid, not a representation of individual wire turns. Its standalone entry point is `build_ft17h_voice_coil_component.FCMacro`. The builder exports the fit report and rejects inverted radial nesting, non-positive clearances and absent axial overlap.

The motor builder supplies the provisional pole-piece and gap boundary parameters to the shared fit contract. They remain image-derived construction inputs, not verified physical pole-piece or top-plate dimensions. This preserves progress on the former while keeping the motor-source discrepancy visible.


## Motor-front / voice-coil interface implementation

The earlier source audit's statement that the developed motor geometry was absent is refined by the merged PR #61 registration records. Those records contain a useful image-derived annular radial profile, although the drive-unit registration macro itself is reference-sketch-only and does not contain a motor solid or axial section.

The radial-profile record gives median diameters of approximately 13.3 mm (inner transition) and 16.2 mm (outer transition), derived from a preliminary ~7.16 px/mm screw-pattern registration. Their angular edge-pick spread is recorded in the source investigation. These boundaries are now used as provisional construction parameters, not promoted to measured or machined dimensions. The broad concentric land/step is represented separately; its axial section remains a placeholder.

A new `motor` builder creates distinct objects for:
- front-plate envelope, constrained by the front-case envelope;
- broader central annular land/step;
- central pole-piece envelope;
- outer magnetic-gap boundary reference;
- three drawing-visible central registration features, whose physical role remains unresolved.

The three central drawing features are not the three motor fixing screws. No thread or fastening function is inferred for them. The builder does not claim to reconstruct the rear magnet stack or a complete magnetic circuit.

The voice-coil fit seed has been revised to align with the registered annular boundaries: pole-piece OD 13.3 mm; former ID/OD 13.7/14.1 mm; winding OD 15.8 mm; outer gap ID 16.2 mm. The resulting preliminary radial clearances are 0.2 mm on both sides. The fit contract also checks axial overlap. These values are a coherent construction hypothesis derived from the registered visible transitions, not a confirmed identification of the former/winding edges or a manufacturing tolerance.

The motor builder and voice-coil builder remain independently callable. Their shared interface is the source of fit assessment; neither builder silently resizes the other. Physical assembly placement and final interface reconciliation remain the assembly orchestrator's responsibility.


## Composition increment: front acoustic clamp stack

The current composition helper is python/ft17h/assembly/front_acoustic_stack.py, with standalone entry point build_ft17h_front_acoustic_stack.FCMacro. It composes the front-case/horn, phase-plug, motor and carrier-surround builders without duplicating their geometry.

The helper applies the front-case drawing-datum placements, derives the horn-throat datum, and places the phase-plug bullet, supports and carrier using the explicitly preliminary legacy offsets. Partial caller overrides are merged with defaults. The motor front datum is scaffolded from the top of the phase-plug carrier; an explicit motor placement may override it. Motor and surround share that placement.

The motor builder owns the annular locating recess and three lead-relief cuts. The surround builder consumes the same motor-owned recess and relief parameters, including radii, depth, count, width, radial span and angular phase. The annular surround retains the legacy through-thickness lead interruptions; these may divide the geometry into three disconnected solids. No unobserved bridges or tabs are inferred.

The load path and component relationship are user-identified, but the numerical dimensions and motor-front axial datum remain preliminary scaffold values. FreeCAD shape validity, actual contact/seating, save/reopen persistence and repeat-run behaviour remain unverified. The three hidden screw locations remain separate from the central registration features, and screw solids/thread definitions have not been added.


## Terminal carrier PCB / front-case cutout composition

The front case remains the owner of the terminal opening. Its user-confirmed parameters are 29.6 mm width, 5.3 mm height, horizontal centring, and opening centreline 22.0 mm from the rear datum. The lower (-Y) face orientation remains a photo-based construction assumption.

The new `components/terminal_pcb.py` builder derives the PCB carrier outline from the case opening rather than maintaining a second independent width/height. Its current 0.2 mm edge clearance on each side is preliminary, giving a 29.2 × 4.9 mm carrier outline. The 1.0 mm board thickness is also preliminary. These are editable fit/construction inputs, not measurements or manufacturing tolerances. The board is built in the front-case local coordinate frame and receives the same assembly placement as the case.

The composition helper is `assembly/front_case_terminal.py`; its standalone entry point is `build_ft17h_front_case_terminal_interface.FCMacro`. The helper calls the case builder first, then supplies the same case parameter set and case placement to the PCB builder. The PCB builder does not modify the case opening.

The Library photograph `fostex_ft17h-bare-drive-without-phase-plug.jpg` establishes the separate purple carrier-board topology and its relation to the terminal carrier. It does not calibrate the PCB outline, laminate thickness, terminal positions, pads, solder joints or coil-lead routing. Accordingly, this increment models the carrier plate only; terminal/contact geometry and the electrical lead path remain unresolved.



## Motor-front A–D correction — 2026-12-12

The previous three-relief description above is superseded. The user's by-eye topology defines A as the central magnetic gap, B as the next concentric carrier-locating recess (1.0 mm provisional depth), and C/D as two separate wire reliefs at B's floor (0.5 mm additional provisional depth each). The motor builder now represents A as an annular clearance void cut from the front plate and returns it as a separate reference object. The voice-coil builder receives the motor-owned A-gap dimensions through the front acoustic assembly; current preliminary values calculate 0.2 mm inner and outer radial clearances.

C and D are independently parameterized, not a three-slot 120-degree pattern. Their current angular values are construction-only placeholders, not image-registered. The carrier-surround builder now consumes the same two motor-owned C/D relief parameters. The cardboard carrier surround is not assumed to be the same physical component as the dome/voice-coil carrier. See the dated continuation trace for provenance and validation boundaries. The earlier 'FreeCAD execution and shape validation remain outstanding' status is superseded by the pinned Debian FreeCAD motor/assembly smoke and persistence validation. The angular values and recess/relief dimensions remain provisional construction parameters, and passing BRep checks do not establish physical interface fit.


## C/D relief profile correction — 2026-12-12

The earlier rectangular C/D slot description is superseded. C and D are now modeled as outward-facing semicircular reliefs. Their angle is defined by the farthest radial tangent point from A's centre, with the corresponding direction projected onto A's outer circumference. The semicircle radius (0.5 mm) is derived from the unmeasured 1.0 mm placeholder width. The two angular values remain independent, unregistered construction parameters. Motor and carrier-surround builders share the same profile. The earlier FreeCAD geometry-validation-pending status is superseded by the pinned Debian motor smoke test and complete-assembly validation; physical registration and fit remain unresolved.

## Motor/phase-plug exploded presentation identity

The motor/phase-plug detail view uses four distinct presentation identities in the user-confirmed horn-to-motor order: `voice_coil_dome` → `carrier_surround` (cardboard carrier) → `voice_coil_former` → `motor_front` (front plate only). The phase-plug bullet, radial supports and phase-plug carrier remain separate additional horn-facing objects. The phase-plug carrier is not the cardboard carrier surround. Presentation translations are provisional display offsets, not physical removal distances. See the assembly architecture README and the 2026-12-14 ordered-stack/CI-efficiency continuation record.


## Horn mouth and unified phase-plug revision — 2026-12-14

The drawing top elevation shows three concentric horn-mouth boundaries. With the Ø87 flange outer circle used as the raster scale, the innermost tractrix mouth boundary is approximately Ø40 mm; the next two boundaries are consistent with the 0.8 mm normal-offset wall and 0.8 mm radial flat annular land. The previous Ø43 mm input corresponded approximately to the outermost ring, not the internal diameter of the tractrix curve. The builder now uses `horn_mouth_id=40.0 mm`, still explicitly preliminary/raster-derived pending calibrated registration. The 0.8 mm wall and 0.8 mm flat land retain their separate evidence statuses.

The phase-plug bullet now has a 2.0 mm provisional rounded-tip transition followed by a 4.0 mm constant-diameter barrel (Ø8.4 mm scaffold maximum), for 6.0 mm provisional overall length. The radial support contact datum is moved to the barrel's rear region. These values are editable scaffold parameters; only the three-support topology and connected bullet/arms/ring arrangement are image-observed. The builder exposes the bullet, supports and carrier as construction sources and a single Boolean-fused `PhasePlugUnified` part for the assembled model and exploded presentation. The expected final BRep is one valid solid; exact-head FreeCAD smoke validation is required before acceptance.


## Concealed motor-fixing fastener ownership — 2026-12-18

The three motor-fixing head recesses are owned by the integral front conical transition in `MountingFlange`, as axial cylindrical counterbores parallel to the motor axis. `MotorFrontPlate` owns blind threaded-pilot receiving holes only; it does not contain head counterbores. Separate Phillips candidate solids start at the cone-facing head surface and extend rearward into the motor receivers. The assembly derives the installed under-head length from the cone and motor datums. Head diameter/depth, pilot diameter, engagement, screw identity and aluminium-cover clearance remain provisional pending exact-head BRep inspection and physical/thread evidence. See the 2026-12-18 continuation trace.


## Lateral screw-seat and terminal orientation correction — 2026-12-18

The earlier nominal cone pocket used the cone surface station at the screw centreline and did not clear the complete flat head envelope across the sloped surface. `MountingFlange` now owns the shared `motor_screw_seat_datum()` calculation, axial cylindrical head counterbores and separate coaxial shank-clearance passages through the integral cone. The flat head datum is set at the highest cone-surface station at the outer edge of the full candidate counterbore radius, so the axial cylindrical recess opens through the sloped cone and the head clears the separate cover. The motor builder retains blind threaded-pilot ownership; assembly derives the installed screw length from the flange-owned datum and motor placement. Exact screw dimensions remain provisional. The full headless smoke checks screw/flange and screw/aluminium-cover BRep intersections.

The separate aluminium cover now owns three Ø2.7 mm axial shank-clearance holes through its 0.5 mm top land, aligned to the motor-owned three-screw pattern. The heads remain recessed behind the cover underside; the shanks pass through the cover and cone clearance passages into blind motor-front pilots. These diameters remain provisional.

The case-owned terminal opening now has a user-directed +90° azimuth from the former -Y wall to +X. The terminal PCB builder consumes the same azimuth for the carrier outline, terminals, rivets and retaining-screw reference. The existing 180° local carrier rotation is preserved; the combined rotation is 270°. This keeps the case cutout and PCB registered as one interface. See [2026-12-18 lateral counterbore and terminal azimuth correction](../../../../investigations/fostex-ft17h-reconstruction/continuation/2026-12-18-lateral-counterbore-and-terminal-azimuth-correction.md) for evidence and validation boundary.

## Lateral counterbore aperture correction — 2026-12-18

The earlier head-height-only axial pocket was buried beneath the sloped conical face and did not visibly open across the complete aperture. The flange builder now extends the same motor-axis cylindrical cutter from 0.1 mm outside the lowest cone-surface station across the counterbore radius to the flat head-bearing floor. The 0.1 mm is a boolean-opening allowance only. The screw/head datum and smaller shank passage remain distinct; the exact-head FreeCAD BRep report must confirm zero screw/cone and screw/cover common volume. The case opening remains +90° from the former -Y wall to +X; the PCB width axis is tangential along Y and depth axis radial along X. See the 2026-12-18 lateral screenshot continuation trace.

The full-aperture counterbore correction was validated on source head `5a99b272fc8abb2878ca2ba177fe7316fe739f08` by Debian Testing / FreeCAD 1.1.3 workflow [50325189198](https://github.com/incus-skills/open-baffle-lab/actions/runs/50325189198). The top-level assembly smoke and report-only cover diagnostic passed; the report confirms three valid screw solids, zero screw/host and screw/cover interference checks, 26 persisted objects, 23 solid-bearing objects and successful save/reopen. The generated assembly also confirms the +90° case opening / PCB registration and 8.0 mm X × 29.2 mm Y carrier bounds. This validates the generated CAD candidate only, not physical dimensions or hardware engagement.
