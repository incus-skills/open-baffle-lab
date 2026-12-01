#

> I have noticed that adding a supertweeter seems to add a `sheen` to the bass what component of the output would cause that?

---

The "sheen" you're hearing comes from the **upper harmonic components** of the bass notes. A bass note from a real instrument isn't just its fundamental — it carries a series of harmonics stretching well into the upper treble and even ultrasonic range. Those higher harmonics are what give bass its "cut-in," attack, and texture (as opposed to the "body-shake" of the fundamental alone). A supertweeter reproduces those upper harmonics that your main tweeter rolls off, so the bass notes suddenly have their full harmonic envelope intact, which the ear perceives as added sheen, tightness, or definition.

A secondary mechanism is **phase correction**: by pushing the HF roll-off point higher, the supertweeter reduces phase distortion across the audible band, which sharpens transients at all frequencies, including bass. This makes bass attacks feel quicker and more "punchy" even though the fundamental frequency response hasn't changed at all.

---

## Fostex FT17H

With a **1µF cap** on an **8Ω** FT17H, your first-order high-pass crossover sits at:

f = 1 / (2π × 8 × 1µF) ≈ **20 kHz**

That's confirmed by Fostex's own owner's manual — the 1µF value is their recommended value when the FT17H is paired with the FE206En full-range, where the full-range is already rolling off around that region.

This actually refines my earlier answer. At a 20 kHz crossover, the FT17H is **not** reproducing the upper harmonics of bass notes (a 50 Hz note's 10th harmonic is only 500 Hz; you'd need the 400th harmonic to reach 20 kHz, which doesn't exist in practice). So the "sheen on bass" you're hearing isn't the FT17H literally adding bass harmonics.

What's actually happening is more **psychoacoustic**:

- The FT17H is adding back the **20–35 kHz** band (its stated upper limit), which is the "air" and "sheen" of the overall soundstage.
- When that very top band is present, the auditory system uses it as a **temporal reference** — it sharpens the perceived attack of _all_ transients, including bass. The brain essentially "de-masks" detail across the whole spectrum when the top is open.
- There's also a **phase/coherence** benefit: the main tweeter's roll-off introduces phase smear in the 15–20 kHz region, and the FT17H, being a horn-loaded driver with a very linear phase response, takes over cleanly at that point, reducing the smear.

So the "sheen on bass" is a **whole-spectrum perception effect** triggered by the FT17H restoring the top of the band, not a direct contribution of bass-band energy from the FT17H itself.

One practical note: at 20 kHz you're right at the top of most people's hearing range. If you want the FT17H to do more work in the "traditional" supertweeter territory (10–15 kHz), you'd drop to around **1.5µF** (~13 kHz) or **2.2µF** (~9 kHz). Fostex's own crossover table in the manual lists 2.2µF for a 5 kHz crossover and 1.0µF for 10 kHz. You might find the "bass sheen" effect becomes even more pronounced at a lower crossover because the FT17H is then reinforcing the upper harmonics of mid-bass and low-mid content where they actually live.

---

## Crossover to Eminence Beta-12LTA

The Beta 12LTA is a natural fit for open baffle — its **Qts of 0.51** gives a Qtc of ~0.255 at infinite baffle, which is slightly underdamped and extends the bass nicely without the over-damping you'd get from a typical sealed-box driver.

**Baffle size is the most important decision:**

| Baffle (approx.) | Baffle step | Practical -3 dB |
| ---------------- | ----------- | --------------- |
| 19″ × 19″        | ~110 Hz     | ~70–80 Hz       |
| 24″ × 24″        | ~88 Hz      | ~55–65 Hz       |
| 30″ × 30″        | ~70 Hz      | ~45–55 Hz       |

The larger the better for bass extension. A 24″+ baffle is the minimum I'd recommend for this driver if you want to hear its 45 Hz resonance.

**Crossover to a tweeter/supertweeter:**

Treat it as a full-range driver and cross **high** with a simple first-order capacitor. Given its usable range to 8 kHz:

- **5 kHz** → 4 µF (8 Ω) — more overlap, smoother transition, tames the upper mids
- **6 kHz** → 3.3 µF — good middle ground
- **8 kHz** → 2.5 µF — keeps the driver working to its limit

Community builds with this driver on OB consistently use the "just a cap" approach and cross in the 5–8 kHz range. One builder used a 1.33 µF cap on a pro-sound compression driver (~15 kHz) and found it worked well because the driver's output is already rolling off by then.

**Practical mods that help on OB:**

- **Cut the dust cap** and add a phase plug — this is the single most common mod for this driver on open baffle. It smooths the upper midrange breakup and extends useful HF response.
- The **whizzer cone** is doing real work here — don't remove it.
- **Position the tweeter** so its acoustic centre aligns with the Beta's cone surface (time-align). On a 19″ baffle with the driver centred, that's usually 2–3″ above and slightly forward.

**Do you need a low-pass below it?** Almost certainly not. The baffle step itself acts as a natural low-pass, and the driver's own Fs of 45 Hz means it's the lowest element in the system. If you later add a dedicated sub, cross around 80–100 Hz with a simple first-order link (a large cap, or active if you're running bi-amped).

**One caveat:** the 97.7 dB sensitivity is high. If your tweeter is significantly less efficient (e.g., a 90 dB dome), you'll need an L-pad or a series resistor on the Beta to match levels at the crossover point. A pro-sound compression driver (94–98 dB) is a much easier match.

Given you're already running the FT17H, a 3.3–4 µF cap on the Beta would put the crossover around 5–6 kHz, leaving the FT17H (with your 1 µF cap at ~20 kHz) to handle the top. That's a clean three-way: Beta → 5 kHz → FT17H → 20 kHz.

--
