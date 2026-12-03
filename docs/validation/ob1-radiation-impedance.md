# OB-1 generalised radiation impedance — first numerical extraction

_Status: initial two-frequency extraction and calibration record, 2026-12-03. Numerical smoke evidence only; not a validated finite-plate impedance model or physical-driver prediction._

## Purpose and boundary

This record documents the first application of boundary-pressure integration to the OB-1 rigid finite-plate / area-equivalent flush-piston model. It connects the prescribed-velocity BEM projection to a generalised translational force and impedance, then carries that impedance into an explicitly labelled catalogue-LEM diagnostic.

The work follows the correspondence approach in [measurement and characterisation methodology](../design/measurement-and-characterisation-methodology.md): declare the numerical projection, preserve its geometry and solver conditions, retain the computed observations, and keep subsequent interpretation open to revision.

The model remains an idealised rigid plate with a uniform-velocity area-equivalent piston. It does not represent the physical Alpha-15A cone/surround, a completed loudspeaker, room/floor loading, slot/cavity loading, nonlinear behaviour or measured project-driver parameters.

## Generalised force and impedance

For a rigid diaphragm translating with velocity Vq along the global +z axis, the normal velocity on the two exterior faces is

\[
u_n(\mathbf{x})=V_q\,\phi(\mathbf{x}),\qquad
\phi(\mathbf{x})=\mathbf{n}(\mathbf{x})\cdot\hat{\mathbf z}=n_z.
\]

The generalised source force and radiation impedance are defined as

\[
F_q(\omega)=\int_{S_\mathrm{front}\cup S_\mathrm{rear}}
p(\mathbf{x},\omega)n_z\,dS,
\qquad
Z_{\mathrm{rad},q}(\omega)=\frac{F_q(\omega)}{V_q}.
\]

The pressure field used in the integral is the sum of the two independently solved BEM source contributions. The front and rear face normals have opposite signs, while both faces belong to one diaphragm moving in the same global +z direction.

The implementation evaluates the Bempp P1 boundary pressure at each planar triangle centroid. For a linear P1 field on a planar triangle, centroid evaluation multiplied by triangle area integrates that field exactly over that triangle. It checks the triangle winding against the imported Bempp normals before integrating. This quadrature statement does not remove curved-boundary approximation, mesh-resolution or BEM solution error.

Convention used in the calibration and OB-1 runs:

- Time dependence: exp(+jωt).
- Outgoing wave: exp(-jkr).
- Positive diaphragm velocity: global +z.
- Generalised source force: integral p n_z dS.
- Passive sign check: positive real radiation impedance.

The passive sign is checked first against the analytical pulsating-sphere impedance, using a different motion shape (phi=1, uniform outward radial velocity). The sphere validates the pressure integration's sign and units; it does not validate finite-plate geometry or the piston motion shape.

## Pulsating-sphere calibration

For a sphere of radius a, uniform outward velocity v, density rho, sound speed c, and k=omega/c, the analytical impedance is

\[
Z_{\mathrm{rad,sphere}}
=\frac{4\pi a^3j\omega\rho}{1+jka}.
\]

The calibration used a=0.05 m, rho=1.22 kg/m3, c=343 m/s, unit outward velocity, a target mesh size of 8.333 mm, and GMRES tolerance 1e-5.

| Frequency | Numerical Zrad (N·s/m) | Analytical Zrad (N·s/m) | Relative complex error |
|---:|---:|---:|---:|
| 200 Hz | 0.422309 + j2.312904 | 0.426817 + j2.329998 | 0.7463% |
| 400 Hz | 1.540173 + j4.217602 | 1.555738 + j4.246397 | 0.7238% |
| 800 Hz | 4.553448 + j6.234518 | 4.592513 + j6.267648 | 0.6592% |
| 1200 Hz | 7.140505 + j6.517702 | 7.192417 + j6.543919 | 0.5981% |

All four GMRES solves reported convergence (info=0, 11 iterations each). The faceted mesh contained 1,142 triangles. Its integrated surface area was 0.03124628 m2, compared with the analytical sphere area 0.03141593 m2, about 0.54% lower.

The maximum complex error was 0.7463% at 200 Hz. This is one mesh and one solver tolerance. The geometry and BEM solution contributions have not been separated; no asymptotic convergence or formal error bound is claimed.

## OB-1 first extraction

The OB-1 run used the existing reference fixture:

| Item | Value | Status |
|---|---:|---|
| Baffle width | 508 mm | Reference geometry fixture |
| Baffle height | 965.2 mm | Reference geometry fixture |
| Plate thickness | 18 mm | Trial fixture value, not a construction choice |
| Diaphragm centre | (254, 254) mm | Existing fixture coordinate |
| Mesh target | 25 mm | Numerical fixture |
| Mesh triangles | 4,368 | Generated mesh |
| Integrated physical groups | 3 and 4 | Front and rear diaphragm faces |
| Integrated triangles | 696 | Imported mesh |
| Integrated area, both faces | 0.17056214 m2 | Faceted mesh area |
| Medium | rho=1.22 kg/m3, c=343 m/s | Existing solver fixture |
| Prescribed velocity | 1 m/s in global +z | Unit-velocity source |

