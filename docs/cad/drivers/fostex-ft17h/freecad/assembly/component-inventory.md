# FT17H component extraction inventory

This inventory distinguishes **already constructed geometry**, **constructed approximations/placeholders**, and **not-yet-modelled parts**. The restructure is primarily extraction and modularisation of existing FreeCAD geometry, not a rebuild from scratch. Stable IDs are intended to survive source-file reorganisation and should not be derived from display labels.

| Stable ID | Current state | Intended builder boundary | Notes |
|---|---|---|---|
| `mounting_flange` | **Constructed** | Mounting flange | Includes the bevel and existing mounting-hole geometry. Preserve the existing geometry and feature history; verify the counterbore/fastener definition rather than silently redesigning it. |
| `aluminium_cover` | **Constructed** | Aluminium cover | Existing annular cover; keep distinct from flange shoulder and horn-mouth rim. |
| `hidden_screws` | **Locations identified; screw solids not modelled** | Hidden screw/fastener set | Three hidden screw locations have been identified. Their geometry and the corresponding hole/counterbore definition remain to be completed/confirmed as one coordinated interface. |
| `horn_passage` | **Constructed first-pass approximation** | Horn passage | Preserve the current geometry; tractrix/profile interpretation remains provisional. |
| `front_case` | **Constructed with provisional wall thickness** | Front case | Existing outer case and slot/opening are modelled. Wall thickness remains provisional. Preserve the slot's relationship to the terminal carrier PCB. |
| `rear_housing` | **Constructed placeholder** | Rear housing | Preserve current geometry and its provisional dimensions; inspect exact feature/object state during extraction. |
| `phase_plug_bullet` | **Constructed approximation; free-standing** | Phase-plug bullet | Existing approximation is a distinct component. Do not treat it as a missing component or replace it during modularisation. |
| `phase_plug_supports` | **Constructed approximation** | Phase-plug supports | Preserve individual supports and their existing relationship to the plug/carrier. |
| `phase_plug_carrier` | **Constructed approximation** | Phase-plug carrier | Keep distinct from bullet and supports. |
| `carrier_surround` | **Constructed / provisional representation** | Cardboard carrier surround | Preserve its clamp-stack relationship; verify exact current geometry and evidence status during extraction. |
| `motor_front` | **Recently constructed** | Motor-front / pole-piece assembly | Includes motor/pole-piece representation and registration relief. Preserve the registration features as part of the existing geometry. |
| `motor_rear_envelope` | **Constructed provisional envelope** | Motor rear envelope | Preserve as an editable envelope, not a measured magnetic-circuit model. |
| `motor_fixing_pattern` | **Locations/registration constructed** | Motor fixing interface | Three hidden screw locations are identified. Keep distinct from the four flange mounting holes and the central front features. |
| `terminal_carrier_pcb` | **Not yet modelled** | Terminal carrier PCB | PCB/carrier receives the coil leads and extends through the slot in the case. Its geometry, board thickness, terminal details and exact seating remain to be modelled. |
| `dome_voice_coil_former` | **Not yet modelled** | Dome and voice-coil former | Keep dome and former as separately identifiable geometry if their construction/fit requires it; do not invent dimensions where source evidence is absent. |
| `central_front_features` | **Constructed reference geometry** | Central front-feature references | Preserve separately; do not conflate with the three motor fixing locations or four flange holes. |
| `horn_mouth_rim` | **Constructed reference geometry** | Horn-mouth rim | Distinct from the aluminium cover and acoustic passage. |

## Restructure strategy

The first phase is **preservation and extraction**:

1. Inspect the actual saved document/object tree and the integrated macro's object creation sequence. Record exact object names, types, feature dependencies, placements and ownership.
2. Map each existing constructed component to a stable component ID without changing its geometry. Keep the current integrated macro as a regression reference.
3. Extract the already constructed flange and cover, phase-plug approximation, motor/pole-piece registration geometry and outer case into independently owned builders. The safest order is determined by the actual feature dependencies, not by a generic parts list.
4. Extract the remaining constructed subcomponents and reference geometry, preserving stable object names and assembled placements.
5. Add the assembly composer and exploded-view presentation only after the existing assembled configuration can be regenerated without loss.
6. Model the genuinely missing items: dome/voice-coil former, hidden screws with their coordinated hole/counterbore geometry, and terminal carrier PCB/lead-through relationship.
7. Validate that the modular build reproduces the existing assembly before retiring or reducing the integrated macro.

The missing parts are not prerequisites for beginning extraction of the already constructed geometry. They should remain explicit incomplete components in the registry and assembly rather than being represented by fabricated substitutes.

## Required extraction evidence

For each builder, record:
- source macro revision and exact source object/feature names;
- current state (constructed, approximation, placeholder, or absent);
- objects owned and objects explicitly not owned;
- input parameters and evidence statuses;
- stable output object names;
- expected solid/surface topology and shape count;
- assembled placement and mating interfaces;
- successful FreeCAD 1.1.3 execution, recompute and save/reopen observations;
- comparison against the integrated reference output.

Static syntax checks and analytic prechecks are useful but do not establish FreeCAD execution or physical correspondence.
