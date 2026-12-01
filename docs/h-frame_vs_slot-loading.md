What is the Expected frequency range of an open baffle loudspeaker with a fostex FT17H supertweeter, an eminience beta-12lta, an eminence alpha-15a with t-bass circuit (The T-Bass circuit is an analog filter design originally presented by Graham Maynard to extend the low-frequency bass response of drivers used in open baffle speakers), and the driver positioned to allow for floor bounce?

---

Based on the driver specs and open-baffle behaviour documented in the search results, the expected frequency range is approximately **30–35 Hz to 40 kHz** (−3 dB), with the following breakdown:

- **Bass (Alpha-15A + T-Bass + floor bounce):** The Alpha-15A (Fs 41 Hz, Qts 1.26) on a suitably sized open baffle extends to ~40 Hz on its own. The T-Bass circuit restores flatness to ~50 Hz without phase distortion, and the floor bounce (quarter-wave reinforcement from the floor) adds a further +6 dB at low frequencies, pushing the effective −3 dB point to roughly **30–35 Hz**.

- **Midrange (Beta-12LTA):** The Beta-12LTA (Fs 47 Hz, usable 43 Hz–3.8 kHz) is typically low-passed around 8 kHz in OB builds. On an open baffle it won't reach below ~200 Hz unaided, but the Alpha-15A fills that gap, so the midrange is effectively covered from ~200 Hz to ~8 kHz.

- **Treble (FT17H):** The Fostex FT17H is rated 5–50 kHz, with a recommended crossover at ≥5 kHz. In practice it's commonly high-passed around 10–15 kHz, giving useful extension to **~40 kHz** (the 50 kHz figure is the −10 dB limit on the datasheet).

| Band   | Driver                            | Approx. range      |
| ------ | --------------------------------- | ------------------ |
| Bass   | Alpha-15A + T-Bass + floor bounce | 30–35 Hz – ~200 Hz |
| Mid    | Beta-12LTA                        | ~200 Hz – ~8 kHz   |
| Treble | FT17H                             | ~8–10 kHz – 40 kHz |

The exact low end will depend on baffle size (larger = deeper) and how close the driver sits to the floor. A 100 cm+ baffle width with the Alpha-15A near the floor edge is the typical configuration that achieves the ~30 Hz figure.

---

This is a well-thought-out 3-way OB design, and the driver choices are solid. A few things worth flagging:

## Bass: Alpha-15A + T-Bass + floor bounce

The Alpha-15A is the right pick for OB bass — the high Qts (1.26) gives the most level bass below baffle cutoff of any of the Eminence 15" series, and Martin J. King's work confirms ~40 Hz extension on a 20"×38" baffle. The T-Bass circuit is a good fit: the transformer step-up below Fs is phase-coherent (no EQ-induced phase shift), which matters for a clean hand-off to the mid.

**Caveat on the 30–35 Hz claim:** The T-Bass restores flatness to ~50 Hz (confirmed by a StereoNET measurement), and floor bounce adds a few dB below the first null. But the quarter-wave reinforcement peak is at f = c/(4h) — for a driver 30 cm above the floor that's ~286 Hz, and the first null at c/(2h) is ~572 Hz. So the floor effect is strongest well below the crossover to the mid and tapers off. **35–40 Hz is a more realistic −3 dB point.** You won't hit 30 Hz without a dedicated sub.

## Mid: Beta-12LTA

The Beta-12LTA datasheet lists 48 Hz–8 kHz, and 8 kHz is a commonly used crossover point in OB builds. However:

- **8 kHz is the upper limit.** An AudioCircle builder notes you should "get out of the Beta LTA quickly above about 8 kHz" with a 2nd-order LP. Another builder crossed at just 3.5 kHz because the 12LTA gets rough above that. The dustcap removal (and optionally a phase plug) helps a lot.
- **Baffle step interaction:** On a 20" wide baffle, the baffle step is at ~170 Hz (c/4w). Your 200 Hz crossover to the Alpha-15A sits right at the baffle step, which is workable but means the 12LTA's response is rising at the crossover point. The crossover filter needs to account for this rising response, or you'll get a mid-bass bump.
- **Sensitivity mismatch:** Martin King measured the Alpha-15A at **92.5 dB/2.83V/m**, while the 12LTA is rated **97.7 dB/W/m**. That's roughly a **5 dB gap** in the crossover region (where the T-Bass boost is minimal, since 200 Hz is well above the Alpha's 41 Hz Fs). You'll need either an L-pad on the 12LTA (~5 dB attenuation) or a slight boost on the Alpha channel. Don't skip this — it's the most likely place for the system to sound "wrong" in the 150–300 Hz region.