The integrated two-face area is about 0.41% below 2Sd for the catalogue Sd=856.3 cm2. The maximum geometric/Bempp normal-vector residual was zero for the selected triangles; the normal projection ranged from -1 to +1, as expected for the opposed faces. Its area-weighted mean was approximately zero because the two faces contribute opposite normal projections.

| Frequency | Zrad,q (N·s/m) | GMRES source solves |
|---:|---:|---|
| 200 Hz | 4.363872 + j35.622428 | Both converged; 24 iterations each |
| 250 Hz | 12.014520 + j46.739155 | Both converged; 23 iterations each |

The real part was positive at both sampled frequencies. The four source solves reported info=0; final callback residuals ranged from approximately 7.60e-6 to 8.32e-6 at the requested 1e-5 tolerance.

These values are the first extracted OB-1 generalised impedance observations, not yet a defensible accuracy claim. They are based on one mesh, one tolerance and two frequencies. The existing OB-1 complex-pressure mesh/tolerance studies concern a different quantity of interest; their numerical variation cannot simply be transferred to this integrated force/impedance. Impedance-specific sensitivity remains to be measured.

## Catalogue LEM comparison: retained baseline and uncorrected diagnostic

The scalar LEM comparison used the catalogue Alpha-15A values recorded in [the source-model note](../design/alpha-15a-source-model.md):

- Re=5.88 ohm, Le=0.84 mH;
- Mms=59 g, Cms=0.25 mm/N;
- Qms=7.23, giving derived Rms=2.124798 N·s/m;
- Bl=7.70 Tm, Sd=856.3 cm2, Xmax=3.80 mm;
- U=1 V as a transfer-function normalisation, not a recommended operating voltage.

With Ze=Re+jωLe and Zms=Rms+jωMms+1/(jωCms), the free-air baseline is

\[
V_\mathrm{free}=\frac{Bl\,U}{Z_eZ_{ms}+(Bl)^2}.
\]

A second scalar projection was evaluated by direct addition of the raw OB-1 impedance:

\[
V_\mathrm{direct-add}=
\frac{Bl\,U}{Z_e(Z_{ms}+Z_{\mathrm{rad},q})+(Bl)^2}.
\]

**This direct-addition result is an uncorrected diagnostic only.** Eminence states that catalogue Mms includes air load. The reference radiation-impedance convention represented by that catalogue value has not been established, so adding the full raw OB-1 impedance may double-count some air loading. No reactive-only correction or other reference subtraction has been adopted. Preserve the free-air LEM as the baseline and do not interpret the direct-addition projection as a physically reconciled Alpha-15A prediction.

| Frequency | Free-air |V| | Direct-add |V| | Free-air displacement | Direct-add displacement | Free-air Xmax ratio | Direct-add Xmax ratio |
|---:|---:|---:|---:|---:|---:|---:|
| 200 Hz | 0.01836 m/s | 0.01215 m/s | 14.607 µm | 9.669 µm | 0.003844 | 0.002544 |
| 250 Hz | 0.01440 m/s | 0.009341 m/s | 9.165 µm | 5.947 µm | 0.002412 | 0.001565 |

At the 1 m on-axis observation point, the corresponding free-air and direct-addition complex pressure samples were:

| Frequency | Free-air pressure | Direct-addition pressure |
|---:|---:|---:|
| 200 Hz | -0.34903 - j0.17562 Pa | -0.23290 - j0.11246 Pa |
| 250 Hz | -0.37479 + j0.33016 Pa | -0.25194 + j0.20383 Pa |

At these two samples, the uncorrected direct-addition projection reduces the velocity, displacement and pressure magnitudes by about 33.8% at 200 Hz and 35.1% at 250 Hz. That difference demonstrates that the added impedance is not numerically negligible in this scalar formulation; it does not establish the size of the physical driver's true radiation-loading correction because the air-load reference convention is unresolved.

The pressure field is the unit-velocity BEM field scaled by the corresponding scalar velocity. It is not an additional BEM solve, nor does it represent a measured loudspeaker response.

## Execution and retained evidence

The successful PR #43 smoke workflow (run 47101929365) retained:

- the exact sphere mesh, analytical/numerical impedance table, surface-area check and GMRES diagnostics;
- the OB-1 mesh, geometry audit, generalised impedance, integration diagnostics, LEM baseline and uncorrected diagnostic;
- the complex pressure field at the existing 1 m, five-angle front/rear observation pairs;
- the independent geometry pressure smoke comparison.

