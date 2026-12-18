# 2026-12-18 — FT17H integral conical front transition

## Observation and source registration

The Library photograph `fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg` was re-inspected in response to the operator's identification of the exposed conical section. The corresponding disassembly photograph `fostex_ft17h-ldsound.ru-4.jpg` confirms the distinction: the central dark conical transition remains with the main front assembly when the bright annular aluminium cover is removed; the loose bright ring is the separate cover. The conical surface surrounds the central horn opening and carries/locates the three internal fixing positions. It is not the removable aluminium cover and should not be represented as an independent exploded component.

The dimensioned Library drawing `fostex_FT17H.png` supplies the lateral elevation needed to interpret the face-on photograph. It shows a raised conical annulus from the Ø65 mm base shoulder to the central land. The central land is approximately Ø41.5 mm by raster correspondence with the established cover-ID mating interface; that interface remains provisional, not a separately labelled callout.

## Height estimate and evidence status

The lateral elevation's base-to-top axial rise is approximately 47 px. The independently calibrated vertical scale is 6.2266 px/mm (from the drawing's 49.5 and 38.5 mm dimensions), giving:

`47 / 6.2266 = 7.55 mm`

The model uses **7.5 mm** as an `image_derived_estimate`, not as a drawing-stated or physically measured dimension. Line thickness, raster edge selection and the exact correspondence of the upper land remain sources of uncertainty. The exposed photograph establishes the presence and annular conical character of the feature; it does not by itself establish its section or axial height.

## Parametric implementation

On branch `investigation/ft17h-modular-assembly`, the original flange plate/shoulder meridian is preserved. A second, additive `PartDesign::Revolution` is now built inside the same `MountingFlange` Body from a closed annular-frustum profile:

- central interface radius: 20.75 mm (Ø41.5; provisional mating interface);
- cone base radius: 32.5 mm (Ø65; drawing-defined);
- axial rise: 7.5 mm (image-derived estimate);
- the frustum's rear annular cap overlaps the existing flange plate through its 3.0 mm provisional thickness, so the additive feature must fuse into one valid solid before the mounting-hole features are built.

The conical transition is therefore structural material, not merely a conical shell or an unjoined surface. The horn remains its own builder/body; at the current reference placements, its outer mouth cylinder intersects the cone's central wall over a short axial interval while leaving the Ø40 acoustic passage open. This is a geometric interface relationship, not a claim that the two separate CAD Bodies have been boolean-fused into one component. The horn builder and its tractrix inner passage, 0.8 mm normal-offset wall, sharp mouth edge and flat annular land were not changed. The aluminium cover remains its own removable Body with its existing two-bevel profile and provisional 0.5 mm wall; exploded-view component identities and offsets were not changed.

The cone is therefore a provisional structural reconstruction of the exposed annular front section. Its 7.5 mm rise and the exact physical bond/contact condition remain open to later measurement. No claim of manufactured fit or physical validation is made.

## Tests and validation

- Added pure-Python profile regression tests that separately verify the unchanged flange/shoulder meridian and the new solid annular-frustum profile, including parameter override and rejection of non-positive cone height.
- The FreeCAD builder creates an additive PartDesign Revolution inside the flange Body and stops if its result is not one valid solid. The existing headless assembly workflow then rebuilds the actual flange BRep and runs assembly/persistence checks.
- Initial runs on intermediate commits were cancelled as source and test corrections landed. Exact-head Debian Testing / FreeCAD 1.1.3 run #949 is in progress on code/test head `7df579dde54d884db937763055072decb09111b1` (workflow run ID `50273576847`). Its result must be checked before claiming CAD/BRep validation.
- No local FreeCAD GUI/Neko RPC inspection or physical measurement was available. PR #64 remains open/draft and unmerged.

## Source and provenance

- Direct visual observation: `fostex_ft17h-front-case-horn_exposed-mounting-screws.jpg`; corroborating disassembly view `fostex_ft17h-ldsound.ru-4.jpg`.
- Drawing-defined: Ø65 mm cone-base shoulder and Ø87 mm flange OD.
- Provisional interface: Ø41.5 mm central land, carried from the current cover-ID mating interface.
- Image-derived estimate: 7.5 mm cone height from the calibrated lateral elevation.
- Unresolved: exact manufactured cone section, top-land correspondence, bond/contact details and physical dimensions.

The Skillselion `freecad-scripts` skill (`skill:github/awesome-copilot#freecad-scripts`) was consulted for the native FreeCAD scripting conventions used in this increment. It does not replace the repository's own component ownership and evidence rules.
