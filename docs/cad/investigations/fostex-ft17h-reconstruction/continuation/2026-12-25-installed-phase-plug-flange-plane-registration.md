# 2026-12-25 — Installed phase-plug silhouette: flange-plane registration

## Working position

PR #64 remains open/draft on `investigation/ft17h-modular-assembly`, based on PR #62's branch head `69ad23aed6772bbaabffb81e9206dbe8330ce9eb`. The current PR head is documentation commit `8152b784f7cc40421bd69bc1fd939bbe91bdef55`; the diagnostic-only source change is commit `67065579d5b2b8ab14cdfaac9765c033334bb03b`. No merge or rebase has been performed.

This continuation resumes the 2026-12-20 image-space trace of the installed FT17H phase-plug bullet in Library image `fostex_ft17h-ldsound.ru-9_002.jpg`. It adds a first projective registration of the flange plane. It does not derive or promote a physical bullet meridian.

The source image remains in the user's Library, not Git:

- Native image: 500 × 440 px, JPEG, 29,072 bytes.
- SHA-256: `27cb88e6abe65388e6aa6e332c985fced5be2ca866fdbd1555f36baf8a0ecd85`.
- Pixel origin: top-left; +u right, +v down.
- The image shows four flange mounting recesses, the horn opening and the exposed central bullet. The lower bullet contour approaches the near horn rim and is occluded.

The isolated phase-plug image `fostex_ft17h-phase-plug.jpg` shows the three-support / annular-carrier topology from the rear, not an axial bullet section. The other inspected images `fostex_ft17h-ldsound.ru-7_002.jpg` and `-8_002.jpg` show diaphragm/dome surfaces, not an additional calibrated bullet view. The CAD screenshot `fostex_ft17h_angled-left_1.jpg` is a model presentation, not physical source evidence.

## Flange-plane landmark registration

The four flange-hole centres were manually refined from the native image. They remain approximate picks with about ±3–4 px uncertainty; they are not sub-pixel edge-fit results.

| Landmark | Image pixel (u, v) | Assigned flange-plane point (x, y), mm |
|---|---:|---:|
| H1 upper-left | (108, 72) | (-26.8701, +26.8701) |
| H2 upper-right | (385, 73) | (+26.8701, +26.8701) |
| H3 lower-left | (94, 269) | (-26.8701, -26.8701) |
| H4 lower-right | (407, 268) | (+26.8701, -26.8701) |

The target coordinates are the four diagonal hole centres on the drawing-defined Ø76 mm pitch circle: (76/(2\sqrt{2}) = 26.8701\) mm. This defines an arbitrary but explicit local image frame with +X right and +Y up. It uses the known four-hole geometry, not an inferred screw pattern.

A four-point projective homography maps the image pixels to the flange plane. The matrix below is for homogeneous image coordinates `[u, v, 1]`; divide the first two transformed coordinates by the third:

```text
H =
[  0.201904915  -0.004310644  -49.5914885 ]
[  0.000126327  -0.303890077   49.9625663 ]
[ -0.000038625   0.000691679    1.0000000 ]
```

The four selected points determine this homography exactly. Their zero fitting residual is therefore by construction and is not independent validation of the camera model. The flange outer circle was not used as a second fitted constraint, and lens distortion/camera intrinsics were not estimated.

## Projected bullet trace in flange-plane-equivalent coordinates

The manually traced image points from the 2026-12-20 record were transformed through the flange-plane homography. Values below are *equivalent coordinates on the flange plane*, not the bullet's physical coordinates.

