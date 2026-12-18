# FT17H FreeCAD assembly architecture

## Purpose and source-of-truth hierarchy

The repository's component construction macros and their parameter definitions are the authoritative construction sources. A generated `.FCStd` file is a build artefact, not a prerequisite for modularisation and not the authority for component geometry.

The architecture has four distinct responsibilities:

1. **Component macros/builders** own component geometry and component parameters.
2. **Assembly macro** composes builder outputs, owns assembled placements and validates interfaces. It contains no duplicate component geometry definitions.
3. **Exploded-view definitions** describe presentation-only displacement from the assembled configuration.
4. **Evidence records** preserve provenance, uncertainty, source revisions and validation history.

The earlier saved FreeCAD document contained only the flange and bevel. It is not a complete assembly inventory. Source audit and extraction proceed from repository macros; generated documents are used later for execution and regression validation.

## Component macro architecture

Each component has one independently callable builder. The intended builder set is:

| Builder | Ownership |
|---|---|
| `mounting_flange` | Flange, bevel, external cone transition and its own mounting-hole features |
| `aluminium_cover` | Separate removable cover profile and bevels |
| `front_case` | Front case, tractrix horn passage and their internal reference geometry; the horn passage source BRep is joined to the flange at assembly composition |
| `rear_housing` | Rear shell and its interfaces |
| `phase_plug` | Bullet, supports and carrier as separately identifiable outputs |
| `motor` | Motor, pole piece and registration/relief geometry |
| `carrier_surround` | Surround and locating/clamping interface |
| `voice_coil` | Dome, former and winding-clearance envelope; constructed preliminary |
| `terminal_pcb` | Rounded PCB carrier outline, outward-facing 180°-rotated male spade tabs, rivets, retaining-screw reference and coil-lead/case-slot interface |
| `fasteners` | Screw solids and shared fastener specifications; host-part holes/counterbores remain owned by the corresponding host builder |

A builder can be run independently for component inspection or called by the assembly macro. A thin standalone macro entry point may create a document for inspection, but the builder itself must operate on the supplied document and must not create or close documents as a side effect.

### Common builder contract

```python
def build(doc, parameters, context):
    """Create/update this component in doc and return its component handle."""
```

The returned handle exposes, at minimum:
- stable component ID;
- principal Body or object (or a named set of outputs for a multi-part component such as the phase plug);
- declared interfaces;
- relevant reference geometry.

Builder requirements:
- stable internal object names and human-readable labels;
- named, unit-bearing parameters with provenance, evidence status and dependencies;
- preliminary values are valid construction inputs when explicitly identified;
- update only objects owned by that builder;
- no document close/recreate, whole-document clear or sibling-object deletion;
- repeated execution updates/recomputes the builder's own geometry;
- explicit failure if a safe in-place update is not possible, rather than destructive fallback.

For fasteners, the screw solids and common fastener dimensions are owned by the `fasteners` builder. A host component owns its own hole/counterbore features. The builders exchange an explicit interface/cutter specification; one builder must not directly modify another builder's Body.

## Integral horn-passage / mounting-flange physical member

The `front_case` and `mounting_flange` builders retain separate ownership of their editable source geometry and parameter/evidence records. At top-level assembly composition, `driver.build` resolves the flange's external cone from the placed horn passage's outer mouth-land endpoint, then fuses the two source BReps into the derived `FrontHornFlangeIntegral` (`ComponentID=front_horn_flange`) representation.

The visible external slope begins at the horn passage's actual outer rim; it does not begin at the cover ID or carry a separate projecting lip. A small positive-volume construction overlap is buried inside the horn mouth land so the Boolean union yields one valid solid. This overlap is a provisional CAD robustness allowance, not a physical dimension or tolerance. The source `MountingFlange` and `TractrixHorn` Bodies remain in the document as hidden builder-owned construction sources; the assembly-level fused object is the single visible physical-member representation. It is regenerated from the source builders on each assembly build and is not a replacement source of truth. The aluminium cover remains a separate removable component.

