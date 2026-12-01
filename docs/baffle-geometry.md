# Using baffle geometry as a mechanical crossover element

This is a core principle of OB design, and it's the main reason MJK and others treat the baffle as an active design element rather than just a mounting panel. The mechanism is the **dipole roll-off**: below the baffle cutoff frequency f = c/(2W), the front and rear waves cancel, producing a natural 6 dB/octave LP. The baffle is doing part of the crossover's job for free.

## How it works for your design

**Alpha-15A (bass → mid crossover at ~200 Hz):**

This is where the effect is most useful. On an 18" wide baffle, the dipole cutoff is c/(2×0.457) ≈ **375 Hz**. The 6 dB/oct roll-off means the Alpha is already naturally attenuated by ~3 dB at 200 Hz and ~6 dB at 100 Hz. Your electrical crossover only needs to provide the **remaining slope** to get a clean handoff to the 12LTA. If you size the baffle so the cutoff sits near your crossover frequency, the baffle is contributing 6 dB/oct of the total filter slope — the passive network only needs to supply the rest.

MJK's design explicitly exploits this: he notes that the **baffle step hump** (the +6 dB peak at the dipole frequency) is used to "extend the effective crossover frequency to approximately 400 Hz" by placing the actual crossover point _below_ the hump. The hump fills the gap between bass and mid, reducing the crossover's work.

**Beta-12LTA (mid → treble crossover at ~8 kHz):**

The dipole effect is less relevant here because the 12LTA is being HP'd, not LP'd. But two baffle-related effects still help:

- **Driver directivity:** A 12" cone starts to beam above ~2–3 kHz, which is a natural LP. By 8 kHz the 12LTA's on-axis response is already falling off from directivity alone — the crossover is supplementing, not doing all the work.
- **Baffle edge diffraction:** At 8 kHz the wavelength (~4.3 cm) is comparable to the baffle width, so edge diffraction creates a complex but generally attenuating effect on the 12LTA's HF output.

**FT17H (treble):**

The horn controls the FT17H's directivity, not the baffle. Baffle shape has minimal effect here. The narrowest part of a tapered baffle at the top is mainly to reduce edge diffraction artifacts, not to create a roll-off.

## Practical baffle geometry options

| Technique                                             | Effect                                                                                      | Impact on your design                                                                                                                                                                                                       |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Baffle width sizing**                               | Sets the dipole cutoff frequency. Wider = lower cutoff = more bass.                         | Size the baffle so the Alpha's dipole cutoff (~340–400 Hz) sits just above your 200 Hz crossover. An 18" baffle gives ~375 Hz — close.                                                                                      |
| **Tapered baffle** (wider at bottom, narrower at top) | Each driver sees a different effective baffle width.                                        | The Alpha sees the full width (low cutoff, good bass). The 12LTA sees a narrower section (higher cutoff, less dipole interaction at its operating frequencies). The FT17H sees the narrowest section (minimal diffraction). |
| **Driver placement** (off-center, asymmetric)         | Spreads the dipole peak/null across a range of frequencies instead of a single sharp notch. | MJK places the Alpha 10" above the bottom edge. Asymmetric placement smears the dipole peak, making the transition smoother and reducing the crossover's EQ burden.                                                         |
| **Folded/stepped baffle**                             | Adds path length without increasing the visible baffle width.                               | A fold at the bottom (like a U-frame hybrid) extends the effective baffle for the Alpha without making the whole baffle wider. Reduces the dipole null sharpness.                                                           |

## Phase 1 passive crossover

If you design the baffle geometry to put the dipole cutoff near the crossover frequency, the passive crossover can be **simpler** — a 1st-order (12 dB/oct total: 6 from the baffle + 6 from the filter) instead of a 2nd-order (24 dB/oct total). This matters because:

- Fewer components = less phase distortion, less sensitivity to component tolerances
- The EL34's higher output impedance interacts less with a simpler network
- The crossover is more forgiving of the 3–4 dB sensitivity spread between drivers

## Phase 2

For Phase 2 (active with ADAU1452/1466), the baffle geometry still helps — you'll need less EQ in the DSP, and the time alignment will be cleaner because the baffle is doing some of the phase work mechanically.

## The caveat

The dipole roll-off is **6 dB/octave**, not 12 or 18. It's a gentle slope. It reduces the crossover's work but doesn't eliminate it. And the dipole peak (+6 dB at the cutoff frequency) and the null (−6 dB at 2× the cutoff) are real features that your crossover design must account for. You can't just ignore them and expect a flat response.

The AudioCircle thread on "OB theory: Baffle width and roll-off" captures the key design rule: **the crossover frequency should be at or below the dipole peak frequency**. If you cross above the peak, you're fighting the baffle's natural response instead of working with it.

**Bottom line:**

- Size the baffle width so the Alpha-15A's dipole cutoff sits at or just above your 200 Hz crossover,
- taper the baffle for the upper drivers, and;
- place the Alpha asymmetrically.

The baffle then contributes 6 dB/oct of LP for free, and your passive crossover can be a simple 1st-order network instead of a complex 2nd or 3rd-order filter.
