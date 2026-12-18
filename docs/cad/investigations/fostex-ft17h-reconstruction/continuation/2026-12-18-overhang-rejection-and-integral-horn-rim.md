# 2026-12-18 — Rejection of the overhang reconstruction

## User correction

The Library image `overhang.jpg` is a view of an **incorrect reconstruction**, not a source reference for the FT17H. The visible projecting ledge/overhang in that image must not be carried into the model.

The user clarified the physical topology:

- There is no such overhang on the driver.
- The horn rim and its sloping external profile are one continuous part.
- Do not model the rim as a separate component, add a projecting lip/ledge at the slope-to-rim junction, or use `overhang.jpg` to derive a dimension or profile station.

This is a user-confirmed correction to the reconstruction, not a new dimensional observation.

## Source audit at branch head

Branch inspected: `investigation/ft17h-modular-assembly`, head `74d6614aa8673df526aaef9b13a97de90a4a3b59`; PR #64 remains open and unmerged.

Relevant existing builders:

- `freecad/python/ft17h/components/front_case.py` owns the tractrix passage and its revolved mouth land/profile.
- `freecad/python/ft17h/components/mounting_flange.py` owns the Ø87 mounting flange and the provisional front conical transition. The transition is currently an additive PartDesign Revolution inside the existing `MountingFlange` Body, with a one-valid-solid postcondition. It is not a separate top-level assembly component.
- `freecad/python/ft17h/components/aluminium_cover.py` owns the distinct removable aluminium cover. That cover remains a separate component and is not the horn rim.

The current source therefore already distinguishes the removable aluminium cover from the structural front transition. However, the exact boundary between the horn mouth/rim profile and the external sloping profile must be represented as one continuous physical part; the incorrect rendered overhang is not a basis for changing any station or parameter. The existing builder split and profile junction need a targeted topology review before changing ownership or merging component builders. Do not mistake a shared Body's multiple PartDesign features for separate physical parts, or separate CAD Bodies for proof of separate physical parts.

## Evidence and parameter treatment

- `overhang.jpg`: rejected reconstruction/render; retained only as a negative regression reference.
- User statement: direct user-confirmed topology correction (no overhang; rim and sloping external profile are one part).
- Existing drawing-defined and image-derived dimensions: unchanged.
- Existing 7.5 mm cone rise and Ø41.5 mm central interface remain image-derived/provisional respectively; this correction does not promote or revise them.
- No new physical measurement, calibrated profile station, fit, or tolerance is established.

## Work boundary and next implementation

This audit does **not** claim the erroneous geometry has already been removed from the FreeCAD source. Before changing the meridian, identify the exact rim-to-slope junction in the existing source and preserve the drawing-governed dimensions and the separate removable cover. The implementation must then:

1. define the rim and external slope as one continuous closed meridian and one physical component;
2. remove the spurious projecting ledge shown in `overhang.jpg`;
3. retain the mounting flange's required outer mounting geometry and the separate aluminium cover;
4. keep all unknown section dimensions explicitly provisional/unresolved rather than scaling the rejected render;
5. add a regression test for the no-overhang topology and single-part continuity, plus the existing one-valid-solid and screw-seat checks.

The exact geometry correction and its tests remain pending; no CAD source or executable test was changed in this documentation-only record. The Skillselion `freecad-scripts` skill was loaded using `skill:github/awesome-copilot#freecad-scripts`, and its `references/geometry-and-shapes.md` and `references/scripting-fundamentals.md` were consulted. No local FreeCAD GUI/Neko inspection or physical measurement was available.


## Parameterized implementation follow-up — 2026-12-18

The user directed that the drawing be constructed with editable provisional values where direct measurements are absent, rather than leaving the geometry unmodelled pending measurements.

Updated `freecad/python/ft17h/components/mounting_flange.py`:

- Added named `front_cone_rim_radius` (20.75 mm default, provisional and constrained to `cover_id / 2`) and `front_cone_base_station_z` (0 mm datum). The Ø65 base radius remains derived from `cover_od / 2`.
- The external profile is represented as one slope beginning at the upper horn rim (20.75 mm radius, z=-7.5 mm using the existing provisional 7.5 mm rise) and reaching the Ø65 base at z=0. No extra radial lip or separate rim segment is inserted between the upper rim and slope.
- The upper rim radius is constrained to the central cover-ID interface, so changing that interface requires changing the rim parameter consistently rather than silently creating a discontinuity.
- Motor screw-seat slope and axial coordinates use the named upper rim radius and cone base. The three axial counterbores and shank-clearance paths therefore follow the same parameterized cone.
- The removable aluminium cover remains separate. Existing flange OD/PCD/mounting-hole pattern and motor screw angular registration were not changed.

Added pure-Python regression tests in `freecad/tests/test_mounting_flange_profile.py` for the direct rim-to-slope profile, coupled rim/interface perturbation, cone-base datum perturbation and screw-seat slope propagation.

Evidence status is retained: the rim/interface radius is provisional; the 7.5 mm rise is image-derived; z=0 is the flange-front datum. No physical measurement or dimensional certainty is claimed.

The exact-head CI workflow was triggered, but the first run became stale when the profile semantics were corrected from an initially misnamed Ø65 base radius to the actual upper horn rim. The current branch head has a newer exact-head run queued/pending. Do not treat the earlier run as validation of the corrected source. Local FreeCAD GUI inspection and physical conformance remain unverified.


### Parameter semantics correction and exact-head regression repair

A source review caught that the first parameter naming pass had assigned the Ø65 cone base radius to the name `front_cone_rim_radius`. That was incorrect: the horn rim is the upper, central Ø41.5 interface (radius 20.75 mm); the external slope expands outward from that rim to the Ø65 base (radius 32.5 mm).

The current implementation corrects this:
- `front_cone_rim_radius = 20.75 mm`, provisional and constrained to `cover_id / 2`;
- `front_cone_base_station_z = 0 mm`, drawing/front-face datum;
- `front_cone_height = 7.5 mm`, image-derived estimate, so the upper rim station is calculated at z=-7.5 mm;
- cone base radius remains `cover_od / 2 = 32.5 mm`.

The first exact-head run on the intermediate naming state failed in the pure-Python suite: an undefined local `inner_radius` and a missing guard against cover-ID/rim divergence. Both were corrected; the motor screw-seat helper now rejects a rim radius inconsistent with the central interface. The test perturbations change the cover ID and rim radius together.

Latest source/test head at this update: `57e480c32f09a5f00ecccfedc4c684e37105c07b`. Its exact-head FreeCAD workflow has been queued; no pass is claimed yet. Earlier failed/intermediate runs are not validation of this corrected head.
