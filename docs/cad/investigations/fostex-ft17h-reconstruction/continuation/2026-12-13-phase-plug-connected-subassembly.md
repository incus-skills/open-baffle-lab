# FT17H phase-plug connected-subassembly correction — 2026-12-13

## User intent and evidence

The user confirmed that the phase plug must be a single mechanically connected subassembly, explicitly identifying the Library photograph `fostex_FT17H/fostex_ft17h-phase-plug.jpg` as the topology reference. The photograph is used to establish the central bullet, three radial supports and annular carrier as a connected arrangement. It is not used as a calibrated dimensional source.

The earlier modular builder preserved three separate output identities but left their geometry disconnected: the supports occupied the bullet's narrow tip region, ended exactly tangent to the carrier's inner radius, and the carrier was axially displaced from the support plane.

## Source correction

- Kept the bullet, support compound and carrier as separately identifiable component outputs.
- Moved the support axial station to the provisional wider bullet section at local bullet station 4.0 mm. The support set is therefore placed at the bullet's throat-relative offset plus 4.0 mm.
- Set the support inner radius to the existing provisional 3.2 mm; the generic bullet profile interpolates to 3.5 mm radius at the contact station, producing 0.3 mm provisional radial overlap.
- Extended the support outer radius to 9.3 mm against the carrier's 9.0 mm inner radius, producing 0.3 mm provisional overlap into the annular carrier.
- Aligned the carrier and supports to the same axial joint plane. The carrier top continues to define the motor-front scaffold datum.
- Added a FreeCAD-independent profile interpolation helper and builder checks for support span, bullet engagement and carrier engagement.
- The assembly composition derives the support offset from the bullet offset plus contact station, derives the carrier offset from the support plane, and rejects explicit placements that break either physical joint.
- All changed dimensional/placement values remain `preliminary`; only the observed count/topology of three supports and the connected arrangement are evidence-backed. No photo-derived millimetre dimensions are claimed.

## Tests changed

Added pure-Python assertions for the interpolated 3.5 mm bullet radius at station 4.0 mm and the two 0.3 mm provisional radial overlaps. Updated front acoustic stack placement tests for the connected default positions and added rejection of disconnected explicit placements.

These tests are source-level checks only. They do not substitute for FreeCAD Boolean/shape validation or inspection of the resulting solids in the GUI.

## Validation boundary

No local FreeCAD RPC/GUI session is exposed to this agent. The user must still execute the updated assembly macro in FreeCAD 1.1.3 and inspect the resulting bullet/support/carrier joints, recompute messages, repeat-run update and save/reopen behaviour. CI must be checked against the exact updated head before its results are recorded.

## Next bounded action

Run the targeted pure-Python and FreeCAD 1.1.3 assembly smoke tests on the updated PR head, then inspect the connected phase-plug geometry in the user's local FreeCAD session. Do not resume exploded-view work in this increment.
