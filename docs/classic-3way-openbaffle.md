# Three way open-baffle loundspeaker

- Fostex FT17H
- Eminence Beta-12lta
- Eminence Alpha-15a

The Starting point is a passive crossover that can be driven from an el34 push-pull 34W. The next step is to add the T-Bass transformer and network to the Alpha-15a driven from a tpa3255. Next to go active crossover with individual channels per driver

That's a smart progression — each stage is a complete, listenable system, and you're adding complexity only where it's needed. A few practical notes per stage:

## Stage 1: EL34 PP 34W, Passive Crossover

**Works fine as a starting point.** 34W is more than enough for these drivers (the Beta-12LTA is only 100W RMS, the Alpha-15A 200W). The main limitation is the EL34's poor damping factor (~1–3× into 8Ω) — the Alpha-15A will sound somewhat loose and "boomy" below ~100 Hz because the amp can't control the cone. But since it's only "filling in" and the crossover is at 200–250 Hz, the worst of the LF control issues are attenuated by the LP filter. You'll get a usable, if somewhat soft, bass foundation.

**Practical tip:** This is the stage to dial in the baffle geometry, driver heights, and the FT17H L-pad level. Get the "organic" midrange right now, because the T-bass and active crossover won't change the Beta-12LTA's voice at all.

## Stage 2: Add T-Bass, TPA3255 for Alpha-15A

This is the hybrid stage:

| Channel | Amp | Load |
|---------|-----|------|
| Alpha-15A + T-bass | TPA3255 (PBTL, 4Ω) | T-bass network + driver |
| Beta-12LTA + FT17H | EL34 (still) | Passive HP + series cap |

**Key points:**

- The TPA3255 in **PBTL** mode handles the 4Ω equivalent load (T-bass network + 8Ω driver) comfortably. BTL mode into 8Ω also works but PBTL gives you more power headroom for the LF boost.
- The EL34 continues to drive the upper two drivers through the same passive network as Stage 1. No changes needed there.
- **Room for both amps:** The TPA3255 board is small (~15×10 cm) but runs hot. If it's in a rack or cabinet with the EL34's transformer and output stage, make sure there's airflow.
- **Grounding:** The TPA3255 and EL34 must share a common ground. Star-ground at the crossover/terminal block to avoid ground loops (you'll hear hum otherwise).
- **Volume matching:** The TPA3255 will be running at much lower gain than the EL34 for the same output. You'll need a level control on the TPA3255 input (a simple pot or a small preamp) to match the EL34's output level at the crossover frequency.

## Stage 3: Full Active, Individual Channels

| Channel | Amp Suggestion | Notes |
|---------|---------------|-------|
| Alpha-15A + T-bass | TPA3255 PBTL | As before |
| Beta-12LTA | TPA3255 BTL (or keep EL34) | If you want to keep the valve sound in the mids, the EL34 still works here — it's a single 8Ω driver, no crossover loading |
| FT17H | TPA3255 BTL at low gain, or a small dedicated amp | Only needs ~1–2W; a TPA3255 at 10% volume is fine, or a small class-A/AB amp |

**The "keep the EL34 for mids" option is the most interesting one.** You get:
- TPA3255 driving the Alpha-15A through the T-bass (tight, extended LF)
- EL34 driving the Beta-12LTA directly (warm, organic mids — no crossover, no Zobel needed, just the driver)
- Small amp for the FT17H (with a 3.3 µF series cap for the HP)

This gives you the best of both: solid-state LF control where it's needed, valve warmth in the critical midrange where the EL34 actually sounds good (its poor DF doesn't matter above 200 Hz into a well-damped driver like the 12LTA with Qts 0.51).

**DSP or analog crossovers?** For Stage 3, a small DSP (MiniDSP 2×4, or even a Raspberry Pi with a DAC + op-amp filters) lets you:
- Set exact crossover frequencies and slopes per driver
- Apply the T-bass cut as a digital filter (though the transformer network still does the boost)
- Room EQ for the floor bounce dip
- Individual level trim without hardware L-pads

But if you want to keep it "organic" and analog, simple 2nd-order Butterworth RC/LC filters between the amp outputs and drivers work perfectly well. The T-bass network stays as-is between the TPA3255 output and the Alpha-15A.

## One Thing to Watch

In Stages 2 and 3, make sure the **TPA3255's input sensitivity** is set so that a full-scale signal doesn't clip before the EL34's output reaches its natural limit. The TPA3255 typically accepts 1–2 V RMS input for full output; the EL34's output will be ~20–30 V RMS at 34W into 8Ω. You'll need a **step-down** (or just a volume pot) on the TPA3255 input if you're feeding it from the EL34's speaker output. In practice, you'll be feeding both from the same source (CD player, DAC, etc.) at line level, so this isn't an issue — just make sure both amps are at a similar gain structure from the source.