## Treble: FT17H

The FT17H has a recommended minimum crossover of **5 kHz** (cutoff at 2.6 kHz). Your 8–10 kHz range is fine, but:

- **Watch the overlap zone.** If the 12LTA is 2nd-order LP at 8 kHz (−6 dB at 8 kHz) and the FT17H is 1st-order HP at 8 kHz (−6 dB at 8 kHz), you get a **−12 dB combined dip** at the crossover. Consider either:
  - Crossing both at **5–6 kHz** (still above the FT17H minimum), where the 12LTA is still relatively smooth, or
  - Using a 2nd-order HP on the FT17H to tighten the transition, or
  - Accepting the dip and using a small shelf EQ on the treble channel.
- **Sensitivity:** The FT17H is rated 96 dB/W/m (some sources say 98.5 dB/2.83V/m). If it's the 98.5 figure, it's ~1 dB hotter than the 12LTA — a small L-pad (2.2 Ω in series) will sort it. If it's 96 dB, it's ~1.7 dB quieter and you may want to reduce the HP capacitor value slightly.
- **40 kHz extension** is reasonable. The 50 kHz figure is the −10 dB limit, so 40 kHz is more like the −3 to −6 dB point.

## Summary of adjustments to consider

| Issue                                    | Fix                                                       |
| ---------------------------------------- | --------------------------------------------------------- |
| 30 Hz bass claim is optimistic           | Expect 35–40 Hz; add a sub if you need lower              |
| 5 dB sensitivity gap at 200 Hz crossover | L-pad on 12LTA or boost on Alpha channel                  |
| 8 kHz 12LTA/FT17H crossover = −12 dB dip | Move crossover to 5–6 kHz, or use 2nd-order HP on FT17H   |
| Baffle step at ~170 Hz on 20" baffle     | Account for rising response in the 12LTA LP filter design |

The overall architecture is sound. The T-Bass + floor bounce combination is a clever way to get more bass out of a conventional driver without a sub, and the 12LTA is arguably the best-sounding midrange driver in its price range for OB work. Just nail down the sensitivity matching and the treble crossover overlap, and it should work well.

---

## Adding an H-Frame to the Alpha-15a

The H-frame significantly improves the bass extension over a flat baffle. Martin J. King's measured comparison (Quarter-Wave) with the **exact same Alpha-15A** gives:

| Configuration | −3 dB point |
| ------------- | ----------- |
| Flat OB       | 41 Hz       |
| U-frame       | 32 Hz       |
| **H-frame**   | **28 Hz**   |

The H-frame also drops the effective Fs from 41 Hz to ~31 Hz via air-mass loading in the cavity (equivalent to adding mass to the cone).

**Revised low-end estimate with H-frame + T-Bass + floor bounce:**

- **H-frame alone:** −3 dB at ~28 Hz
- **T-Bass:** flattens the 30–60 Hz region, removes the Qts peak, and extends the _usable_ (−6 dB) range a few more Hz
- **Floor bounce:** adds up to +6 dB at the lowest frequencies, pushing the effective −3 dB point to roughly **20–25 Hz**

So the expected overall range becomes approximately **20–25 Hz to ~40 kHz** (−3 dB), versus the 30–35 Hz I estimated for a flat baffle.

**Crossover note:** The H-frame introduces a quarter-wavelength resonance (typically 200–300 Hz depending on cavity depth). King recommends setting the low-pass crossover at **~125 Hz** for the H-frame (vs. 200 Hz for a flat OB) to sit below that peak. So the Beta-12LTA would take over around 125 Hz rather than 200 Hz.