Pinned headless validation: exact source/test head `725b88e1c96a94ea03355f4e16c7eff8216c2df4` passed Debian Testing / FreeCAD `1.1.3+dfsg-3` run [#50390935895](https://github.com/incus-skills/open-baffle-lab/actions/runs/50390935895). The joined source BReps have 16.849932198 mm³ common volume and produce one valid solid (22,601.768069202 mm³). Assembly save/reopen and exploded restore/save/reopen passed. This does not establish local GUI appearance or physical continuity/dimensions.

This is a physical-component classification, not a merger of builder ownership. The horn passage and mounting flange are not represented as independently replaceable physical parts in the assembled presentation, even though their source geometry remains separately inspectable and editable through its builders.

## Governing modelling rule

**Construct parameterized components; do not wait for every parameter to be final.**

Each component is defined by a builder that consumes named, unit-bearing parameters. Parameter values may be drawing-specified, user-confirmed, measured, observed, derived, preliminary or unknown. User-confirmed is distinct from physically measured; observed records visible topology without promoting unmeasured dimensions. Preliminary values are legitimate inputs when explicitly labelled, sourced or explained, and straightforward to revise later.

A preliminary parameter must not be confused with missing geometry. For example:
- the front case is constructed although its wall thickness is provisional;
- the phase plug is constructed as a free-standing approximation;
- the motor/pole-piece representation and registration relief are constructed even though this is not a fully measured magnetic-circuit model;
- the dome/former and winding-clearance envelope are constructed with preliminary dimensions; the terminal PCB uses a provisional rounded carrier outline and simplified male quick-connect spade tabs; the 180° outward-facing orientation and user-confirmed tab widths/bend/splay are explicit, while board outline radius, depth, thickness, sheet gauge and connector mating fit remain provisional.

Geometry state and parameter evidence state are independent. Do not mark a constructed component as absent merely because one or more dimensions are uncertain.

## Parameter revision contract

1. A builder reads named parameters rather than embedding dimensions throughout its feature-creation code.
2. Every parameter has a value (or explicit unknown), unit, evidence status and provenance/note.
3. Preliminary parameters are allowed to support construction and assembly. They remain identifiable as preliminary in source records and, where practical, in the FreeCAD document.
4. Replacing a parameter must update dependent features through recompute without requiring a new builder or destructive document rebuild.
5. Derived parameters retain dependency links and cannot be represented as more certain than their inputs.
6. A change to one component must not silently modify unrelated components. Cross-component changes occur through explicit interface/assembly dependencies.

The first parameter model is intentionally small and FreeCAD-independent. It includes `user_confirmed` as a distinct evidence status (for example, the user-confirmed 0.8 mm bevel height, which is not claimed to be a physical measurement) and `observed` for directly visible topology such as the three phase-plug supports. It should be extended only when real component needs demonstrate additional semantics.

## Source audit and migration sequence

The source-code and parameter audit maps repository macros—not a saved document—to component builder ownership. The legacy integrated macro is retained unchanged as a regression reference.

1. Trace each existing component's source macro, source objects/features, named parameters, provenance and dependencies. Identify competing definitions and source divergence, especially the later motor/pole-piece construction versus the simpler integrated motor envelope.
2. Extract existing geometry into component builders, retaining source dimensions, feature histories and stable names where practical. Do not redraw already constructed components to make them modular.
3. Introduce the assembly orchestrator and replace duplicated integrated geometry with builder calls only as each extraction is shown equivalent.
4. Compare modular output against the legacy integrated macro in FreeCAD 1.1.3: object inventory, shape validity, placements, interfaces and parameter/evidence records.
5. Construct genuinely missing geometry: actual terminal PCB and fastener solids; refine the already constructed voice-coil and motor geometry as evidence improves.
6. Add exploded-view definitions over verified assembled placements.

The previous saved document, which contained only the flange and bevel, is not a prerequisite for steps 1–3. A generated document or live FreeCAD session becomes necessary for execution, recompute and geometric regression validation.

## Non-destructive update contract

The current integrated macro begins by closing an existing document named `FT17H_Component_Assembly` and creating a new document. That is acceptable only for the legacy full-build reference. It is explicitly unsuitable as the update contract for component builders.

A component update must not close/recreate the document, clear the assembly, or delete objects owned by another builder. Builders locate their own stable group/body by identity, update owned features in place where practical, and fail explicitly if an unsafe migration is required.

The document distinguishes component definition/source geometry, component instance/assembled placement, interfaces and exploded presentation displacement.

## Exploded-view contract

An exploded view is a named presentation projection of assembled component instances. It consists of ordered steps identifying stable component IDs and presentation translations (and, only if needed, presentation rotations).

- A step may move a component or group/subassembly.
- Multiple steps may accumulate for a component in a detailed view.
- Assembled placement remains unchanged by the explosion definition.
- Explosion offsets are not physical dimensions, clearances, tolerances or evidence about real disassembly.
- A complete-driver view and motor/phase-plug detail view are intended. Offsets and exact ordering follow component and placement verification.

The explosion data model and presentation adapter are independent of FreeCAD's native Assembly workbench API. The adapter uses ordinary document-object placements and persistent `App::PropertyPlacement` values to retain each mapped object's canonical assembled placement. It can apply either named view, switch between views from the saved assembled state, and restore the assembly after reopening an exploded FCStd. It does not modify component geometry or treat display offsets as physical disassembly dimensions. The pinned FreeCAD 1.1.3 headless smoke test exercises application, object/volume invariance, exploded save, assembled restore, and restore after reopening. GUI visual inspection and any TechDraw-specific presentation remain separate, unverified tasks.

## Exploded presentation implementation

Two named provisional presentations are now populated: `complete_driver` and `motor_phase_plug_detail`. Their offsets are illustrative display translations chosen to expose component relationships; they are not measured separations, clearances, service paths or a physical removal sequence. The top-level assembly handle exposes a stable-ID-to-object presentation map, while each builder remains the sole owner of its geometry.

The adapter is in `python/ft17h/exploded_views.py`. It captures canonical assembled placements on the mapped document objects, applies translations in the assembly coordinate frame, records the active view on the assembly parent, and restores the canonical placements either from the live assembly handle or from a reopened document. The new `build_ft17h_exploded_driver_assembly.FCMacro` builds and displays the complete-driver presentation; `build_ft17h_motor_phase_plug_detail.FCMacro` builds and displays the motor/phase-plug detail; `restore_ft17h_driver_assembly_presentation.FCMacro` restores a saved document to assembled placement. The original assembly macro remains the assembled-state entry point.

The pinned FreeCAD 1.1.3 smoke test now exercises both the assembled and exploded FCStd paths, including object inventory and volume invariance, switching between both named views, placement restoration, and restoration after reopening. A passing headless test will establish API/runtime and persistence behaviour only; user GUI inspection of both views remains necessary to assess visual usefulness and any further offset refinement.

## Current state

The modular FT17H implementation contains independent builders for the mounting flange, aluminium cover, front case/horn, rear housing, phase plug, motor, carrier surround, voice coil, terminal PCB and provisional fasteners, composed by the top-level driver assembly. Builders retain ownership of source component geometry and parameters; the assembly owns instance placement, the horn-passage/flange Boolean composition and interface validation; exploded offsets remain presentation-only. The front case builder retains the horn meridian and lateral-drawing mouth profile: tractrix reaches the Ø40 mm inner mouth, the natural offset wall meets a flat radial shoulder, and the Ø43.2 mm outer diameter descends vertically with no external bevel. The assembly fuses that passage with the flange-owned external cone into one visible `front_horn_flange` physical member. The three concealed motor fasteners retain their original image-derived flange-registered centres (r=24.7 mm, phase=84.2° +Y-up) but now enter from the rear-facing motor plate, with heads behind the face and shanks projecting forward toward the horn. The user-confirmed retention sequence is horn → phase-plug ring → cardboard dome/voice-coil carrier → dome → voice coil → motor face. Exact-head Debian Testing / FreeCAD 1.1.3+dfsg-3 run #50092852125 passed all 15 job steps, including component BRep checks, rear-entry screw seats, the full assembly stack/exploded checks and save/reopen. Artifact #17133509130 was downloaded and inspected; see the current continuation trace for the measured report outputs. Physical screw identity/thread engagement, motor rear stack, carrier/cardboard material and seat, cover attachment, acoustic performance and local GUI visual inspection remain separate unresolved evidence gates.


## Voice-coil / magnetic-gap construction update

The former and magnetic gap are now represented as a coupled mechanical fit rather than unrelated component dimensions.

A new FreeCAD-independent interface contract is provided at `python/ft17h/interfaces/voice_coil_gap.py`. It evaluates:
- inner radial clearance between the pole-piece OD and former ID;
- outer radial clearance between winding OD and the outer gap boundary;
- axial overlap between the winding envelope and the gap.

The current editable construction seed is explicitly preliminary: pole-piece OD 13.3 mm, former ID/OD 13.7/14.1 mm, winding OD 15.8 mm and outer gap ID 16.2 mm. This yields 0.2 mm inner and 0.2 mm outer radial clearances. The axial seed provides 2.5 mm winding/gap overlap. These are not measurements or manufacturing tolerances. The nominal Ø16 mm reference is not treated as the former or winding diameter.

A new `voice_coil` builder creates three distinct outputs: hollow former, dome cap and winding-clearance envelope. The winding envelope is a reference solid, not a representation of individual wire turns. Its standalone entry point is `build_ft17h_voice_coil_component.FCMacro`. The builder exports the fit report and rejects inverted radial nesting, non-positive clearances and absent axial overlap.

The motor builder now supplies its provisional pole-piece and gap-boundary parameters to the shared fit contract. Those values remain image-derived construction inputs, not verified physical pole-piece or top-plate dimensions. The axial section and rear motor stack remain unresolved.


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


## First composition layer: motor and voice coil

The composition-only helper at `python/ft17h/assembly/motor_voice_coil.py` now invokes the motor and voice-coil builders and passes the motor's pole-piece diameter, outer gap diameter and axial stations directly into the voice-coil fit contract. The helper does not create component geometry. It returns both builder handles, the shared interface inputs and the fit report.

An optional assembly-frame placement is applied to all returned motor and voice-coil objects after both builders have created component-local geometry. This is an instance transform owned by the composition layer; it does not alter either builder's local dimensions. The helper is intentionally a focused subassembly, not yet a complete FT17H assembly orchestrator. Case, flange, cover, phase-plug, rear-housing, carrier-surround, PCB and fastener composition remains to be integrated.

The registry now points to the actual standalone motor and voice-coil macro entry points. This corrects stale macro paths and records both motor and voice-coil as constructed preliminary geometry rather than treating the voice coil as wholly absent. FreeCAD execution, shape validity, placement persistence and repeat-run behaviour remain unverified.


## Second composition layer: front case and phase-plug stack

The composition-only helper at `python/ft17h/assembly/front_acoustic_stack.py` invokes the existing `front_case` and `phase_plug` builders. It does not recreate the case, horn, bullet, supports or carrier geometry.

The front-case builder's returned drawing-datum reference placements are applied by the composition layer to the case and horn outputs unless explicit alternatives are supplied. The legacy integrated macro also contains explicit preliminary throat-relative offsets: bullet base 0.8 mm behind the throat, supports 0.8 mm behind the throat and carrier 0.4 mm behind the throat. These are now assembly-level parameters with their original provenance and preliminary status, and are used to generate initial phase-plug instance placements. They are not promoted to measured seating dimensions or confirmed clearances; callers can override all three placements explicitly.

The helper returns the throat datum, applied instance placements, parameter records and explicit evidence boundary. Its standalone entry point is build_ft17h_front_acoustic_stack.FCMacro, and ft17h.assembly exports the helper.

The carrier-surround component has now been extracted into python/ft17h/components/carrier_surround.py, with standalone entry point build_carrier_surround.FCMacro. Its annular geometry and three lead-wire interruptions preserve the legacy integrated macro's construction topology. The modular motor builder now owns the matching annular locating recess and lead-relief cuts. Both builders consume the same motor-owned interface parameters, so the recess and surround cannot silently drift to independent radii, relief widths, counts or angular phases.

The current shared construction values remain preliminary: recess inner/outer radii 11.5/12.5 mm, recess depth 1.0 mm, two wire-relief cuts with independent angular parameters, and surround thickness 0.8 mm. These dimensions remain visual placeholders. The earlier approximately 281-degree screen-angle phrase belongs to a previous image-frame convention; the three motor screws use a separate +Y-up placement phase of 84.2 degrees. The surround builder rejects thickness greater than recess depth.

The front acoustic stack now composes front case, phase plug, motor and carrier surround. The motor front datum is scaffolded from the top of the phase-plug carrier, preserving the legacy relationship. A caller may override that motor placement; partial phase-plug placement overrides retain defaults for unspecified components. The motor recess and surround are placed together as one matched interface.

Source-level tests cover shared parameter ownership, relief angular pattern, recess nesting, surround thickness limits and assembly placement. They are not a substitute for FreeCAD geometry execution. The three photographed motor-fixing centres remain the original flange-registered pattern: radius 24.7 mm and phase 84.2 degrees in the FreeCAD +X-right/+Y-up frame, giving one upper and two lower positions. The radius is derived from the ratio of the three larger front-case aperture circumradius (126.8 px) to the four drawing-defined flange-hole circumradius (195.1 px), multiplied by the Ø76 mm flange PCD radius (38 mm). These manual image picks remain preliminary, not physical metrology. `motor.py` now owns the three through-bores and rear-facing counterbores; `fasteners.py` generates three separate Phillips candidate solids. Heads bear on the rear-facing motor-plate plane at local Z=`front_plate_depth`; shanks point forward (-Z) through the motor face toward the horn/front-case retention stack. Host holes and screw centres remain distinct from the four outer flange fasteners and the separate Ø7.1 mm central drawing datum. Candidate screw identity, thread, receiving substrate, engagement, and dimensions remain provisional. Headless FreeCAD BRep and persistence validation are provided by the current Debian CI; this does not establish physical seating or local interactive display.


The legacy lead-relief boxes span the full radial width of the surround annulus and its full 0.8 mm thickness. The current Boolean construction therefore may represent the interrupted annulus as multiple disconnected solids rather than one continuous solid. No unobserved bridges or tabs have been added to force single-solid continuity. This is an explicit geometry question for FreeCAD shape inspection and further physical evidence, not something inferred from the word “surround”.


## User-confirmed front-to-rear stack and rear-entry motor screws

The physical retention sequence is:

`horn -> phase-plug ring -> cardboard dome/voice-coil carrier -> dome -> voice coil -> motor face`.

The cardboard carrier and dome are nested/overlapping roles rather than six disjoint axial slabs: the carrier annulus locates around the dome skirt at the motor-front datum, while the dome cap projects hornward. The voice-coil former/winding extends rearwards from the dome skirt into the motor magnetic gap. The phase-plug bullet/support/ring group remains a connected subassembly forward of the cardboard carrier.

The three motor-fixing screws are now oriented in the opposite direction from the earlier model. Their heads and Phillips recesses face the rear-facing side of the motor front plate at local `Z=front_plate_depth`; their shanks extend forward in `-Z` through the motor face toward the front-case/horn retention stack. The motor plate owns the matching through-bores and rear-entry counterbores; the screws are separate assembly solids.

Their XY positions are deliberately unchanged from the early four-flange-hole registration: `r=24.7 mm`, `phase=84.2°` in FreeCAD +Y-up, at `(2.4961, 24.5736)`, `(-22.5294, -10.1251)`, and `(20.0333, -14.4485)` mm. The radius comes from `126.8/195.1 × 38 mm` (three larger front-case fixing apertures relative to the four drawing-defined holes on Ø76 mm PCD). These are image-derived preliminary coordinates; no new positions were inferred during the orientation correction. The separate Ø7.1 mm central three-point datum is not this fixing pattern.

The candidate family/envelope (Phillips, nominal M2.5 candidate; 4.7 mm head, 1.8 mm head height/counterbore, 2.5 mm shank, 8 mm under-head length) remains provisional. The model does not claim catalogue identity, thread, receiving substrate, or engagement. Exploded presentation moves the screws rearwards beyond the motor face to expose their rear-facing heads; these offsets are display transforms, not extraction measurements.

## Terminal carrier PCB / front-case cutout pairing

The front case owns the terminal opening; the PCB builder consumes that interface rather than defining a second independent opening-sized part. The opening remains 29.6 × 5.3 mm, horizontally centred, with its centreline 22.0 mm from the rear datum. The lower (-Y) face orientation remains a photo-based placeholder.

The `components/terminal_pcb.py` builder creates a separate carrier plate in front-case local coordinates. Its X outline is derived from the case opening using a preliminary 0.2 mm clearance on each edge, currently producing 29.2 mm width; the 8.0 mm Y depth and 1.0 mm Z laminate thickness remain provisional construction inputs. The board and case share the same assembly placement. The builder does not edit the case or duplicate its cutout geometry.

The side elevation in Library image `fostex_FT17H.png` shows two metal terminal blades below the PCB carrier. The builder now returns a separate two-solid `TerminalMetalContacts` envelope object alongside the carrier plate. Their symmetric X positions are represented at ±8.2 mm from the carrier centre, with provisional raster-derived blade envelopes 2.6 mm wide and 4.2 mm projecting below the carrier. A 0.5 mm blade thickness is a visualisation placeholder. The side elevation does not resolve the terminals' Y/depth position, so their default mid-depth placement is explicitly an editable `terminal_depth_offset = 0.0 mm` projection assumption, not an observed coordinate. The offset is constrained to remain within the carrier depth and can be revised when physical inspection or another calibrated view establishes it. The source drawing's Ø87 mm flange callout provides the raster registration basis; none of these envelope dimensions is promoted to a physical measurement.

The paired composition helper is `assembly/front_case_terminal.py`, with standalone entry point `build_ft17h_front_case_terminal_interface.FCMacro`. The earlier photograph `fostex_ft17h-bare-drive-without-phase-plug.jpg` supports the separate carrier-board topology; the side elevation in `fostex_FT17H.png` now supplies the two terminal positions. Terminal metal gauge, stamped bends, copper pads, holes, solder joints, conductor routing and actual PCB laminate specification remain unresolved.

The headless FreeCAD assembly smoke test now checks the two terminal envelopes against the carrier's X/Z registration, verifies that they meet the carrier without overlapping the laminate, and checks the flange hole/counterbore BReps. These tests validate the provisional model construction only, not physical fit or electrical continuity.



## Motor-front A–D update — 2026-12-12

This section supersedes the earlier three-lead-relief description and values above. The motor builder now represents A as a separate annular magnetic-gap clearance and passes its radial/axial dimensions to the voice-coil builder through the front acoustic stack. B is the concentric carrier-locating recess at a user-provisional 1.0 mm depth. C and D are two distinct wire-relief cuts at B's floor, each with a user-provisional additional depth of 0.5 mm. Width, radial extension and their independent angular positions remain construction placeholders; the earlier three-slot 120-degree assumption is removed. The carrier-surround builder consumes the same two C/D parameters. The dome/voice-coil carrier and cardboard surround are not yet confirmed to be the same physical component. The calculated 0.2 mm A-gap clearances are consequences of preliminary paired parameters, not measured tolerances. The earlier 'FreeCAD execution and shape validation remain outstanding' status is superseded: the pinned Debian FreeCAD motor and complete-assembly smoke tests now validate the relevant BReps and save/reopen path. This does not validate physical fit, measured tolerances or acoustic behaviour; see the 2026-12-17 exact-head validation continuation.


## Flange mounting-hole and counterbore definition

The four drawing-defined Ø4.5 mm mounting holes remain through-holes on the Ø76 mm PCD. Their hole sketch now starts below the lowest point of the 0.8 mm conical bevel so the Ø4.5 cylindrical opening is continuous through both bevel and flange plate; the earlier PCD-plane start could leave a partial cap at the bevel surface. The separate Ø7 mm counterbore remains a provisional head-envelope diameter, while its depth is user-confirmed at 0.8 mm. The pocket starts at the bevel's lower axial datum and is limited to the bevel-height zone, ending at the z=0 front-face datum rather than cutting through the 3.0 mm provisional flange plate. The head diameter/clearance and original fastener identity remain unresolved.

The pinned FreeCAD headless smoke test probes each of the four locations: it checks an open Ø4.5 path through the whole flange, clearance through the bevel-zone counterbore, and retained flange material immediately beyond the counterbore depth. This is a geometric implementation check, not confirmation of the original screw specification or physical fastener seating.


## Follow-on: rear concentric feature, horn-mouth land and terminal construction

The rear-housing builder now owns a separate `RearHousingConcentricRearFeature` output. Its Ø51 mm diameter and 2 mm projection are user-confirmed. It shares the rear-housing assembly placement but remains a distinct CAD object; its internal bore/closure section is unresolved, so the current cylindrical solid is an envelope placeholder rather than a claim about hidden material continuity.

The front-case builder now follows the lateral projection in Library image `fostex_FT17H.png`: the tractrix continues to the Ø40 mm inner mouth; the natural normal-offset exterior meets a constant-Z radial shoulder; the OD then descends as a constant-radius vertical cylindrical wall to the mouth plane. The nominal wall offset is 0.8 mm and the added radial extension beyond that wall envelope is 0.8 mm, yielding a total 1.6 mm flat inner-ID-to-OD annular width and Ø43.2 mm outer diameter. There is no external bevel/chamfer at the horn rim. The generated BRep and full assembly report this profile as valid.

The terminal PCB builder now uses the Library photograph `fostex_ft17h-terminals.jpg` as qualitative topology evidence for the carrier, two spade terminals, riveted attachment and a separate retaining-screw reference. User-confirmed terminal constraints are 4 mm attachment-land width, 3 mm spade width, 45° side-elevation bend and 35° top-view splay measured from the radial line through each rivet centre. Rivets are separate solids; their 1.6 mm diameter and 2.0 mm attachment-land length remain preliminary. The retaining screw is represented by a distinct centre reference only; its identity, dimensions and seat remain unresolved.

The operator has confirmed that the drawing-defined 49.5 mm horn-mouth-to-rear-case surface distance governs. With the current 7.1 mm cover height, −0.8 mm cover seat and established rear-case datum, the horn-mouth projection beyond the cover rear reference face is calculated as 0.1 mm. The former 1.0 mm user-confirmed projection and its 0.9 mm difference are retained as superseded historical evidence only; they are not active placement constraints. The 49.5 mm distance terminates at the rear-case surface, not the 2 mm rear projection.


## Terminal carrier outline refinement — 2026-12-14

The carrier is no longer represented as a plain rounded rectangle. Its provisional outline now includes the central relief visible on the terminal-facing edge in Library image `fostex_ft17h-terminals.jpg`. The current construction seeds are 8.5 mm relief width, 1.4 mm relief depth and 0.35 mm relief-corner radius; these are explicitly image-derived placeholders, not calibrated dimensions. The relief is authored on the local +Y edge and brought to the case-entry/terminal-facing −Y edge by the user-confirmed 180° in-plane rotation. The two terminals remain distinct male flat quick-connect spade tabs with 4 mm riveted attachment lands, tapered shoulders, 3 mm blades, 45° side bend and 35° outward splay from each rivet-centred radial line. Their sheet gauge, stamped radii, rivet dimensions and mating receptacle standard remain provisional or unresolved.

The carrier outline now includes a central terminal-facing edge relief (8.5 × 1.4 mm with 0.35 mm corner radius; all three values provisional/image-derived). The male flat spade-tab representation exposes editable shoulder length, clipped-tip chamfer and rivet shank/head parameters. Current provisional visualisation seeds are 0.8 mm shoulder, 0.5 mm tip chamfer, Ø1.6 mm shank and Ø2.4 × 0.3 mm low-profile head. The 3 mm blade, 4 mm attachment land, 45° side bend, 35° outward top splay and 180° carrier rotation retain user-confirmed status. Exact stamped profile, sheet gauge, rivet profile and receptacle fit remain unresolved.

The horn mouth BRep now contains the complete 1.6 mm radial flat from the Ø40 mm tractrix inner mouth to the Ø43.2 mm outer diameter, plus a distinct upper radial shoulder and vertical OD cylinder. The no-bevel lateral profile is validated by the exact-head Debian run #50092852125. Any contrasting GUI face colour remains presentation only. The 1 mm cover-relative placement still references the cover's rear/underside face; that datum and physical cover seat/attachment remain evidence-gated and have not been altered by the horn/screw changes.


## Motor/phase-plug detail exploded ordering

The motor/phase-plug detail presentation keeps the physical component identities separate and shows the axial stack from the horn-facing side toward the motor:

1. Voice-coil dome.
2. Cardboard carrier surround.
3. Voice-coil former.
4. Motor front plate.

This is the user's required exploded-view ordering, not a newly inferred physical disassembly sequence. The dome builder output, cardboard carrier-surround builder output, former builder output and motor front-plate output are mapped independently. The winding-clearance envelope follows the former as a non-physical visualisation object; it is not presented as another physical component. The motor front-plate identity maps only to the motor builder's `front_plate` object, not the whole motor/pole-piece group. The phase-plug bullet, radial supports and its own annular carrier remain separate additional outputs toward the horn side; the phase-plug carrier is not the cardboard carrier surround.

The detail view's axial offsets are provisional display translations in assembly coordinates. The current sign convention is hornward `-Z`, motorward `+Z`; the offsets establish visual ordering only and do not represent measured extraction distances or alter the canonical assembled placements. Headless validation checks distinct object identity, strict displayed Z ordering, object inventory invariance, BRep volume invariance and the existing save/reopen restoration path.

## FreeCAD CI execution efficiency

The pinned Devuan Freia / FreeCAD 1.1.3 job remains one container. The pure-Python contract suite runs first under system Python; the motor and full-assembly document smoke tests then run as separate `FreeCADCmd` invocations inside that same installed container. An experiment to run both scripts sequentially inside one FreeCAD process failed during document teardown with `Cannot access attribute 'Name' of deleted object`; the combined runner was removed rather than weakening or working around FreeCAD's document-lifecycle behavior. This retains one container setup and one dependency installation while isolating the two document-level smoke tests. The workflow is limited to PR events for feature branches and push events on `main` / the stacked base branch, avoiding duplicate push-plus-PR validation for the same feature-branch commit. A concurrency group cancels superseded runs for the same PR/ref. Test assertions are unchanged; efficiency changes do not relax validation.


## Focused horn and unified phase-plug validation

`tests/headless_horn_phase_plug_smoke.py` isolates the front-case horn and connected phase-plug builders from the full-driver assembly. It checks the raster-derived 40 mm internal mouth, separate 0.8 mm wall and 0.8 mm planar mouth land, BRep validity, 4 mm cylindrical phase-plug barrel, bullet/support/carrier positive intersections, one-solid Boolean fusion and save/reopen persistence. The full-driver smoke still runs separately; its existing PCB terminal-facing relief common-volume failure is not bypassed or weakened by the focused test.


## Aluminium-cover teardown evidence — 2026-12-17

Library teardown photographs `fostex_ft17h-ldsound.ru-3.jpg` and `fostex_ft17h-ldsound.ru-4.jpg` show a separate bright annular metal component removed from the front assembly. The same photographs show an assembled example with the annulus installed and an exposed front-case example with three internal fixing positions visible. The close view `fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg` distinguishes these three internal positions from the four outer flange fasteners.

This supports the physical identity and broad role of a separate annular cover over the internal fixing region. It does not establish the cover's underside section, exact seat, attachment method or wall thickness. The current 0.5 mm normal-offset return remains a provisional construction parameter; do not treat the photographs as a calibrated section or change the production builder without further evidence. Detailed source hashes and observations are recorded in `aluminium-cover-section.md`.


## Concealed motor-fixing screw interface — 2026-12-18

The three motor-fixing screws enter from the front-case cone. Their heads sit in axial cylindrical recesses cut into the integral conical transition; the separate aluminium cover must clear the tightened heads. The screw shanks extend rearward into blind threaded-pilot representations owned by the motor front plate. Head-seat geometry is owned by the flange builder; pilot holes are owned by the motor builder; installed screw placement and under-head length are derived by the assembly composition layer. The 2.05 mm pilot diameter and 2.5 mm engagement are provisional M2.5-scale candidates only. Exact thread identity, material suitability and cover clearance are not yet validated. This interface does not change assembled component placements for exploded presentation.


## Lateral screw-seat and terminal azimuth correction — 2026-12-18

The cone counterbore datum is now calculated at the highest cone-surface station at the outer edge of the full candidate counterbore radius, rather than at the screw centreline. This makes the axial cylindrical recess open through the sloped cone while keeping the head clear of the separate cover. This is required because the screw axes remain parallel to motor Z while the conical surface is sloped. A separate coaxial shank-clearance passage continues through the cone to the motor-front interface; the motor plate retains the blind threaded-pilot representation. The full headless assembly smoke checks the screw solids against both the cone host and the separate aluminium cover. Candidate head, recess, bore and thread dimensions remain provisional.

The aluminium cover now owns three axial shank-clearance holes through its top annular land, derived from the motor-owned screw centres and provisional Ø2.7 mm clearance diameter. These are clearance passages, not head counterbores; the screw heads remain seated in the flange-owned conical recesses. The headless smoke checks the cover remains one valid solid and that the complete screw solids clear both cover and cone.

The terminal opening and PCB now share a +90° azimuth from the former -Y wall to +X. The board, terminals, rivets and retaining-screw reference are transformed together; the local 180° tab-facing orientation is preserved. The combined orientation is 270°. See the dated continuation trace for the screenshot evidence and exact validation boundary.