| Trace | Image pixels (u, v) | Flange-plane-equivalent (x, y), mm |
|---|---:|---:|
| Tip | (249, 164) | (-0.02, +0.14) |
| Left 1 | (244, 166) | (-0.94, -0.41) |
| Left 2 | (235, 173) | (-2.60, -2.32) |
| Left 3 | (226, 184) | (-4.25, -5.30) |
| Left 4 | (218, 196) | (-5.70, -8.49) |
| Left 5 | (211, 207) | (-6.94, -11.38) |
| Right 1 | (256, 168) | (+1.24, -0.96) |
| Right 2 | (265, 181) | (+2.81, -4.49) |
| Right 3 | (274, 195) | (+4.35, -8.24) |
| Right 4 | (283, 207) | (+5.88, -11.40) |

The transformed tip lies close to the nominal flange centre, consistent with the qualitative impression that the bullet is centred in the horn opening. The two traced flanks reach a partially occluded lower boundary; the complete bullet base and rear barrel termination are not visible.

A reproducible sensitivity check perturbed each of the four picked hole centres independently with 3 px Gaussian noise (10,000 draws; NumPy seed 20261225). The resulting standard deviation in transformed points near the bullet was approximately 0.5 mm. The manual contour picks carry an additional approximate ±3–5 px uncertainty, equivalent locally to roughly 0.5–1.4 mm in the flange-plane mapping. These are sensitivity estimates under the stated perturbation, not confidence intervals or a calibrated uncertainty model.

## Interpretation boundary

The phase plug is recessed behind the flange plane. A homography rectifies points *on the flange plane*; it does not rectify the recessed bullet. Under perspective projection, the bullet's apparent scale differs from the flange-plane scale by an unknown factor that depends on camera distance and bullet depth. The flanks also occupy a different depth and orientation from the flange landmarks. Consequently:

- The transformed trace is useful for comparing the projected outline and centre alignment in a common display frame.
- It is not a metric reconstruction of the bullet's axial meridian, maximum radius, length, tip curvature or barrel length.
- The lower base contour remains occluded; do not extrapolate it from the visible flanks.
- No stock profile law is established by this image.