| Band   | Driver                                       | Approx. range          |
| ------ | -------------------------------------------- | ---------------------- |
| Bass   | Alpha-15A in H-frame + T-Bass + floor bounce | **20–25 Hz – ~125 Hz** |
| Mid    | Beta-12LTA                                   | ~125 Hz – ~8 kHz       |
| Treble | FT17H                                        | ~8–10 kHz – 40 kHz     |

The trade-off is ~4 dB less peak SPL in the mid-bass compared to the flat baffle (86 vs. 90 dB in King's measurements), but you gain roughly an octave of extension.

---

## Adding slot-loaded open baffle design (SLOB), popularised by Nelson Pass

> Slot loading is a different mechanism — it reduces the front radiation area (typically to ~⅓ Sd), adding air mass to the cone. The effect is real but much smaller: one builder measured a noticeable Fs drop, while another on DIYAudio found the difference "measurable but not really audible" versus plain OB.

The SLOB is a different trade-off than the H-frame. Key differences for your Alpha-15A:

**Fs reduction is greater in a SLOB.** Measured data shows a 37 Hz driver dropping to 24 Hz in a SLOB (35% reduction) versus ~20% in an H-frame. For the Alpha-15A (41 Hz free-air), expect Fs to drop to roughly **27 Hz** in a SLOB versus ~31 Hz in the H-frame.

**But the −3 dB point is only marginally better.** The SLOB is still a dipole at listening distance (the 9 dB front/rear asymmetry Nelson Pass measured is near-field only, vanishing beyond ~1 m). So the baffle width still governs the dipole rolloff. Realistic −3 dB: **~25–27 Hz** (vs. 28 Hz for the H-frame). With T-Bass + floor bounce, you'd land around **18–22 Hz**.

**The big practical difference is size.** The SLOB is roughly **half the depth** of an equivalent H-frame for similar extension. That's its main selling point — a 15″ deep slot versus a 30″ deep H-frame.

**The downside is the slot resonance.** A 15″ driver in a ~15″ deep slot produces a transmission-line resonance around **150 Hz** (wavelength = 2 × depth). This creates a mid-bass peak that colours the response and forces your crossover to the Beta-12LTA down to ~125 Hz. Some builders describe the character as slightly "muffled" or "compressed" compared to a clean H-frame dipole.

|                          | H-frame                            | SLOB                               |
| ------------------------ | ---------------------------------- | ---------------------------------- |
| Fs (Alpha-15A)           | ~31 Hz                             | ~27 Hz                             |
| −3 dB (alone)            | 28 Hz                              | 25–27 Hz                           |
| −3 dB (+ T-Bass + floor) | 20–25 Hz                           | 18–22 Hz                           |
| Depth required           | ~30″                               | ~15″                               |
| Slot/frame resonance     | ~260 Hz (¼ λ)                      | ~150 Hz (TL)                       |
| Crossover to mid         | ~125 Hz                            | ~125 Hz                            |
| Far-field efficiency     | Slightly reduced vs flat OB        | No gain vs flat OB                 |
| Character                | Clean dipole, slightly reduced SPL | Slight mid-bass peak, more compact |

**Bottom line:** you gain a few Hz of extension and roughly half the physical depth, but you accept a resonant peak around 150 Hz and a slightly less transparent mid-bass. For a 3-way with the Beta-12LTA taking over at 125 Hz, the resonance sits right at the crossover and can be managed, but it's a real design constraint. If size isn't a constraint, the H-frame gives cleaner bass; if footprint matters, the SLOB is the more compact route.

---

For your single Alpha-15A in a SLOB, the key slot constraints are:

**Front slot area: ¼ to ⅓ of Sd**

The Alpha-15A has Sd ≈ 600 cm² (typical for a 15″ driver). So your front slot should be roughly **150–225 cm²** (about 23–35 in²). The rule of thumb:

- Xmax < 5 mm → ¼ to ⅓ Sd is fine
- Xmax ≥ 5 mm → **no less than ⅓ Sd** (the Alpha-15A has ~5 mm linear Xmax, so lean toward ⅓)

Going smaller than ¼ Sd causes premature excursion-limited compression and a "heavy" bass character. Going larger than ⅓ Sd reduces the Fs-lowering benefit.

**Rear slot area: 1.5 × Sd**

For a ripole (both sides slot-loaded) the rear opening should be **1.5 × Sd ≈ 900 cm²**. For a front-only SLOB (Nelson Pass's original arrangement), the rear is simply open — no constraint there.

**Cavity depth → cancellation frequency**

This is the critical geometric constraint. A standing-wave cancellation occurs at:

$$f_{cancel} = \frac{c}{2 \times \text{depth}}$$

For a 15″ (38 cm) deep cavity: **f_cancel ≈ 450 Hz**. For a 10″ (25 cm) cavity: **~680 Hz**.

This is why you want the cavity as **shallow as practical** — the cancellation peak must sit well above your crossover to the Beta-12LTA. At your ~125 Hz crossover, even a 20″ deep cavity (cancellation at ~275 Hz) is manageable, but a 30″ cavity (cancellation at ~180 Hz) starts to interfere.

**Slot width**

- Pass used **2.25″** for his 6×8″ SLOB
- One builder found **3″** was sufficient for 12″ drivers with no further compression benefit below that
- For a 15″ driver, expect **3–4″** slot width
- **Round the edges** to reduce turbulence (chirp) at high air velocities

**Cavity cross-section (behind the slot)**

The air volume between the cone and the slot should be **as small as possible**. A large cavity pushes the Helmholtz resonance lower but creates mid-bass colouration above ~300 Hz. The practical minimum is just enough depth for the motor to fit behind the baffle — for the Alpha-15A that's roughly **6–8″** of air gap (magnet depth + clearance).

**Summary for your Alpha-15A SLOB:**

| Parameter                   | Target                          |
| --------------------------- | ------------------------------- |
| Front slot area             | ~200 cm² (⅓ Sd)                 |
| Front slot width            | 3–4″, rounded edges             |
| Cavity depth (cone-to-slot) | 6–8″ (minimise)                 |
| Cancellation freq.          | > 500 Hz (keep above crossover) |
| Rear (if ripole)            | 1.5 × Sd ≈ 900 cm²              |
| Baffle width (dipole)       | Still governs far-field rolloff |

The slot loading changes the _driver's behaviour_ (lower Fs, higher Qts, flatter knee) but the **baffle width still sets your far-field dipole cutoff** — the slot doesn't make the speaker smaller in the dipole sense, it just lets the driver extend further before the baffle-width rolloff takes over.

---

## SLOB vs H-Frame

Both fight the same problem — dipole cancellation — but with different mechanisms and trade-offs:

|                       | Slot-loaded OB (SLOB)                                                                       | H-frame                                                                                                  |
| --------------------- | ------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| **How it helps**      | Compresses rear air through a narrow slot; the added air mass loads the cone                | Cavity air mass loads the cone; front/rear waves travel a longer path before meeting                     |
| **Fs reduction**      | Larger — e.g. 37 → 24 Hz (~35%) measured in one build                                       | Modest — e.g. 33 → 26 Hz (~20%)                                                                          |
| **SPL**               | Lower than H-frame; no measurable efficiency gain beyond ~1 m despite the velocity argument | Higher; generally considered the better overall SPL/extension compromise                                 |
| **Radiation pattern** | Asymmetric (stronger front, weaker rear)                                                    | Symmetric true dipole                                                                                    |
| **Cavity resonance**  | Present, but less severe than H-frame ¼-wave peak                                           | A ¼-wave resonance (e.g. ~260 Hz in a 7.5″ deep cavity) creates a peak that the crossover must notch out |
| **Size**              | More compact — roughly half the depth of an equivalent H-frame                              | Deeper; trades baffle width for cabinet depth                                                            |
| **Driver size**       | Works well with smaller drivers (10–12″)                                                    | Typically paired with 15″ or 18″ woofers                                                                 |

In short: the SLOB's main advantage is **space** — it gets a similar Fs reduction to an H-frame in a much shallower enclosure. The H-frame's advantage is **SPL and a cleaner symmetric dipole pattern**, at the cost of depth and a resonance hump you have to manage in the crossover. Many builders conclude that if size isn't a constraint, the H-frame is the better bass solution; the SLOB earns its keep when you need the bass extension without the footprint.
