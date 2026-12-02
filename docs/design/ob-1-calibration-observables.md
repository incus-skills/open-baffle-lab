# OB-1 calibration observables: pressure response and reflection symmetry

_Status: analytical working note, 2026-12-02. This records the current interpretation and proposed calibration observables; it does not establish numerical acceptance criteria or a validated acoustic model._

## Why the front/rear ratio is not the geometry discriminator

The current OB-1 fixture is a rigid finite rectangular plate of uniform thickness with an idealised flush circular piston represented on both faces. The two face source groups receive the same prescribed global diaphragm velocity vector (+Z). The geometry, source motion and free-field boundary-value problem are reflection-symmetric about the plate's thickness mid-plane.

For mirrored observation points, the corresponding total pressures are therefore expected to be antisymmetric:

\[
P_{\mathrm{rear}}(f,\theta)=-P_{\mathrm{front}}(f,\theta).
\]

Consequently,

\[
R(f,\theta)=\frac{P_{\mathrm{front}}}{P_{\mathrm{rear}}}\approx -1,
\qquad |R(f,\theta)|\approx 1.
\]

This relationship is a structural consequence of the reflection-symmetric configuration, not a useful measure of how the in-plane baffle dimensions affect radiation. A geometry perturbation that preserves reflection symmetry through the plate thickness can materially change the absolute pressure field while leaving this ratio unchanged.

The symmetry argument does **not** require the driver to be centred in the baffle's in-plane dimensions. In the current fixture its centre is at (254, 254) mm on a 508 × 965.2 mm plate, so it is centred horizontally but not vertically. What matters for this antisymmetry is the reflection relationship through the thickness mid-plane: the two faces, source motion and observation points are corresponding mirror images.

The existing 200 Hz run supports this interpretation for the implemented fixture and solver path. It reported a maximum mirrored antisymmetry residual of approximately 2.14 × 10⁻⁷, front/rear magnitude ratios close to unity, and phase separation close to 180°. This is evidence of symmetry preservation in that one numerical case. It is not an independent analytical finite-baffle solution, a frequency-domain validation, or proof that every geometry retaining nominal symmetry will be represented correctly.

The ratio remains useful as a **symmetry/integrity diagnostic** within this calibration envelope. It should not be the primary geometry-discrimination quantity. If a later geometry, source condition or environment breaks the relevant reflection symmetry, the expected relationship must be reconstructed rather than assumed.

## Working quantity-of-interest set

| Quantity | Role | Interpretation |
|---|---|---|
| Complex front-side pressure \(P_{\mathrm{front}}(f,\theta)\) across the declared band and observation arc | **Primary discriminator** | Retains magnitude and phase and exposes frequency- and angle-dependent changes caused by the geometry |
| On-axis magnitude \(|P_{\mathrm{front}}(f,0)|\) | Derived readout | Makes the on-axis frequency response, low-frequency rise, features and roll-off easier to inspect |
| Angular pressure pattern at selected frequencies | Derived spatial readout | Exposes redistribution that may be small or absent on-axis |
| Mirrored antisymmetry residual | **Integrity monitor** | Checks whether the expected reflection relationship remains satisfied; not a geometry-effect target |
| On-axis local-maximum frequency \(f_{\mathrm{peak}}\), if identifiable | Conditional derived readout | Summarises a reproducible response feature; it is not assumed to exist or be unique |

The rear-side complex pressure must still be retained. It is needed to evaluate the symmetry diagnostic and to preserve the two-sided field for future changes to the calibration envelope.

With prescribed diaphragm velocity \(v_d=1\,\mathrm{m/s}\), retain pressure in Pa and, where useful, the source-normalised response \(P_{\mathrm{front}}/v_d\). The latter makes the excitation condition explicit and will help separate acoustic-radiation changes from source-excitation changes if an electromechanical driver model is introduced later.

## Peak frequency: useful only if the response supports it

A scale such as

\[
f_D=\frac{c}{2D}
\]

