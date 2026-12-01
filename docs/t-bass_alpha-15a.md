# Graham Maynard T-bass for openbaffle bass driver

> This should be driven by solid state amp we are looking:

- mono tpa3255 PFFB pbtl

---

Graham Maynard's **'T-bass'** is exactly this application — a passive circuit that uses the **secondary windings of a mains transformer** (primary left open-circuit) to drive a bass driver on an open baffle. It's a well-regarded DIY design, originally posted on diyAudio in 2008 and documented at [bovan.net/gmweb2/new_page_1.htm](http://bovan.net/gmweb2/new_page_1.htm).

## How It Works

The transformer + series choke acts as a **~2× voltage step-up** below driver Fs, where the driver's impedance rises due to its Q. This provides **phase-coherent LF boost** (up to ~6 dB, maintained down to 20 Hz) without the phase shift that conventional EQ or crossovers introduce. A series-tuned L+C branch then **cuts** around the baffle/rear-reflection peak (~100–120 Hz), which also reduces driver energy storage and "muddiness."

## Key Components

| Component         | Typical Value                             | Purpose                        |
| ----------------- | ----------------------------------------- | ------------------------------ |
| Mains transformer | 250–500 VA, 2×18 V to 2×40 V (primary OC) | Step-up below Fs               |
| Series choke      | ~2–6.4 mH, low DCR                        | Controls boost slope/frequency |
| Tuned capacitor   | 1,000 µF (2×470 µF low ESR)               | Cuts baffle peak               |
| Series resistors  | ~1 Ω each                                 | Set Q of the tuned circuit     |
| Zobel             | 22 µF + 4.7 Ω                             | Across driver terminals        |

## Critical Requirements

- **Amplifier must be solid-state NFB** with a good damping factor — 4 Ω continuous rated for a single 8 Ω driver, 2 Ω for two in parallel. Tube amps won't work.
- **Transformer secondary DCR must be low** — toroidal types preferred. Anything over ~1 Ω per winding causes loss of "kick and articulation" with low-Q drivers.
- **Driver selection:** Qts around 0.6–0.7 and Fs < 30 Hz is ideal. Graham suggested an 18″ driver with Fs ≈ 20 Hz and Qts ≈ 0.7 would deliver superb results.
- The circuit must connect **directly to the amplifier output**, not after a crossover.

---

The T-Bass is a perfect fit for the Alpha-15A on OB — Graham specifically named it as a target driver in his original post. But there's an important correction on the amp mode:

**Use PFBT (single-ended), not PBTL.**

Graham's requirement is explicit: _"The amplifier MUST be a SS NFB type with good damping figure. It should be 4 ohm continuous rated for use when this circuit drives an 8 ohm driver on an OB."_ The T-Bass circuit, when connected to the 8 Ω Alpha-15A, presents roughly **4 Ω to the amplifier**. That's a PFBT single-ended load, not a 2 Ω PBTL load.

The TPA3255 in PFBT into 4 Ω delivers ~315 W continuous, which is more than sufficient. Its low output impedance and high damping factor meet Graham's "good damping figure" requirement. PBTL would be wrong here — it's for 2 Ω loads, and you'd be halving your voltage swing for no benefit.

**Transformer spec for the Alpha-15A:**

Graham stated: _"The lower ratings would suit one or two Alpha-15As in parallel."_ So:

- **250 VA, 2 × 18 V or 2 × 20 V** secondary
- Winding resistance: **< 0.1 Ω per half** is ideal; 0.2 Ω is the practical limit, 0.5 Ω is the absolute maximum before you notice loss of attack
- **Toroidal** is strongly preferred for low winding resistance
- Primary left open-circuit (unused)

**The one real risk with the TPA3255:**

The T-Bass presents **very low impedance transients** to the amp. One builder reported: _"At normal volumes it is OK, but if played louder, at bass transients it tends to go into protection mode."_ The TPA3255's OCP/OLP protection could trip on the initial half-cycle of a bass transient when the transformer secondary momentarily loads the output very hard.

If this happens, a **0.1–0.2 Ω series resistor** at the amp output (before the T-Bass input) will prevent tripping with negligible effect on damping. It's the same principle Graham used — his series resistors in the T-Bass serve a similar protective role.

**Component values to start with (from Graham's published circuit):**

| Component          | Value              | Function                                |
| ------------------ | ------------------ | --------------------------------------- |
| Transformer        | 250 VA, 2 × 18 V   | Voltage step-up below Fs                |
| Series choke       | 2 mH (low DCR)     | Controls boost frequency/slope          |
| C (tuning)         | 2 × 470 µF low ESR | Damps baffle/rear-wall peak ~100–120 Hz |
| R (choke)          | 1 Ω                | Controls boost Q                        |
| R (cap)            | 1 Ω                | Controls cut depth at baffle peak       |
| Mid-range roll-off | 5 mH + 4.7 µF      | Cuts 1–2 kHz breakup (optional)         |
| Zobel              | 22 µF + 4.7 Ω      | Across driver terminals                 |

The 2 mH choke is Graham's "mid value starting point" — for the Alpha-15A with its relatively high Qts of 1.26, you may want to try **3–5 mH** to push the boost frequency lower and better match the OB rolloff slope. The 1,000 µF capacitor tunes the cut to your specific baffle/rear-wall interaction, so **measure first, then trim** — that's exactly your "build, measure, adapt" approach.

**Signal chain:**

TPA3255 (PFBT, single-ended) → T-Bass circuit → Alpha-15A

No crossover, no additional transformer, no transformer for level matching. The T-Bass _is_ the crossover and the level match in one. The ~5 dB sensitivity gap (or less, as we established) is handled by the transformer's step-up ratio and the choke value — that's the whole point of the design.

---

## Practical Notes

- The 2×470 µF capacitor tunes the choke to the baffle/room corner peak — adjust its value to shift the cut frequency.
- The choke value sets the boost frequency; too low a value produces a "kinked" boost that doesn't match the baffle roll-off slope.
- For light duties (e.g., two Alpha-15A drivers in parallel), a 250 VA 2×20 V transformer suffices; larger Pro-class drivers need 500 VA 2×40 V.
- The circuit can also be used for **infinite baffle** (between amp and crossover, omitting the series output choke).

This is a genuinely effective solution that addresses a real limitation of open baffles — the lack of enclosure "air spring" energy return — while preserving phase coherence. It's been widely built and reported positively in the DIY community.

---

Amplifiers for T-Bass

**TPA3255 — the better choice**

Measured damping factor into 4Ω is ~30× at low frequencies, rising to ~45 mΩ output impedance at 1 kHz. Newer boards implementing **PFFB (Post-Filter Feedback)** push this to **>100× average** and ~10 mΩ output impedance — effectively load-invariant. That's close to what Graham's design assumes. Minimum load is 3.4 Ω BTL / 1.7 Ω PBTL, so you can run it in PBTL for the 2 Ω two-driver-in-parallel case.

**Practical recommendation**

| Amp                | DF (low freq, 4 Ω) | Output Z (low freq) | Verdict           |
| ------------------ | ------------------ | ------------------- | ----------------- |
| EL34 valve         | ~1–3×              | 4–8 Ω               | ❌ Won't work     |
| TPA3255 (standard) | ~30×               | ~0.13 Ω             | ✅ Good           |
| TPA3255 + PFFB     | >100×              | ~0.04 Ω             | ✅ Best available |

If you're buying a TPA3255 board, specifically look for one with **PFFB** (Fosi V3, 3e Audio A5/A7, Topping PA5 II+ all implement it). The output impedance difference is exactly what the T-bass needs at 20–30 Hz to maintain the phase-coherent boost without the amp "fighting" the rising driver impedance.

---

## Using an eminence alpha-15a

Good news — the Eminence Alpha-15A is actually a **very popular choice** for the T-bass on open baffles. Its parameters are well-suited, though the interaction is a bit different from the low-Qts drivers Graham originally described.

## Alpha-15A T/S Parameters

| Parameter | Value                     | Relevance to T-bass                                       |
| --------- | ------------------------- | --------------------------------------------------------- |
| Fs        | 41 Hz                     | Boost region centres here                                 |
| Qts       | 1.26                      | High — impedance peak at Fs is pronounced                 |
| Qes       | 1.53                      | Significant electrical Q → strong impedance rise below Fs |
| Re        | 5.88 Ω                    | Transformer DCR must be well below this                   |
| Le        | 0.84 mH                   | Coil inductance adds to the circuit                       |
| Xmax      | 3.8 mm                    | Modest — don't overdrive                                  |
| Power     | 200 W RMS / 400 W program | Plenty for a TPA3255                                      |

## How It Interacts With the T-Bass

The high Qts (1.26) changes the dynamic from what Graham described for low-Qts drivers:

- **At and above Fs (41 Hz):** The driver impedance peaks sharply (can reach 12–15 Ω). The T-bass's tuned L+C circuit **tames this peak** rather than adding boost — this is where the "cut" function dominates. You'll likely want to adjust the 1,000 µF capacitor value to centre the cut on your baffle/room peak (which will be around 100–120 Hz for a typical 60 cm baffle).

- **Below Fs:** The impedance rises steeply (high Qes = 1.53 means the electrical component dominates the Q). The transformer + choke step-up is very effective here, providing the phase-coherent lift from ~30 Hz down. This is where you'll hear the main benefit — extending usable bass below the natural baffle cutoff.

- **Practical result:** On a suitably sized baffle (~60 cm + wings), expect usable bass to around **35–40 Hz** with the T-bass, versus ~45–50 Hz without it. Not sub-20 Hz territory, but a meaningful improvement in depth and "kick."

## Transformer Sizing

For a **single** Alpha-15A at 8 Ω:

- **250 VA, 2×18 V or 2×20 V** secondary is the right size
- DCR per secondary winding: keep under **0.5 Ω** (toroidal preferred)
- With Re = 5.88 Ω, a 0.5 Ω DCR is only ~8% loss — acceptable

If running **two in parallel** (4 Ω):

- **250 VA, 2×20 V** still works, or step up to 400 VA for headroom
- The TPA3255 in PBTL handles the 4 Ω load comfortably

## One Caveat

The Alpha-15A's small motor (25 oz ferrite, BL = 7.7 T-m) and modest Xmax (3.8 mm) mean it's **not a heavy-hitting sub driver**. The T-bass helps it do more than it can alone, but you're not going to get the same low-frequency displacement as a Pro-class or 18″ driver. For a two-way open baffle system where the bass doesn't need to go below ~35 Hz, it's an excellent and affordable pairing with the T-bass — this is essentially the "entry-level OB woofer" recommendation in the DIY community.

The TPA3255 (especially with PFFB) is the right amp choice here — its low output impedance won't fight the rising driver impedance below 41 Hz where the T-bass is doing its work.

---

## Expected Frequency Range: Alpha-15A on Open Baffle

**Without T-bass (plain open baffle):**

The baffle step rolloff (6 dB/octave) begins around **100–120 Hz** depending on baffle width. The -3 dB point sits at roughly **40–45 Hz** on a baffle of ~60 cm with side wings. Below that, the response falls away steeply. The high Qts (1.26) gives a natural "hump" around Fs (41 Hz) that provides some free bass, but it's narrow and peaks rather than extends.

**With T-bass:**

The circuit does two things simultaneously:

1. **Cuts the baffle/room peak** (~100–120 Hz) via the tuned L+C branch, flattening the upper bass region
2. **Boosts below Fs** (~41 Hz) via the transformer step-up, up to ~6 dB, phase-coherently

The net effect on the Alpha-15A specifically:

|                    | Without T-bass                 | With T-bass                       |
| ------------------ | ------------------------------ | --------------------------------- |
| Baffle peak        | +3 to +6 dB hump at 100–120 Hz | Flattened (cut applied)           |
| Usable -3 dB point | ~40–45 Hz                      | **~30–35 Hz**                     |
| Character below Fs | Steep 6 dB/oct fall-off        | Gently sloping, "kick" maintained |
| Crossover to mid   | ~200 Hz                        | ~200 Hz (unchanged)               |

So you're looking at roughly **200 Hz down to ~30–35 Hz** as the practical working range, with a fairly flat response across that span. That's about an octave of extension compared to the plain baffle.

**Why it works particularly well with this driver:**

The high Qes (1.53) means the impedance peak at Fs is very pronounced — the Alpha-15A's impedance can hit 12–15 Ω at 41 Hz. The transformer's voltage step-up is most effective exactly where the driver impedance is rising, so the two effects reinforce. Graham notes that the boost is "maintained down through 20 Hz" in principle, but with the Alpha-15A's modest Xmax (3.8 mm) and small motor (7.7 T·m), you'll hit displacement limits before you get there in practice. The 30–35 Hz figure is where you still have meaningful SPL without distortion.

**Baffle size matters:**

A wider baffle (or U-frame) pushes the baffle step down, which shifts the T-bass cut frequency and gives more "headroom" below. On a narrow baffle (< 50 cm), the rolloff starts higher and the T-bass has less to work with — you might only gain 5–8 Hz of extension rather than a full octave.

---

## Crossover from an eminence beta-12lta

For the Eminence Beta-12LTA as the midrange paired with your Alpha-15A T-bass:

## Recommended Crossover: **200–250 Hz, 2nd order (12 dB/oct)**

This is the sweet spot where both drivers are in their flat response regions:

- **Alpha-15A side:** Above ~140 Hz it's past the baffle step onset (for a ~60 cm baffle), so at 200–250 Hz it's producing clean, flat output. The T-bass's tuned cut (which tames the 100–120 Hz baffle/room peak) is well below the crossover, so it doesn't interfere.

- **Beta-12LTA side:** At 200–250 Hz it's well above its Fs (45 Hz) and in its "sweet" midrange region. Its known whizzer/cone transition garble sits around **1 kHz**, far above the crossover, so it's not a concern for the low-pass.

## Why not lower or higher?

| Crossover  | Problem                                                                                                                                                                                                         |
| ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 150 Hz     | The Alpha-15A is still in its baffle-step transition zone; the T-bass cut region overlaps the crossover, making the blend trickier. Some PAP-style builds do this (e.g., with GRS 15PF subs) but it's marginal. |
| 300–400 Hz | You're pushing the Alpha-15A into its lower-mid "honk" region where the 15″ cone starts to show coloration. The T-bass is doing less useful work above 200 Hz anyway.                                           |
| 200–250 Hz | ✅ Clean handoff. Both drivers flat, no interference with T-bass tuning.                                                                                                                                        |

## Practical Notes

- **2nd order Butterworth** (−6 dB each at crossover, summing flat) is the standard for OB two-way systems. Linkwitz-Riley (−12 dB each) also works but requires both drivers on the same baffle plane for phase coherence.
- If the Beta-12LTA is on a **separate baffle** (PAP-style, stacked above/below the Alpha-15A), a simple 2nd order Butterworth is the safest choice.
- The Beta-12LTA's Qts of 0.51 means it's well-damped and doesn't need any additional baffle EQ below 200 Hz — the T-bass handles the LF correction on its own driver.
- A **Zobel network** (22 µF + 4.7 Ω) across the Beta-12LTA terminals is recommended to compensate for its Le (0.83 mH) rising above ~500 Hz, keeping the high-pass filter response clean.

## Crossover Component Values (2nd order Butterworth, 250 Hz, 8 Ω)

| Driver             | Component | Value         |
| ------------------ | --------- | ------------- |
| Alpha-15A (LP)     | L         | 25.5 mH       |
| Alpha-15A (LP)     | C         | 63 µF (film)  |
| Beta-12LTA (HP)    | C         | 63 µF (film)  |
| Beta-12LTA (HP)    | L         | 25.5 mH       |
| Beta-12LTA (Zobel) | C + R     | 22 µF + 4.7 Ω |

Start at 250 Hz and audition 200 Hz — if the bass feels a touch "boomy" in the lower mid, drop to 200 Hz. If the mids feel thin, rise to 300 Hz.

---

## Ground Bounce

Ground bounce (floor bounce) significantly impacts both the crossover placement and the T-bass tuning. The key principle (Roy Allison's) is to **position the drivers so that each one's floor bounce cancellation falls outside its passband**:

## Driver Placement Strategy

| Driver           | Placement                                          | Floor bounce null lands at            | Effect                  |
| ---------------- | -------------------------------------------------- | ------------------------------------- | ----------------------- |
| Alpha-15A (LF)   | **As close to the floor as possible**              | ~500 Hz or above (above its passband) | ✅ Null is out of range |
| Beta-12LTA (mid) | **High on the baffle** (~40–60 cm above the Alpha) | ~100–150 Hz (below its passband)      | ✅ Null is out of range |

The closer the Alpha-15A sits to the floor, the higher its floor bounce cancellation frequency rises. At 5–10 cm above the floor, the first null is typically at **400–600 Hz** — well above the 200–250 Hz crossover. This is exactly what Martin J. King's published Alpha-15A / Beta-12LTA OB design shows: floor bounce cancellation at ~500 Hz for the woofer, with the crossover at 200 Hz unaffected.

If the Alpha-15A is elevated (e.g., 20–30 cm above the floor), the floor bounce dip drops into the **200–350 Hz** region — right in your crossover zone — and you'll get a comb-filter notch where the two drivers are summing.

## Impact on Crossover Values

The 200–250 Hz crossover I recommended **still holds**, but with an important caveat:

- **With the Alpha-15A at the floor**, the floor acts as a baffle extension. The baffle step rolloff is delayed (lower frequency), and there's a **+6 dB boundary gain** below the floor bounce frequency. This creates a "hump" in the baffle response around 150–300 Hz.
- Martin King's design exploits this: he sets the electrical crossover at 200 Hz but the **effective acoustic crossover is ~400 Hz** because the baffle hump (reinforced by floor loading) extends the woofer's useful output upward. The Beta-12LTA's high-pass at 500 Hz then blends with the hump's tail.
- **Practical effect:** You can keep the electrical crossover at 200–250 Hz, but expect the acoustic summing to be smoother and more extended than the raw filter values suggest. No component value changes needed — just make sure the Alpha-15A is low.

## Impact on T-Bass Values

This is where it gets more subtle:

1. **The floor gain changes what the T-bass is correcting.** Without floor loading, the baffle step rolloff starts at ~100–120 Hz and the T-bass's tuned cut targets that peak. With the floor extending the baffle, the rolloff is delayed and the peak shifts lower and broadens. The 1,000 µF capacitor may need to be **increased** (e.g., 1,200–1,500 µF) to shift the cut down to match the new peak location.

2. **Less boost is needed below ~80 Hz.** The +6 dB floor gain means the Alpha-15A already has more LF output than the anechoic calculation predicts. The transformer/choke step-up is still working, but you're not "compensating for" as much loss. In practice this means the system will be **louder in the 30–60 Hz region** than you'd expect from the T-bass spec alone. If it's too much, you can slightly reduce the choke value (from 6.4 mH toward 4–5 mH) to trim the boost.

3. **The floor bounce dip (if it falls in the 100–200 Hz range) can interact with the T-bass cut.** If your Alpha-15A is close enough to the floor that the dip is above 300 Hz, no interaction. If it's elevated and the dip falls at ~150 Hz, it will partially mask or shift the T-bass's tuned cut, making the 1,000 µF capacitor adjustment less predictable.

## Practical Rule of Thumb

- **Alpha-15A within 5–10 cm of the floor** → floor bounce null at 400–600 Hz, no crossover interference, T-bass values as specified work well.
- **Alpha-15A at 15–20 cm** → floor bounce null at 250–350 Hz, may need crossover raised to 300 Hz and T-bass capacitor adjusted.
- **Alpha-15A at 30+ cm** → floor bounce null at 150–250 Hz, directly in the crossover zone. Avoid this placement.

The "taking advantage of it" part is the +6 dB boundary gain below the floor bounce frequency — that's free LF extension that works synergistically with the T-bass. You're not fighting it, you're using it to push the practical extension a few Hz lower than the anechoic T-bass prediction would suggest.
