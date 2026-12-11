# FT17H component extraction inventory

This inventory distinguishes the state of the **geometry** from the certainty of its **parameters**. A component can be fully constructed while some of its dimensions remain preliminary. Such a component is still a valid assembly participant: its provisional parameters are explicit, editable inputs to a parameterized builder, not reasons to defer construction.

The restructure is primarily preservation, extraction and modularisation of existing FreeCAD geometry, followed by construction of the genuinely missing parts. Do not redraw an existing component merely to make it modular.

| Stable ID | Geometry state | Intended builder boundary | Parameter/evidence notes |
|---|---|---|---|
| `mounting_flange` | **Constructed** | Mounting flange | Includes bevel and existing mounting-hole geometry. Preserve feature history; verify the counterbore/fastener definition rather than silently redesigning it. |
| `aluminium_cover` | **Constructed** | Aluminium cover | Existing annular cover; keep distinct from flange shoulder and horn-mouth rim. |
| `hidden_screws` | **Locations identified; solids not modelled** | Three hidden fasteners and coordinated bores | Locations exist. Fastener solids and final hole/counterbore definition remain to be constructed/confirmed. Distinct from four flange mounting holes. |
| `horn_passage` | **Constructed first-pass approximation** | Horn passage | Preserve current geometry; profile interpretation and dimensions remain revisable. |
| `front_case` | **Constructed; wall thickness provisional** | Front case | Existing outer case and slot/opening are modelled. Wall thickness remains a preliminary parameter. Preserve slot relationship to terminal carrier PCB. |
| `rear_housing` | **Constructed placeholder/envelope** | Rear housing | Preserve current geometry and provisional dimensions; inspect exact feature/object state during extraction. |
| `phase_plug_bullet` | **Constructed approximation; free-standing** | Phase-plug bullet | Existing approximation is a distinct component. Do not treat it as missing or replace it during modularisation. |
| `phase_plug_supports` | **Constructed approximation** | Phase-plug supports | Preserve individual supports and existing relationship to plug/carrier. |
| `phase_plug_carrier` | **Constructed approximation** | Phase-plug carrier | Keep distinct from bullet and supports. |
| `carrier_surround` | **Constructed / provisional representation** | Cardboard carrier surround | Preserve clamp-stack relationship; verify exact geometry and evidence status during extraction. |
| `motor_front` | **Constructed** | Motor-front / pole-piece assembly | Includes motor/pole-piece representation and registration relief. Preserve existing registration features. |
| `motor_rear_envelope` | **Constructed provisional envelope** | Motor rear envelope | Preserve as editable envelope, not a measured magnetic-circuit model. |
| `motor_fixing_pattern` | **Locations/registration constructed** | Motor fixing interface | Three hidden screw locations are identified. Keep distinct from four flange mounting holes and central front features. |
| `terminal_carrier_pcb` | **Not yet modelled** | Terminal carrier PCB | Receives coil leads and extends through the case slot. Model board, seating, terminal details and lead route as one coordinated interface. |
| `dome_voice_coil_former` | **Not yet modelled** | Dome and voice-coil former | Keep dome and former separately identifiable if construction/fit requires it. Use preliminary parameters where needed; do not invent measurement certainty. |
| `central_front_features` | **Constructed reference geometry** | Central front-feature references | Preserve separately; do not conflate with three motor fixing locations or four flange holes. |
| `horn_mouth_rim` | **Constructed reference geometry** | Horn-mouth rim | Distinct from aluminium cover and acoustic passage. |

## Parameter and evidence policy

Every component builder is parameter-driven. Geometry is generated from a component's named parameter set rather than dimensions scattered through construction code.

Each parameter record must retain:
- stable parameter name and owning component;
- value and unit (or an explicit unknown value);
- epistemic status, at minimum: drawing-specified, measured, derived, preliminary, or unknown;
- provenance/reference and a concise note explaining the basis or unresolved question;
- relevant dependencies where a value is derived from other parameters.

**Preliminary values are first-class model inputs.** They may be estimates, image-derived values, nominal placeholders or convenient construction values. They must be visibly marked preliminary and easy to replace. A component can be constructed and assembled with such values. Replacing a parameter should trigger recomputation of dependent geometry; it should not require rewriting the builder or reconstructing unrelated components.

Do not silently promote a placeholder to measured, treat an absent value as zero, or allow a derived value to appear more certain than its inputs. Geometry state and parameter evidence state are separate axes: for example, the front case is constructed even though its wall thickness is preliminary; the phase plug is constructed even though its profile is approximate.

## Restructure strategy

1. Audit the actual saved document/object tree and integrated macro. Record exact object names, types, feature dependencies, placements and ownership.
2. Map existing geometry to stable component IDs without changing its shape or placement.
3. Extract existing components into independently owned, parameterized builders. Choose order from actual feature dependencies and safe update boundaries, not from a generic parts list.
4. Ensure each builder can create/update its own component without closing/recreating the document or modifying sibling components.
5. Compose the complete assembly from the component definitions and explicit interfaces; do not duplicate geometry in the assembly composer.
6. Construct the genuinely missing dome/former, hidden fasteners and terminal carrier PCB using preliminary parameters wherever necessary.
7. Add complete-driver and motor/phase-plug exploded presentations only as presentation transforms over verified assembled placements.
8. Compare modular output with the integrated reference before retiring or reducing the legacy macro.

The missing parts do not block extraction of existing geometry. Nor do uncertain dimensions block construction when a clearly marked preliminary parameter can support a useful model.

## Required extraction and builder evidence

For each builder, record:
- source macro revision and exact source object/feature names;
- geometry state and parameter evidence states independently;
- owned and explicitly non-owned objects;
- named input parameters, units, provenance, status and dependencies;
- stable output object names and expected topology;
- assembled placement and mating interfaces;
- successful FreeCAD 1.1.3 execution, recompute and save/reopen observations;
- comparison against the integrated reference output.

Static syntax checks and analytic prechecks do not establish FreeCAD execution or physical correspondence.