can indicate the frequency at which wavelength becomes comparable to a selected baffle dimension. For the current 508 mm width and 965.2 mm height, these simple estimates are approximately 338 Hz and 178 Hz respectively at \(c=343\,\mathrm{m/s}\).

These are characteristic frequency scales, not predictions that the on-axis pressure must have a unique maximum at those frequencies. The current geometry has more than one relevant length: baffle width and height, driver-to-edge distances, piston radius and plate thickness. Finite-edge diffraction and observation angle also affect the response. A 10% change in one dimension therefore does not establish a 10% shift in a measured pressure maximum.

Use \(f_{\mathrm{peak}}\) only if a frequency sweep reveals a local maximum that is:
- inside, rather than at the boundary of, the declared frequency band;
- resolved by the frequency sampling and any local refinement;
- reproducible under the acceptable mesh and solver variations; and
- identifiable under an explicitly recorded peak-selection rule.

If the response is monotonic in the band, has multiple unresolved maxima, or the selected maximum moves materially with numerical representation, report that no stable scalar peak readout is available. Retain the full complex pressure response rather than forcing a peak statistic.

## Complex-pressure comparison norm

For a fixed calibration envelope \(\mathcal F\times\Theta\), define a reference scale from the reference geometry:

\[
P_{0,\max}=\max_{f\in\mathcal F,\,\theta\in\Theta}
|P_{\mathrm{front},0}(f,\theta)|.
\]

For two geometry cases, define the dimensionless complex-field difference:

\[
\|\Delta P\|_0 =
\max_{f\in\mathcal F,\,\theta\in\Theta}
\frac{|P_{\mathrm{front},1}(f,\theta)-
P_{\mathrm{front},0}(f,\theta)|}{P_{0,\max}}.
\]

Using one global reference scale avoids division by a small local reference pressure near a null. It also means the norm is a global, peak-referenced measure: it can under-emphasise changes in low-level angular regions and is sensitive to an isolated maximum. Therefore retain and inspect the full frequency/angle difference fields alongside the scalar norm. The norm does not replace the spatial-pattern consistency check.

For each geometry \(g\), numerical variation \(U_g\) is to be assessed across its accepted mesh representations and solver tolerances using the same reference scale and domain. A conservative combined envelope may be formed as \(U_{\mathrm{combined}}=U_0+U_1\); correlations between the two numerical envelopes can be examined if the evidence justifies a less conservative treatment. The proposed discrimination test is:

\[
U_{\mathrm{combined}}\leq\frac{1}{3}\|\Delta P_{\mathrm{geometry}}\|_0.
\]

The 3:1 factor remains a proposed engineering criterion requiring explicit agreement. It is not a mathematical law or an already-adopted project threshold. Numerical variation must be established separately for each geometry; results from the current reference geometry do not automatically transfer to a perturbed geometry.

## Antisymmetry integrity measure

Avoid normalising each observation by its local front pressure, because a pressure null can make the residual arbitrarily large. Use the same global reference scale:

\[
E_{\mathrm{anti}}=
\max_{f,\theta}
\frac{|P_{\mathrm{front}}(f,\theta)+P_{\mathrm{rear}}(f,\theta)|}
{P_{0,\max}}.
\]

Retain the unnormalised complex residual field as well. The expected antisymmetry is a property of the declared symmetric envelope; a change in this residual is a diagnostic to investigate, not automatically evidence of a geometry effect or a solver defect.

## Scope

This note concerns the idealised flat, finite-thickness, rigid rectangular baffle with area-equivalent flush piston, prescribed global velocity and free-field exterior domain. It does not establish the same symmetry or observables for a floor/room boundary, slot or cavity, H-frame, split-baffle arrangement, asymmetric source, electromechanical driver model or other changed projection.

The proposed frequency-domain investigation and candidate single-parameter height perturbation are tracked in [issue #29](https://github.com/incus-skills/open-baffle-lab/issues/29). No geometry, mesh, source, solver or construction choice is made by this note.
