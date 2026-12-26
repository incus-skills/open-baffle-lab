# 2026-12-26 — Registered alpha phase-plug passage model

## Scope and working position

This increment implements the agreed analytical candidate layer for the FT17H phase plug. It does not select an alpha value, assert an optimal bullet meridian, change the FreeCAD bullet solid, or claim acoustic directivity/performance. The stock horn remains the existing tractrix approximation; the Geddes constant-directivity concept remains an investigative perturbation only.

PR #64 remains the active unmerged modular-assembly branch. Root PROJECT-STATE.md and PROGRESS.md remain untouched because this work is still on an unintegrated branch and the repository policy reserves shared progress updates for integration.

## Mathematical convention

The candidate meridian is:

\`\`\`
r_P(z) = r_PT * (1 - u**alpha)
u = (z - z_base) / (z_tip - z_base)
0 <= u <= 1
\`\`\`

Here z_base and z_tip are explicit independent axial positions relative to the horn-throat datum. Either global-Z direction is supported; the base-to-tip coordinate u always increases from zero to one.

The derivative with respect to u is -r_PT * alpha * u**(alpha-1). At the base it is singular for alpha<1, finite for alpha=1 and zero for alpha>1. At the tip it is always finite, -r_PT * alpha, for finite positive alpha. The earlier claim of a vertical tip tangent for alpha>1 is explicitly rejected.

A small numerical correction is also retained: at u=0.1 and alpha=0.5, the exact ratio is 1 - sqrt(0.1) = 0.683772... (approximately 0.684), not 0.682. Tests compare against the equation rather than rounded table values.

## Source changes

Updated docs/cad/drivers/fostex-ft17h/freecad/python/ft17h/acoustics/phase_plug_model.py:

- Added phase_plug_power_profile() for the alpha-family meridian, with explicit base/tip registration and support for either axial direction.
- Added tractrix_radius_at_throat_station(), a bounded numerical inverse of the existing circular tractrix. Z=0 is the throat and Z=depth is the mouth; no extrapolation is made beyond the defined stock-horn interval.
- Added registered_phase_plug_passage(). It samples the candidate against the registered stock tractrix and reports local horn radius, plug radius, radial clearance and ideal annular area station by station.
- Required candidate inputs are bullet_max_radius, bullet_alpha, bullet_base_axial_from_throat and bullet_tip_axial_from_throat. These are intentionally not defaulted or selected. The existing generic 4.2 mm bullet radius remains only a scaffold value when the legacy, unregistered summary path is used.
- Added optional first-order support-arm subtraction. The known topology defaults to three arms, but arm width and height must be supplied as cross-sectional dimensions in the plane normal to the acoustic axis before A_eff is calculated. Without them, effective area remains unresolved rather than silently treating blockage as zero.
- Added explicit arm-invalid axial zones. At stations in those zones, effective area is null and status is invalid_zone; the simple product-area model is not applied through carrier/ring intersections.
- Geometric checks reject invalid radius/exponent/registration, stations outside the horn interval, horn/plug intersection and support blockage consuming the annular passage.

The existing resolve_model() includes a registered passage result only when all three new alpha/registration keys are supplied alongside the existing radius. Existing callers that supply only legacy phase-plug parameters retain their prior behaviour.

Updated docs/cad/drivers/fostex-ft17h/freecad/tests/test_phase_plug_acoustic_model.py with equation-value, endpoint, reversed-Z, tractrix-inversion, station coupling, arm subtraction/invalid-zone, unresolved-arm and geometric-rejection tests. Existing tractrix, diaphragm and generic passage tests are retained.

The assembly orchestrator already passes the phase-plug parameter mapping to resolve_model(); no duplicate parameter ownership or assembly placement changes were required. No FreeCAD builder, macro, BRep or physical component geometry was changed.

## Evidence and interpretation boundaries

- Horn throat/mouth diameters remain preliminary/raster-derived inputs from front_case.py; tractrix remains a provisional stock-horn approximation.
- The 4.2 mm bullet radius remains a generic scaffold input, not a measured dimension.
- Alpha and axial registration are candidate parameters, not chosen values.
- Arm count three is topology-supported; arm cross-section dimensions and detailed intersections remain unresolved unless supplied explicitly.
- The arm subtraction is a first-order area correction only. The invalid-zone mechanism marks regions where it is not valid.
- A_annular(z) and A_eff(z) are geometric descriptors, not acoustic impedance, phase, amplitude, wavefront or directivity predictions.
- No candidate sweep or acoustic evaluation was run, and no low-alpha/wide-beam or high-alpha/narrow-beam relationship is encoded as a model rule.
- The photographs remain qualitative physical plausibility evidence, not the source of the meridian dimensions.

## Validation state

The source and test files were committed through GitHub Contents API:
- model commit: af1dd9fde8235af0e67e087b065f96b31992c5e8
- test commit: b873bab8043608a3a925b6b13e6e825664543a79
- exact-alpha test correction: ac1d04af0d5a856053efa5d052b2e3e9a5bcb71d
- replaceable station-radius callback exposed through resolve_model(): e466fa6205b6663caf987ad9475850eb12ba2a6d

The GitHub workflow-run lookup for the test commit returned no push-triggered runs. The tests have therefore been authored but not executed in this session. No local checkout/runtime was available for Python test execution. No FreeCAD or Neko MCP runtime was available for interactive inspection. The existing December 25 optional diaphragm-spline BRep failure and unvalidated diagnostic commit remain separate and unresolved; this analytical increment does not repair or validate them.

The repository-mandated Skillselion skill skill:github/awesome-copilot#freecad-scripts was loaded and its references/geometry-and-shapes.md and references/scripting-fundamentals.md were consulted. This increment changes a pure-Python analytical model, not FreeCAD API geometry.

## Next bounded action

Run python -m unittest discover -s docs/cad/drivers/fostex-ft17h/freecad/tests -p 'test_phase_plug_acoustic_model.py' in the repository environment and inspect failures. Then run the pinned Debian Testing / FreeCAD 1.1.3+dfsg-3 workflow on the resulting exact head, separately checking whether the existing diaphragm-spline BRep diagnostic now reports actionable topology information. Do not change the production bullet geometry or select alpha until candidate sweeps and a defined acoustic evaluation are available.


## Follow-up CI result — PR validation run 51871318215

The user supplied the completed PR workflow job:
https://github.com/incus-skills/open-baffle-lab/actions/runs/51871318215/job/160368978390

Environment was confirmed as Debian Testing with FreeCAD 1.1.3+dfsg-3 and Python 3.14.11. The pure-Python suite reported 98 passed, 1 failed and 6 subtests passed. The sole failure was an outdated assertion in test_assembly_architecture.py: it expected phase_plug.DEFAULT_PARAMETERS["bullet_length"]["status"] == "preliminary", while the authoritative builder record now labels the derived, unsupported 7 mm construction envelope "scaffold_only". This is a test expectation drift, not a phase-plug model failure. The new alpha meridian, registered tractrix passage and arm-zone tests were among the passing tests.

All subsequent FreeCAD BRep/assembly steps were skipped by the workflow's fail-fast dependency. Consequently this run provides no BRep or full assembly validation.

Corrected the test expectation to "scaffold_only" in commit 58d575a073af37520b5862f9112b0353f4404861. The builder metadata was not weakened or relabelled: "scaffold_only" is the appropriate provenance status for a derived envelope of unsupported geometry. Validation of the correction is pending a fresh workflow run on the exact new head.