The routine pull-request workflow uses the two-frequency 200/250 Hz OB-1 extraction as an implementation smoke test. The opt-in 41-point logarithmic 50–500 Hz characterisation was subsequently run in [workflow run 47120648681](https://github.com/incus-skills/open-baffle-lab/actions/runs/47120648681), using the 25 mm fixture mesh and GMRES tolerance 1e-5. All 82 source solves converged (21–33 iterations); the largest final callback residual was 9.9548e-6. The real part of the extracted impedance was positive at all 41 frequencies.

The derived effective reactive mass, Im(Zrad,q)/omega, increased from 23.3808 g at 50 Hz to a sampled maximum of 29.7593 g at 250.5936 Hz, then decreased to 13.9714 g at 500 Hz. The radiation resistance increased from 0.01035 to 65.71995 N·s/m across the same interval. These are observations of the present idealised fixture, not a constant added-mass parameter or an accuracy claim. The 50 Hz lower endpoint does not establish a low-frequency asymptote.

The full-sweep artifact retains the 41 complex impedance results, solver diagnostics, mesh and associated scalar LEM/pressure diagnostics. Catalogue Mms air-load convention remains unresolved; direct-addition coupling remains an uncorrected diagnostic.

An opt-in impedance-specific sensitivity study is now being added to the workflow. It compares 25, 20 and 16 mm target meshes at 50, 250.5936168 and 500 Hz, then compares GMRES tolerances 1e-5 and 1e-6 on the 25 mm mesh. The baseline is rerun within the same sensitivity job so every comparison shares one run's environment and inputs. This is 4 cases × 3 frequencies × 2 source solves = 24 source solves. It reports complex impedance differences, real/imaginary changes and the derived effective-mass changes without an adopted acceptance threshold. No mesh/tolerance sensitivity result is claimed until that opt-in run completes.

## Full 50–500 Hz characterisation

The 41-point logarithmic sweep used the same 25 mm reference mesh, 18 mm trial fixture thickness, prescribed global +Z diaphragm translation, medium (rho=1.22 kg/m3, c=343 m/s), ElectroAcouPy 2025.7.1 / Bempp-cl 0.4.2 environment and GMRES tolerance 1e-5 as the two-frequency extraction.

Selected observations from the sweep:

| Frequency | Re(Zrad,q) (N·s/m) | Im(Zrad,q) (N·s/m) | Im(Zrad,q)/omega (g) |
|---:|---:|---:|---:|
| 50.0000 Hz | 0.010348 | 7.345282 | 23.3808 |
| 99.7631 Hz | 0.184879 | 15.288614 | 24.3904 |
| 199.0536 Hz | 4.267350 | 35.403609 | 28.3072 |
| 250.5936 Hz | 12.134887 | 46.856798 | 29.7593 |
| 297.8311 Hz | 23.047761 | 54.211934 | 28.9698 |
| 397.1641 Hz | 49.452885 | 57.908597 | 23.2056 |
| 500.0000 Hz | 65.719951 | 43.892527 | 13.9714 |

The effective reactive mass is plainly frequency-dependent over this interval. Its sampled maximum occurs at 250.5936 Hz; the endpoints do not demonstrate an asymptotic low- or high-frequency mass. Radiation resistance is a separate real component and must not be folded into an added-mass interpretation.

The full-sweep artifact is associated with [workflow run 47120648681](https://github.com/incus-skills/open-baffle-lab/actions/runs/47120648681), commit `85997790203ffba26a1470d1f1efb7749ee62014`. It contains the exact mesh, 41-point complex results, scalar LEM/pressure projections and convergence diagnostics. All 82 source solves converged; iteration counts ranged from 21 to 33 and the largest final callback residual was 9.9548e-6. One mesh and one tolerance do not separate geometry and solver effects.

## Current interpretation and next observations

The integration and sign convention have passed the analytical sphere check at the tested mesh/tolerance. The full OB-1 sweep now provides a frequency-dependent complex-impedance observation across 50–500 Hz, while its one-mesh/one-tolerance basis leaves the numerical sensitivity of the integrated quantity unresolved.

The next evidence should be selected to answer the remaining questions rather than automatically multiplying sweeps:

1. Run the opt-in impedance-specific mesh/tolerance comparison on the three representative frequencies, then inspect whether the observed frequency-dependent features survive those numerical perturbations.
2. Determine whether a defensible reference impedance convention can be established for the catalogue Mms. Until then, keep raw Zrad,q as an acoustic observation and direct-addition coupling as an explicitly uncorrected diagnostic.
3. If physical-driver predictions are required, use the measurement methodology to obtain unit-specific impedance/T/S evidence and characterise the acoustic measurement chain.
4. Reorient after those observations; no larger sweep matrix is implied in advance.

No physical measurement, absolute finite-plate accuracy claim, design selection, crossover decision or amplifier operating point follows from this checkpoint.
