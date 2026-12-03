# Alpha-15A driver-source model — evidence and first formulation

_Last reviewed: 2026-12-03_

## Purpose and boundary

This note establishes a traceable first source-model basis for the Eminence Alpha-15A in the initial continuous-baffle investigation. It separates:

1. the driver's electrical/electromechanical behaviour;
2. the acoustic boundary source supplied to a radiation model; and
3. the baffle, loading and observation environment.

The completed OB-1 runs used an area-equivalent flush circular piston with prescribed global velocity. They validate aspects of the tested numerical geometry/source workflow, not the physical Alpha-15A, its voltage-to-velocity response, or its cone/surround radiation. This note does not select baffle dimensions, driver placement, a slot topology, a crossover or amplifier operating point.

## Source inventory and provenance

### Manufacturer parameter projection

The Alpha-15A datasheet values reproduced by the current Loudspeaker Database record and the repository parameter note are:

| Parameter | Value | Unit | Provenance/status |
|---|---:|---|---|
| (f_s) | 41 | Hz | Eminence published T/S specification |
| (R_e) | 5.88 | ohm | Eminence published T/S specification |
| (L_e) | 0.84 | mH | Eminence published T/S specification; specified at 1 kHz in the repository transcription |
| (Q_{ms}) | 7.23 | — | Eminence published T/S specification |
| (Q_{es}) | 1.53 | — | Eminence published T/S specification |
| (Q_{ts}) | 1.26 | — | Eminence published T/S specification |
| (V_{as}) | 260 | L | Eminence published T/S specification |
| (C_{ms}) | 0.25 | mm/N | Eminence published T/S specification |
| (B\ell) | 7.70 | T m | Eminence published T/S specification |
| (M_{ms}) | 59 | g | Eminence published T/S specification; stated as diaphragm mass including air load |
| (S_d) | 856.3 | cm² | Eminence published T/S specification |
| (X_{max}) | 3.80 | mm | Eminence published one-way maximum linear excursion |
| (X_{lim}) | 8.4 | mm | Eminence published maximum mechanical limit |
| (V_d) | 325 | cm³ | Eminence published peak displacement volume |

The cited datasheet defines 97 dB as average output across the usable frequency range at 1 W/1 m into nominal impedance (2.83 V for the nominal 8-ohm version), and specifies a flush-mounted 2 ft × 2 ft baffle and treated chamber measurement arrangement. It is not a single-frequency, free-field point sensitivity. The repository transcription also contains a 94.3 dB figure from a secondary source, while the DATS pair report gives 92.5 dB at 125 Hz. These values remain distinct because their measurement conditions and provenance differ. The same datasheet reports a usable range of 46 Hz–3.5 kHz and 200 W / 400 W power ratings; those ratings are not substitutes for frequency-dependent excursion and thermal limits.

