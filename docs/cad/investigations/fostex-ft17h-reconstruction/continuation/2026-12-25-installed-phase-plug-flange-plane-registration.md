# 2026-12-25 — Installed phase-plug silhouette: flange-plane registration

## Working position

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

## Exact-head CI and artifact re-check

The current PR branch is `investigation/ft17h-modular-assembly`, PR #64, at documentation head `87243d5a0514fa6840151f34600cfb9983091281`. The executable geometry/test head remains `893ebe14aa8a1bbbff671d55cff26252193ad862`; the later commits in this range are continuation/index documentation.

The exact current PR-head Debian Testing / FreeCAD `1.1.3+dfsg-3` run [#50092953711](https://github.com/incus-skills/open-baffle-lab/actions/runs/50092953711) completed successfully. All 15 job steps passed; the optional Devuan-only installation step was skipped as designed.

Downloaded and inspected artifact [#17133504180](https://github.com/incus-skills/open-baffle-lab/actions/runs/50092953711/artifacts/17133504180), `freecad-1.1.3-motor-validation`:

- ZIP SHA-256: `72f4f22c80e8e3dd15c7b13b06d26866140917b33b5178c1f205593b8af95f88`.
- Contains six FCStd documents and five JSON reports, plus the Debian image manifest and OpenCascade library inventory.
- The driver report records 26 assembly objects, 23 solid-bearing objects and 20 exploded presentation moves; detail switching, restore and save/reopen pass.
- The validated physical order is `horn -> phase_plug_ring -> cardboard_dome_voice_coil_carrier -> dome -> voice_coil -> motor_face`. The rear-support-to-dome-apex and ring-to-dome clearances are each 0.5 mm in the generated assembly; these remain provisional construction relationships, not physical measurements.
- The unified phase-plug BRep is one valid solid; its three radial supports remain three separate source solids. The horn/phase-plug report confirms BRep validity and save/reopen.
- The three candidate motor screws have rear-facing heads at local Z [1.2, 3.0] mm and shanks extending forward (-Z) over [-6.8, 1.2] mm. Their registered XY centres are unchanged and remain image-derived preliminary.
- The drawing-governed horn-mouth-to-rear-case distance is 49.5 mm; calculated horn projection beyond the cover rear reference is 0.1 mm.
- The five unresolved interface classes remain: rear magnetic circuit/backplate; exact terminal construction and lead routing; hidden motor-fastener identity/thread/substrate engagement; flange counterbore head clearance/fastener identity; and physical front acoustic clamp-stack seating/clearance.

This is headless CAD construction and persistence evidence only. It does not establish local GUI appearance, physical fit, manufacturing dimensions, magnetic/electrical behaviour or acoustic performance.


## Additional oblique source view

A second physical-looking oblique view, `fostex_ft17h_angled-left_1.png`, was also inspected from the user's Library:

- 1200 × 1200 px PNG, 2,932,860 bytes.
- SHA-256: `7ab22b808881f6bd4c7e49455eb0b4bd88155d63a40544f4b8d94c6a21022602`.
- Four flange fixing heads and the recessed bullet are visible. The bullet is more side-projected than in `ldsound.ru-9_002.jpg`; its visible silhouette qualitatively supports a central nose transitioning into a broader convex/barrel region.
- This is a useful second *qualitative projection*, but it does not supply camera intrinsics, camera pose, a measured depth offset, or confirmed cross-view 3D correspondences. The flange-plane registration can be repeated independently for its four mounting landmarks, but that still maps the recessed bullet only to a flange-plane-equivalent projection.
- It therefore does not support stereo triangulation or a calibrated meridian. The two photographs may also be separate captures/units; no same-unit identity or camera calibration is established.

This view strengthens the qualitative profile evidence but does not justify changing the 3.0 mm / 4.0 mm / 4.2 mm construction scaffold. It remains separate from the CAD presentation screenshot `fostex_ft17h_angled-left_1.jpg`.

## Next bounded action

Do not change the phase-plug meridian from this registration. The next useful analysis is to determine whether any existing source view supplies independent camera/depth information for the installed bullet, or whether a new near-side-on physical photograph/measurement is required. Preserve the flange-plane homography as a view-registration aid only. If no independent depth cue exists, leave the bullet profile scaffold unchanged and prepare a targeted non-invasive measurement request rather than fitting a 3D profile to the 2D projection.
