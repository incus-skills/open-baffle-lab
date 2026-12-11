# FT17H component extraction inventory

This inventory distinguishes geometry state from parameter certainty. A component can be constructed while some dimensions remain preliminary. The restructure is preservation and extraction of existing macro-defined geometry, followed by construction of genuinely missing parts. Do not redraw existing components merely to make them modular.

## Target component builders

| Stable builder ID | Builder ownership | Current geometry state | Source mapping / notes |
|---|---|---|---|
| `mounting_flange` | Flange, bevel and flange-owned mounting-hole features | Constructed | Integrated macro's `MountingFlange`; compare with the earlier standalone flange macro before choosing the canonical feature history. Four flange holes remain distinct from hidden motor screws. |
| `aluminium_cover` | Cover profile and bevels | Constructed | Integrated macro's `AluminiumCover` and standalone source history if applicable. Preserve its own axial placement/interface. |
| `front_case` | Front case, horn passage and their references | Constructed; wall/profile parameters partly provisional | `FrontCaseOuterEnvelope`, terminal opening, `TractrixHorn`, horn-mouth reference and front-case scaffold source. Keep case slot as an explicit PCB interface. |
| `rear_housing` | Rear shell and interfaces | Constructed provisional envelope | `RearHousingOuterEnvelope`; preserve editable wall/envelope parameters. |
| `phase_plug` | Bullet, supports and carrier as distinct outputs | Constructed free-standing approximation | `PhasePlugBullet`, `PhasePlugSupports`, `PhasePlugCarrier` and standalone phase-plug macro. Do not merge away their identities or retaining/clamping relationships. |
| `motor` | Motor, pole piece and registration/relief geometry | Constructed; preserve most developed available definition | Integrated `InitialMotorRepresentation` is a less-developed source, not an acceptable substitute for the user's later motor/pole-piece construction. Reconcile all repository source revisions before extraction. |
| `carrier_surround` | Surround and locating/clamping interface | Constructed provisional representation | `CardboardCarrierSurround`; preserve relationship to motor/phase-plug retaining stack. |
| `voice_coil` | Dome and former | Not yet modelled | Construction task. Use preliminary parameters where useful; retain separate dome/former identities if their construction or fit requires it. |
| `terminal_pcb` | PCB, terminals, lead interface and case-slot relationship | Not yet modelled | The integrated `TerminalBoardPlaceholder` is only a visual block, not the PCB. Model the actual board and terminal/lead interfaces. |
| `fasteners` | Hidden screw solids and shared fastener definitions | Locations identified; solids not modelled | Three hidden motor screws. Publish shared fastener dimensions/interface data; flange/motor builders own their own holes and counterbores. Coordinate the final definitions without conflating them with the four flange mounting holes. |

## Preserved subcomponents and references

These are separately identifiable outputs or reference objects within their owning builder; they are not necessarily separate top-level macros:

- phase-plug bullet, three supports and carrier;
- front-case horn passage, shell and terminal opening;
- motor front/pole-piece features, rear envelope and fixing/registration references;
- central front-feature references and horn-mouth rim;
- carrier-surround locating and clamping features.

Keep construction references distinct from physical solids. Do not turn a reference sketch into a physical component or lose its provenance during extraction.

## Parameter and evidence policy

Every component builder is parameter-driven. Geometry is generated from named parameters rather than dimensions scattered through construction code.

Each parameter record must retain:
- stable parameter name and owning component;
- value and unit (or an explicit unknown value);
- epistemic status: drawing-specified, measured, derived, preliminary or unknown;
- provenance/reference and a concise note explaining its basis or unresolved question;
- dependencies where a value is derived from other parameters.

Preliminary values are first-class model inputs. They may be estimates, image-derived values, nominal placeholders or convenient construction values. They must be marked preliminary and easy to replace. Replacing a parameter should recompute dependent geometry; it should not require rewriting the builder or reconstructing unrelated components.

Do not silently promote a placeholder to measured, treat an absent value as zero, or allow a derived value to appear more certain than its inputs. Geometry state and parameter evidence state are separate axes.

## Source audit and extraction sequence

1. Audit repository macro source and parameter definitions. Map source objects/features and their dependencies to the builder boundaries above. No saved `.FCStd` document is required for this source audit.
2. Reconcile competing source definitions, especially the standalone versus integrated flange feature histories and the simple integrated motor envelope versus the later motor/pole-piece construction.
3. The mounting-flange builder has been extracted from the integrated macro without changing its section, revolution or Hole-feature definition. See `python/ft17h/components/mounting_flange.py`; its standalone entry point is `build_ft17h_mounting_flange_component.FCMacro`. The phase-plug builder is also extracted as `python/ft17h/components/phase_plug.py`, retaining bullet, three-support compound and carrier as separate outputs; its standalone entry point is `build_ft17h_phase_plug_component.FCMacro`. Phase-plug geometry is component-local, with throat-relative placements reserved for the assembly orchestrator. The aluminium-cover builder is `python/ft17h/components/aluminium_cover.py`, with standalone entry point `build_ft17h_aluminium_cover_component.FCMacro`; it preserves the integrated annular revolution and main bevel/top-land profile, while the flange transition bevel remains in `mounting_flange`. The rear-housing builder is `python/ft17h/components/rear_housing.py`, with standalone entry point `build_ft17h_rear_housing_component.FCMacro`; it preserves the integrated hollow cylinder/taper shell and inner cut in local coordinates, with assembly placement at the original Z=23.5 mm datum. The front-case builder is `python/ft17h/components/front_case.py`, with standalone entry point `build_ft17h_front_case_component.FCMacro`; it returns the hollow front shell and separate tractrix horn passage, preserving the terminal slot and horn meridian checks. The case and horn are local-coordinate outputs with independent reference placements. FreeCAD execution and repeat-run behaviour remain unverified. Continue extracting existing components into independently owned builders without changing geometry or parameter values, selecting order from source dependencies and safe ownership boundaries.
4. Ensure each builder can create/update only its own objects in a supplied document; provide a thin independently executable macro entry point.
5. The front-case builder now returns both the hollow shell and separate horn passage. Its reference placements are derived from the flange thickness, rear-depth and overall-depth datums; these are returned to the assembly rather than baked into local geometry. Compose the complete assembly by calling builders and applying explicit interfaces and assembled placements. Do not duplicate component geometry in the assembly macro.
6. Construct the genuinely missing voice coil/dome, terminal PCB and hidden fastener solids. Host builders own their own holes/counterbores; fastener interfaces coordinate them.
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