Sources:
- [Eminence Alpha-15A datasheet PDF copy](https://audiosila.com/published/publicdata/AUDIOSILAUDIOSILA/attachments/SC/images/eminence/pdf/American%20Series/alpha-15a-specifications.pdf) — the document itself identifies Eminence Speaker LLC; the accessible copy is hosted by a third party, not the manufacturer's domain.
- [Loudspeaker Database Alpha-15A record](https://loudspeakerdatabase.com/Eminence/ALPHA-15A) — reproduces the published parameter set and presents additional driver information.
- Repository transcription: [eminence_alpha-15a_TS.md](../eminence_alpha-15a_TS.md).

The manufacturer parameter set is the first complete small-signal parameter projection available in the repository. It is a catalogue projection, not a measurement of either physical unit available to the project.

### Independent DATS measurements reported for a pair

The repository transcription reproduces the Loudspeaker Database / DIY Audio Projects report of DATS small-signal testing on two Alpha-15A woofers:

| Parameter | Woofer 1 | Woofer 2 | Unit |
|---|---:|---:|---|
| (f_s) | 42.39 | 43.07 | Hz |
| (Q_{ms}) | 7.12 | 7.22 | — |
| (Q_{es}) | 1.90 | 1.97 | — |
| (Q_{ts}) | 1.50 | 1.55 | — |
| (R_e) | 6.04 | 6.05 | ohm |
| Sensitivity | 92.5 | 92.5 | dB, reported at 125 Hz |

Reported conditions: 22.5 °C and 42% relative humidity; sensitivity was measured at 125 Hz. The source does not provide the full per-unit parameter set needed to instantiate an independent complete electromechanical model: in particular, it does not report per-unit (B\ell), (M_{ms}), (C_{ms}), (R_{ms}), (L_e), (S_d), (V_{as}) or (X_{max}) in this table. The pair's identity relative to the physical drivers in the project is not established here.

These measurements must remain separate from the manufacturer projection. Do not combine measured (f_s/Q/R_e) with manufacturer (B\ell/M_{ms}/C_{ms}) and label the result a measured driver. Such a hybrid may later be useful as an explicitly declared sensitivity projection, but it is not an observed unit model.

The reported 92.5 dB at 125 Hz is not directly interchangeable with the datasheet's 97 dB average sensitivity across its usable band. The current repository transcription also includes 94.3 dB as a 1 W/1 m infinite-baffle figure. The source/definition/revision relationship between 94.3 dB and the datasheet's 97 dB average is not resolved by the available records. Retain all three with their stated provenance and conditions; do not select one as a universal gain constant.

Source:
- [DIY Audio Projects — Alpha-15A T/S measurements and notes](https://diyaudioprojects.com/Drivers/Alpha-15A/).

### Historical slot-loading note

The inherited [H-frame and slot-loading note](../h-frame_vs_slot-loading.md) uses (S_d\approx600\,\mathrm{cm^2}), (X_{max}\approx5\,\mathrm{mm}), and derives a 150–225 cm² front-slot recommendation. Those values conflict with the currently cited Eminence datasheet values (S_d=856.3\,\mathrm{cm^2}) and one-way (X_{max}=3.8\,\mathrm{mm}). The note also contains multiple unsupported or insufficiently sourced performance claims for H-frame and SLOB configurations.

This is not resolved by substituting the catalogue values into its slot-area rule. The historical slot topology, its source evidence and its claimed mechanism require a separate reconstruction. No slot dimension or loading model is adopted here.

## Parameter consistency checks

The following calculations are consistency checks on the published parameter projection, not new measurements:

- Convert (S_d=856.3\,\mathrm{cm^2}=0.08563\,\mathrm{m^2}).
- The area-equivalent circular piston radius is
$$
  a=\sqrt{S_d/\pi}=0.16510\,\mathrm{m}
$$
  giving an equivalent diameter of approximately 330.2 mm. This is an area surrogate, not the measured cone/surround contour.
- The catalogue displacement product is
$$
  V_d=S_dX_{max}=0.08563\times0.0038
      =3.2539\times10^{-4}\,\mathrm{m^3}
      \approx325.4\,\mathrm{cm^3}
$$
  consistent with the published 325 cm³ after rounding.
- Using the rounded catalogue (M_{ms}=0.059\,\mathrm{kg}) and (C_{ms}=250\,\mathrm{\mu m/N}), the simple resonance relation gives approximately 41.44 Hz, close to the published 41 Hz.
- ElectroAcouPy's quality-factor relation is Qms = sqrt(Mms/Cms) / Rms. To reproduce the published Qms = 7.23 from the rounded catalogue Mms = 0.059 kg and Cms = 250 µm/N, derive Rms = sqrt(Mms/Cms) / Qms ≈ 2.1248 N·s/m. This is the value used by the diagnostic; it is derived, not an independent manufacturer specification.
- A different calculation, Rms = 2π fs Mms / Qms, using the separately rounded published fs = 41 Hz gives approximately 2.102 N·s/m, close to the 2.1 N·s/m value reproduced by Loudspeaker Database. The two derivations differ because the rounded catalogue values are not exactly self-consistent: Mms = 59 g and Cms = 0.25 mm/N imply fs ≈ 41.44 Hz, not exactly 41 Hz. Keep the derivation visible rather than treating Rms as a measured datum.
- The rounded catalogue values (f_s,M_{ms},R_e,B\ell) imply (Q_{es}\approx1.51), close to the published 1.53. The difference is consistent with rounded inputs; it is not grounds to adjust the data.

## First small-signal electromechanical formulation

For a first free-air, linear, lumped model, use the standard electrical and mechanical impedances:

$$
Z_e(\omega)=R_e+j\omega L_e
$$

$$
Z_{ms}(\omega)=R_{ms}+j\omega M_{ms}
                 +\frac{1}{j\omega C_{ms}}
$$

$$
Z_{in}(\omega)=Z_e(\omega)
                 +\frac{(B\ell)^2}{Z_{ms}(\omega)}
$$

For an ideal voltage source (V_s) applied directly to the driver:

$$
I(\omega)=\frac{V_s(\omega)}{Z_{in}(\omega)},\qquad
v_d(\omega)=\frac{B\ell\,I(\omega)}{Z_{ms}(\omega)},\qquad
x_d(\omega)=\frac{v_d(\omega)}{j\omega}
$$

Under a uniform piston approximation, the volume velocity is

$$
U(\omega)=S_dv_d(\omega)
$$

The voltage-source assumption, source impedance, wiring and any amplifier output network must be explicit. The EL34 amplifier is not yet represented by a measured output impedance or a verified frequency-dependent source model; 1 V or another convenient input normalisation may be used for a model diagnostic, but it is not an assumed operating level.

This formulation is small-signal and linear. It does not by itself predict large-signal (B\ell(x)), (C_{ms}(x)), inductance modulation, thermal compression, nonlinear suspension, cone breakup or surround radiation. (X_{max}) is a limit to compare against predicted displacement, not a parameter that linearises or clips the model automatically.

### Acoustic boundary mapping

For the first coupling step, map the electromechanical output (v_d(\omega)) to a uniform global diaphragm velocity on an explicitly defined acoustic surface, with (S_d) kept as the effective radiating area. If using the existing paired front/rear BEM representation, both sides represent the same physical diaphragm translation; their opposite mesh normals must not be mistaken for opposite physical diaphragm velocities. Preserve the validated source convention from OB-1.

The current OB-1 circular disk with diameter derived from (S_d) is only an area-equivalent acoustic surface. It does not resolve the ribbed paper cone, dust cap, surround, cone profile, frame obstruction, surround edge or nonuniform cone velocity. The mechanical piston velocity and acoustic surface model therefore remain separable inputs.

The pinned electroacPy==2025.7.1 implementation has now been inspected in CI. It provides a T/S-driven LEM driver object (lem_driver / lem_driverImport) and a separate BEM radiation solver. The installed-source findings and their limits are recorded below; the presence of both modelers does not imply two-way electromechanical/acoustic coupling.

The exact pinned package was exercised in the acoustic-environment CI container on 2026-12-03: electroacPy 2025.7.1, Python 3.12.16, NumPy 1.26.4 and SciPy 1.15.3. The installed source-file SHA-256 values were:

| Installed module | SHA-256 |
|---|---|
| speakerSim/electroAcousticDriver.py | 426d7a3e85997889e482730d79ac9ea6e65c913f9fdca06568fa1f4186f27c7c |
| loudspeakerSystem.py | 4b4e6ab12701336e8b965d4c7dfe1a07a3df1f1291a50f7b7ebe10385cfdf7de |
| acousticSim/bem.py | fe1777652582b23535c8703711c17a11b595ecba715230efe833aa871a35f650 |

The installed LEM output matched the independently evaluated equations to floating-point precision over 241 logarithmically spaced points from 10 Hz to 1 kHz in [workflow run #21](https://github.com/incus-skills/open-baffle-lab/actions/runs/47084781767). All nine source-implementation audit flags passed: maximum relative differences were 0 for input impedance, 3.23e-16 for velocity, 4.40e-16 for displacement, 3.68e-16 for acceleration and 4.22e-16 for volume velocity. This verifies the package calculation against the declared lumped equations, not the physical driver's parameters.

For the selected medium (rho=1.22 kg/m³, c=343 m/s), the package recomputed Fs=41.4404 Hz, Qms=7.23, Qes=1.52353, Qts=1.25837 and Vas=263.112 L. The small differences from the rounded catalogue summary (41 Hz, 1.53, 1.26 and 260 L) follow from recomputing values from rounded Mms/Cms/Sd and the selected medium. The area-equivalent radius is 165.097 mm and Sd×Xmax is 325.394 cm³. The maximum model displacement over the tested grid was 0.4445 mm per unit input at 34.81 Hz; this is a transfer-function diagnostic, not a recommended voltage or operating point.

### Observed LEM-to-BEM coupling boundary in the pinned package

Inspection of the installed 2025.7.1 source shows a one-way transfer, not a two-way electromechanical/acoustic solve:

- The driver LEM computes its free-air velocity from the electrical impedance and mechanical impedance: Hv = Bl/Ze / (Zms + Bl²/Ze) × U. The class also calculates a front radiation impedance Zaf and a combined acoustic impedance Zs, but Zaf is not included in the denominator used for Hv.
- study_acousticBEM constructs the BEM study with unit surface-velocity arrays. The BEM solve therefore produces a unit-velocity acoustic transfer result for each declared radiating surface.
- During post-processing, apply_Velocity_From_EAD reads driver.v and attaches it as a transfer function; get_pMic applies that transfer function to the BEM pressure result.
- The BEM solve uses the supplied surface-velocity coefficients and does not call back into the driver LEM to update its velocity from the computed acoustic radiation impedance.

Thus the package's ordinary LEM-to-BEM path maps a free-air T/S velocity response onto a unit-velocity BEM radiation solution. It does not update driver velocity for the radiation loading of the finite baffle, front/rear radiation, floor or room. The catalogue Mms is stated by Eminence to include air load; do not add or subtract an air-mass correction without a separately justified convention. This one-way limitation is material when interpreting a finite-baffle result as a voltage-driven physical driver prediction.



## Candidate model projections

Keep these as distinct model instances, not a merged parameter table:

1. **Catalogue nominal:** complete published Eminence T/S set, suitable for the first executable baseline after parameter/unit/API checks.
2. **Reported measured pair:** preserve the two DATS result rows as incomplete observations. They can inform parameter variation but cannot independently define a complete driver model from the currently available data.
3. **Physical-unit measurement:** future measurements of the actual project driver(s), with per-unit impedance and T/S parameters, plus acoustic response/phase under documented conditions. This is the preferred route for a unit-specific model, but has not yet been performed or supplied.
4. **Hybrid sensitivity projection:** only if useful, explicitly combine selected measured and catalogue values with each substitution recorded and justified. It must never be labelled a measured driver.

## Missing evidence before a voltage-to-acoustic source can be treated as project-specific

- Verify which physical Alpha-15A unit(s) are to be represented and whether the published DATS pair is the same pair.
- Obtain or measure full per-unit T/S data, including the parameters required by the selected LEM implementation.
- Obtain complex impedance and acoustic response data with measurement voltage, distance, baffle/fixture, gating/window, microphone position, polarity, temperature and revision documented.
- Verify the manufacturer's sensitivity definition and reconcile the 97 dB catalogue average with the 94.3 dB value in the database transcription and the 92.5 dB pair measurement at 125 Hz.
- Inspect the pinned ElectroAcPy 2025.7.1 LEM and LEM-to-BEM implementation; verify units, parameter conventions, air-load treatment, source normalisation and whether acoustic loading is fed back to the mechanical model.
- Establish whether a single piston velocity is adequate over the intended band or whether measured/modelled cone surface modes and breakup require a richer source representation.
- Add voltage, excursion and thermal checks before interpreting high-level output.

## Completed catalogue free-air diagnostic and next step

PR #39 merged the catalogue-nominal free-air LEM diagnostic. The pinned package's complex input impedance, displacement, velocity, acceleration and volume velocity matched independent evaluations of the declared lumped equations to floating-point precision over 241 logarithmically spaced points from 10 Hz to 1 kHz. The exact installed source hashes and the LEM-to-BEM call path are retained in the CI artifact and summarised above.

The package computes free-air driver velocity and later applies it to a unit-velocity BEM transfer solution. Its ordinary path does not feed the BEM radiation impedance back into the mechanical velocity. Therefore a voltage-driven finite-baffle prediction requires an additional radiation-feedback formulation if the intended comparison is sensitive to that load.

Issue #40 now tracks the next bounded step: integrate the complex BEM boundary pressure against the prescribed generalised motion shape, validate sign and units against the analytical pulsating-sphere radiation impedance, and only then apply the method to the OB-1 piston translation. The intended form is:

$$
F_q(\omega)=\int_S p(\mathbf{x},\omega)\,\phi(\mathbf{x})\,dS,
\qquad
Z_{\mathrm{rad},q}=F_q/V_q
$$

For global +z piston translation, \(\phi=n_z\) on the front/rear driven faces. For the sphere calibration's uniform radial expansion, \(\phi=1\). These are distinct motion shapes.

Do not add the slot, T-Bass, floor/room, crossover or full three-way system to this source-model coupling check.