---

## Full-range + Supertweeter

The FT17H is a **proven and popular pairing** with the Beta 12LTA on open baffle. Someone on StereoNET built exactly this: _"3-way open baffle (minidsp), 0.15 inch Alpha in H-frame, 12LTA for midrange and Fostex FT17H tweeter. That was efficient enough for a tube amp."_

The frequency coverage works out well:

| Driver                    | Range                               | Sensitivity |
| ------------------------- | ----------------------------------- | ----------- |
| Beta 12LTA (dust cap off) | ~30 Hz – 5–8 kHz (natural roll-off) | ~91 dB      |
| Fostex FT17H              | 5 kHz – 50 kHz                      | 98.5 dB     |

There's a useful overlap in the 5–8 kHz region where both are contributing, which gives a smooth transition.

**The main thing to deal with is the sensitivity mismatch** — the FT17H is ~7.5 dB hotter than the LTA. You'll want:

- **L-pad attenuator** on the FT17H (about 3–4 dB, so roughly 4.7–6.8 Ω in series or a proper L-pad)
- **Simple series cap** for the crossover — 1.0–2.2 µF film cap gives a 6 dB/oct first-order high-pass around 5–7 kHz (Fostex's own recommendation is 1 µF for a 5 kHz crossover)
- **BSC notch filter** (the classic Visaton/MJ King circuit: ~3 mH inductor + 4–10 Ω resistor + 3 µF cap in series) to tame the FT17H's rising upper-mid response. This is widely recommended and makes a big difference — it kills the "shouty" quality above 8 kHz.

**Positioning:** mount it as close to the LTA as possible — ideally coaxial on the back (the LTA's magnet is large enough to support a bracket), or at minimum within a few cm above/below. The closer, the better the time alignment.

So you don't need to buy anything else. You've got a complete 2-way OB system sitting in your parts bin: LTA (dust cap off + phase plug) + FT17H with a small cap and L-pad. That's a very capable and efficient system.

## Open Baffle Bass

The Eminence Alpha-15a is That's a **textbook OB woofer** — you've got a complete 3-way system now. The Alpha 15A is one of the most recommended open baffle woofers that exists. MJK (Martin J. King) specifically designed around it and called it "a solid performing entry level OB woofer that can produce excellent bass output down to about 40 Hz."

**Why it's ideal for OB:**

| Parameter   | Value    | Why it matters                                             |
| ----------- | -------- | ---------------------------------------------------------- |
| Qts         | **1.26** | High Qts = extends well below Fs on a baffle, no EQ needed |
| Fs          | 41 Hz    | With a baffle, expect ~40 Hz output                        |
| Sensitivity | 97 dB    | Matches well with your other drivers                       |
| Xmax        | 3.8 mm   | Plenty of excursion for OB                                 |
| BL          | 7.7 T-m  | Small motor, needs to be driven gently                     |

**Your 3-way stack:**

| Driver               | Role     | Crossover range |
| -------------------- | -------- | --------------- |
| Alpha 15A            | Sub/bass | 40 Hz – ~200 Hz |
| Beta 12LTA (cap off) | Mid      | ~200 Hz – 5 kHz |
| Fostex FT17H         | Tweeter  | 5 kHz – 50 kHz  |

**Crossover notes for the 15A → 12LTA joint:**

- A simple **2nd-order (12 dB/oct) low-pass** around **150–200 Hz** on the 15A works well. The 12LTA's natural OB roll-off below ~200 Hz handles the rest.
- Sensitivity is close enough (97 vs ~91 dB) that you may want a **small L-pad or ~3 dB trim** on the 15A if it's too forward, or a small boost on the 12LTA.
- The 15A's small motor means **don't overdrive it** — keep the crossover clean and avoid heavy low-end EQ.

**Baffle size:** for ~40 Hz you want roughly **48" × 48" (122 × 122 cm)** or larger for the 15A. If you're doing a single tall baffle with all three drivers stacked, aim for at least **60" × 48"** total. The 15A at the bottom, 12LTA in the middle, FT17H at the top.

You've got a very capable, efficient, all-analog-friendly OB system for the cost of a few caps and inductors. The 15A is the one driver you absolutely don't want to sell.

---

## Crossover parts selection

For the Eminence Beta-12LTA as the midrange paired with your Alpha-15A T-bass with T-Bass network for the Alpha-15A:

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

Yes, ground bounce (floor bounce) significantly impacts both the crossover placement and the T-bass tuning. The key principle (Roy Allison's) is to **position the drivers so that each one's floor bounce cancellation falls outside its passband**:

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
