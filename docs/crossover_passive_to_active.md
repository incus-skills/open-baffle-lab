> The initial passive crossover (before adding t-bass) using just a simple open baffle for all drivers (used with el34 push-pull 34Watts. When I add the t-bass I will be going full active crossover with a channel per driver using tpa3255 and ADAU1452

---

That's a sensible two-phase approach — get the system working and audible first, then upgrade the signal path. A few things to think about for each phase:

## Phase 1: Passive crossover + EL34 34W

**Sensitivity matching is your main challenge.** With a passive crossover you can't independently trim each driver's level the way you can later with the DSP. The Alpha-15A at ~94 dB, the 12LTA at ~97 dB, and the FT17H at ~96–98 dB means you have a **3–4 dB spread** across the system. Options:

- **L-pad on the 12LTA** (~3 dB) in the passive network — simplest, and the EL34's 34W won't miss it.
- **Crossover slope choice** can partially compensate. A steeper LP on the 12LTA (e.g. 24 dB/oct instead of 12) reduces its energy in the crossover region, effectively lowering its contribution near the junction.
- **The FT17H** is close enough to the 12LTA that a small series resistor (1–2 Ω) or a slightly lower-value HP capacitor can bring it into line.

**Baffle step interaction:** All three drivers on the same baffle share the same baffle step frequency (~170 Hz for a 20" wide baffle). The Alpha-15A's response is rising through that region, the 12LTA is flat, and the FT17H is well above it. The passive crossover needs to be designed with the **in-situ response** of each driver on the baffle, not the free-air datasheet response. If you can measure the baffle response (even with a phone and REW), it'll save a lot of guesswork.

**EL34 output impedance:** A PP EL34 with a typical output transformer has an output impedance of ~0.5–2 Ω (depending on the transformer and tap). This is higher than a solid-state amp, so the speaker's impedance curve will modulate the frequency response slightly. The Alpha-15A's impedance peak at Fs (~41 Hz) will cause a small bump. Not a problem at 34W, but worth being aware of — if the bass sounds slightly "boomy" at the resonance, it's likely this, not the crossover.

**34W is plenty.** At 94–97 dB sensitivity, 34W gives you ~107–110 dB SPL at 1 m. You'll never run out of headroom in a normal room.

## Phase 2: ADAU1452 + TPA3255 + T-Bass

The ADAU1452 is a strong choice for this. Key points:

**Board options:**

- **freeDSP** (open source, [freedsp.github.io](https://freedsp.github.io/)) — 2-in / 4-out, self-boot EEPROM, SigmaStudio programming. The "PiDSP" variant runs on a Raspberry Pi for a nicer UI. The "INSANITY" variant gives 8 unbalanced analog outputs.
- **AliExpress boards** with CS42448 codec — 8 analog outputs, SigmaStudio compatible, ~£30–50. These are the most common DIY choice and work well.
- **OHDSP** — open hardware, 4 I2S in / 4 I2S out, more for people who want to build their own.

For your 3-channel setup, you need **3 analog outputs minimum**. The freeDSP (4-out) or an AliExpress CS42448 board (8-out) both work. The 8-out board gives you headroom if you later add a sub channel or a fourth driver.

**SigmaStudio capabilities for your use case:**

- **FIR or IIR crossovers** per channel — you can use 24 dB/oct Bessel, Butterworth, or Linkwitz-Riley, or design custom FIR filters with linear phase.
- **Independent gain per channel** — this solves your sensitivity mismatch problem completely. No more L-pads.
- **Parametric EQ** per channel — you can correct the baffle step, the 12LTA's midrange roughness, the FT17H's HF tilt, etc.
- **Delay** per channel — critical for time-aligning the drivers, especially since the Alpha-15A and 12LTA will be at different distances from the listening position on a multi-driver baffle.
- **6144 SIMD instructions/sample at 48 kHz** — more than enough for 3 channels of crossover + EQ. You won't come close to the limit.

**T-Bass placement:** The T-Bass is a passive transformer/capacitor network that goes **between the TPA3255 output and the Alpha-15A** (speaker level). So the signal chain is:

```
Source → ADAU1452 (DSP) → TPA3255 (bass channel) → T-Bass → Alpha-15A
                                          → TPA3255 (mid channel) → Beta-12LTA
                                          → TPA3255 (treble channel) → FT17H
```

The DSP does the crossover filtering; the T-Bass does the LF extension; the TPA3255 just amplifies. This keeps the T-Bass at speaker level where it's designed to work.

**Practical note on the transition:** When you go from Phase 1 to Phase 2, you're removing the passive crossover entirely. The DSP takes over all filtering. This means:

- Your Phase 1 passive crossover design is **throwaway** — it's a way to get the system working and to hear how the drivers sound together. Don't over-invest in it.
- The Phase 2 DSP design is where you'll do the real tuning. You'll want to **measure** the system (REW or similar) and use the DSP's EQ to correct what you find.
- The sensitivity matching that was a compromise in Phase 1 becomes a trivial gain adjustment in Phase 2.

**One thing to watch:** The ADAU1452's SPDIF input is limited to **96 kHz** (per Analog Devices). If your source can do 192 kHz, you'll need to use I2S or TDM input instead. Most AliExpress boards support both.

## Summary

|                   | Phase 1                   | Phase 2                         |
| ----------------- | ------------------------- | ------------------------------- |
| Crossover         | Passive, fixed            | Active (DSP), adjustable        |
| Sensitivity match | L-pads / component values | DSP gain per channel            |
| EQ                | None (or a zobel)         | Full parametric per channel     |
| Time alignment    | None                      | DSP delay per channel           |
| Bass extension    | Plain OB                  | T-Bass + (optional H-frame)     |
| Amp               | EL34 PP 34W               | TPA3255 × 3                     |
| Investment        | Low (passive components)  | Higher (DSP board + 3× TPA3255) |

The Phase 1 build is essentially a **listening test** — it tells you how the three drivers sound together, where the baffle step sits, and what the room does. That information is directly transferable to the Phase 2 DSP tuning. Don't skip it, but don't over-engineer the passive crossover either.

---