The existing `phase_plug.py` construction remains an explicitly unsupported scaffold: 3.0 mm tip transition, 4.0 mm cylindrical barrel, 7.0 mm total length and 4.2 mm maximum radius. The 90° (+Y / 12-o'clock) support datum and three-support / annular-carrier topology remain unchanged. No CAD geometry, parameter or test was changed by this image analysis.

The stock horn retains its current tractrix approximation as the nearest present mathematical approximation to the undimensioned internal passage. The Geddes constant-directivity waveguide concept remains an investigative perturbation, not a replacement for the stock horn. No acoustic phase, wavefront or performance conclusion follows from this projective registration.

## Validation state and BRep failure diagnosis

The December 17 successful run is a historical baseline, not validation of the later December 18–20 source changes:

- Debian Testing / FreeCAD `1.1.3+dfsg-3` run [#50092953711](https://github.com/incus-skills/open-baffle-lab/actions/runs/50092953711) passed all 15 job steps on the older documentation head `87243d5a0514fa6840151f34600cfb9983091281`; its executable geometry/test head was `893ebe14aa8a1bbbff671d55cff26252193ad862`.
- Artifact [#17133504180](https://github.com/incus-skills/open-baffle-lab/actions/runs/50092953711/artifacts/17133504180) was downloaded and inspected (ZIP SHA-256 `72f4f22c80e8e3dd15c7b13b06d26866140917b33b5178c1f205593b8af95f88`). It contains six FCStd documents and five JSON reports. It validates the earlier rear-entry screw/stack arrangement, unified phase-plug BRep and save/reopen; it does not validate the later diaphragm spline option or subsequent angular/profile changes.
- The 2026-12-19 acoustic-model continuation identifies executable head `94845001509281108d6468e53d0d3fd59b185566` and exact-head run [#50517613769](https://github.com/incus-skills/open-baffle-lab/actions/runs/50517613769). That run completed with **failure**, not success. The pure-Python suite passed (**90 passed, 6 subtests passed**); the pinned Debian Testing / FreeCAD 1.1.3+dfsg-3 step `headless_voice_coil_meridian_smoke.py` failed with `Dome meridian section did not form a valid face`. Subsequent motor, cover, horn/phase-plug and full-assembly stages were skipped.
- The run log confirms the spline edge sorting produced one chain and `section_wire.isClosed()` passed. Failure occurs at the subsequent `Part.Face(section_wire)` validity check. The uploaded artifact [#17320704654](https://github.com/incus-skills/open-baffle-lab/actions/runs/50517613769/artifacts/17320704654) contains only the CI image manifest and OCCT library inventory; no FCStd or validation JSON was produced. ZIP SHA-256: `a791cb67b3d6e40aff27235828734c009f669b1d920410de4f7fc42e98cf8faa`.

The current `voice_coil.py` spline branch independently interpolates outer and inner B-spline meridians from the normalized station table. Both meet at the same axis apex and are joined at the skirt by a radial line. A degenerate/tangential apex closure is a plausible cause of the invalid face, but the logs do not yet establish that diagnosis; do not change apex thickness or profile stations on that assumption. The spherical-cap model remains the default. The failing CI smoke explicitly selects the optional `meridian_spline` path.

### Diagnostic instrumentation added

Commit `67065579d5b2b8ab14cdfaac9765c033334bb03b` adds diagnostics to the invalid-face exception in `components/voice_coil.py`: wire validity/closure, edge and vertex counts, edge validity/length/endpoints/bounds, and face area where available. This is diagnostic-only; it does not change geometry, parameters, profile stations or test assertions.

No workflow run was returned for this GitHub-app-created diagnostic commit. Do not treat it as validated; the exact branch head needs a fresh CI execution from a normal push or an explicit Actions rerun/dispatch that checks out the diagnostic commit. Re-running the old #505176 job would only re-execute its original SHA and would not test this instrumentation.

The mandatory Skillselion skill `skill:github/awesome-copilot#freecad-scripts` and its geometry/shapes, scripting-fundamentals and parametric-objects references were loaded and consulted before this source diagnostic edit. No local FreeCAD runtime or Neko MCP is available in this session, so no local GUI/FCStd inspection is claimed.

## Additional oblique source view

A second physical-looking oblique view, `fostex_ft17h_angled-left_1.png`, was also inspected from the user's Library:

- 1200 × 1200 px PNG, 2,932,860 bytes.
- SHA-256: `7ab22b808881f6bd4c7e49455eb0b4bd88155d63a40544f4b8d94c6a21022602`.
- Four flange fixing heads and the recessed bullet are visible. The bullet is more side-projected than in `ldsound.ru-9_002.jpg`; its visible silhouette qualitatively supports a central nose transitioning into a broader convex/barrel region.
- This is a useful second *qualitative projection*, but it does not supply camera intrinsics, camera pose, a measured depth offset, or confirmed cross-view 3D correspondences. The flange-plane registration can be repeated independently for its four mounting landmarks, but that still maps the recessed bullet only to a flange-plane-equivalent projection.
- It therefore does not support stereo triangulation or a calibrated meridian. The two photographs may also be separate captures/units; no same-unit identity or camera calibration is established.

This view strengthens the qualitative profile evidence but does not justify changing the 3.0 mm / 4.0 mm / 4.2 mm construction scaffold. It remains separate from the CAD presentation screenshot `fostex_ft17h_angled-left_1.jpg`.

## Next bounded action

Do not change the phase-plug meridian from this registration. The immediate next action is to run the exact branch head containing diagnostic commit `67065579d5b2b8ab14cdfaac9765c033334bb03b` through pinned FreeCAD CI and inspect the new topology diagnostics; do not rerun the old #505176 SHA as a substitute. Once the optional spline-face failure is understood and corrected without weakening assertions, resume the phase-plug image analysis. For the bullet itself, the second oblique view is qualitative only: request a near-side-on view or physical measurement before deriving a metric meridian, and keep the current bullet scaffold unchanged.
