# FT17H component extraction inventory

This is the extraction map for the current integrated macro, not a claim that independent builders already exist. Stable IDs are intended to survive source-file reorganisation and should not be derived from display labels.

| Stable ID | Current representation in integrated macro | Intended builder boundary | Notes |
|---|---|---|---|
| `mounting_flange` | PartDesign Body; revolved section and mounting-hole feature | Mounting flange | Includes four outer mounting locations and the provisional bevel-side counterbore definition. Preserve the unresolved fastener/thickness conflict. |
| `aluminium_cover` | PartDesign Body; annular Revolution | Aluminium cover | Separate from flange shoulder and horn-mouth rim. |
| `horn_passage` | PartDesign Body; revolved first-pass tractrix wall | Horn passage | Tractrix remains a profile hypothesis, not an asserted stock contour. |
| `front_case` | Hollow Part feature with terminal opening | Front case | Preserve terminal-board opening and its uncertain orientation separately from the board. |
| `rear_housing` | Hollow Part feature | Rear housing | External form and 1 mm wall remain provisional where recorded. |
| `phase_plug_bullet` | PartDesign Body; Revolution | Phase-plug bullet | Scaffold dimensions remain provisional. |
| `phase_plug_supports` | Three separate support solids | Phase-plug supports | Preserve three identities and their relationship to the retaining/support ring. |
| `phase_plug_carrier` | PartDesign Body; annular Pad | Phase-plug carrier | Separate from bullet and supports. |
| `carrier_surround` | Annular Part feature | Cardboard carrier surround | User-identified clamp-stack component; dimensions remain placeholders. |
| `motor_front` | Initial motor-front interface representation | Motor-front assembly | Keep front plate, locating recess, lead reliefs and fixing locations separately inspectable where practical. |
| `motor_rear_envelope` | Rear cylindrical motor envelope | Motor rear envelope | Fit-constrained placeholder, not a measured motor diameter or magnetic-circuit model. |
| `terminal_board` | Separate board placeholder | Terminal board | Distinct from the case cutout and the lead-wire route. |
| `central_front_features` | Construction reference geometry | Central front-feature references | Do not conflate with the three motor fixing locations or four flange holes. |
| `motor_fixing_pattern` | Three motor-front fixing bores and reference sketch | Motor fixing interface | Radius/phase are image-registration provisional; bore size is a visual placeholder, not a thread definition. |
| `horn_mouth_rim` | Construction reference geometry | Horn-mouth rim | Distinct from the aluminium cover and acoustic passage. |

## Extraction order

The order is a dependency-aware proposal, not a forced lifecycle:

1. Extract the flange and cover as independent builders, preserving their mating datum and current geometry.
2. Extract the phase-plug bullet, supports and carrier as distinct builders; preserve their provisional axial relationship to the throat.
3. Extract the carrier surround and motor-front interface, including the non-annular lead-wire reliefs and terminal-board relationship.
4. Extract the horn passage and front/rear case geometry.
5. Extract the terminal board and reference-only features.
6. Make the assembly composer instantiate/update these components and own only their relationships and placements.

The order may change if inspection of the complete macro reveals a safer boundary. Do not split a feature merely to satisfy this table if its FreeCAD dependency/history makes that unsafe; record the reason and preserve stable component identity.

## Required extraction evidence

For each builder, record:
- source macro revision and source object/feature names;
- objects owned and objects explicitly not owned;
- input parameters and evidence statuses;
- stable output object names;
- expected solid/surface topology and shape count;
- assembled placement and mating interfaces;
- successful FreeCAD 1.1.3 execution, recompute and save/reopen observations;
- comparison against the integrated reference output.

Static syntax checks and analytic prechecks are useful but do not establish FreeCAD execution or physical correspondence.
