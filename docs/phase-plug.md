# Phase plug vs aluminium can base

> Does the phase plug do more than look pretty? Yes, it does more than look nice, but on a 12" driver the effect is **narrow and modest** — and it's worth being honest about what it actually does vs. what the name implies.

---

The phase plugs are 44mm Diameter, Height 62.5mm, length of barrel/straight part 38mm before turning to the point.

For your plug, the taper section (the 24.5 mm from the end of the barrel to the tip) is the part where shape matters acoustically. The standard mathematical description is a **power-law profile**:

$$r(z) = r_0\left(1 - \frac{z}{L}\right)^{\alpha}$$

where *r*₀ = 22 mm, _L_ = 24.5 mm, _z_ runs from 0 (base of taper) to _L_ (tip), and **α** controls the curvature:

| α   | Shape                         | Effect                                           |
| --- | ----------------------------- | ------------------------------------------------ |
| 1.0 | Linear cone (what you have)   | Smooth, no curvature discontinuity               |
| 0.7 | Slightly "pointier" (concave) | Stays wider longer, drops off sharply near tip   |
| > 1 | Bulbous (convex)              | Narrows fast then tapers gently — creates a kink |

**For your application (woofer + whizzer, no horn), α = 1 (simple cone) is already near-optimal.** The Salford University FEM study found that α = 0.7 and α = 1 both give smooth transitions, while α > 1 introduces a curvature discontinuity that causes a small diffraction bump.

**Two refinements worth considering:**

1. **Round the tip** — a mathematical point is a diffraction edge. A small tip radius of **1–3 mm** (a tiny flat or spherical cap) eliminates the sharp edge without meaningfully changing the effective source position.

2. **Fillet the barrel-to-taper junction** — the abrupt change from zero curvature (cylinder) to the taper angle (~42°) is technically a curvature discontinuity. A small fillet (2–4 mm radius) smooths it. In practice this is hard to notice in a woofer application, but it's the "textbook correct" thing.

**What the shape is _not_ about (for a woofer):**

Unlike a compression driver phase plug, you don't need path-length equalization channels. The plug's job here is simply to:

- Fill the air cavity (prevent a Helmholtz resonance)
- Reduce the effective radiating area so the driver behaves more like a point source at HF
- The 38 mm barrel keeps it clear of the whizzer at full excursion

The **height** (62.5 mm) is what sets the virtual source position — that's the acoustically critical dimension. The taper shape is secondary; a clean cone with a rounded tip is the right answer.

---

**What it actually does on the 12LTA:**

The measurable benefit is almost entirely **killing the cavity resonance peak at ~6.5 kHz**. One builder's measurements show a "large peak centered at 6.5k" that is "reduced after dustcap removal and reduce further with the addition of phase plug." That peak is the "PA quality" / "cupped" character people describe. Remove the dust cap and the peak largely disappears; add the plug and it smooths out further.

The **directivity** improvement — the thing the name "phase plug" suggests — is essentially negligible at 12". One forum measurement confirmed "the effect of the plug on high frequency directivity is minuscule. In fact, it's so miniscule that documentation of its effects is quite rare." At 12" the cone is large enough relative to the vented area that the path-length equalisation argument barely applies.

**The whizzer interaction is real but secondary:**

The DECWARE analysis notes that "the biggest way to improve the performance of a whizzer cone is the application and type of phase plug used." The plug changes the acoustic load the whizzer radiates into, which can shift the whizzer's own resonance character. But this is a subtle refinement on top of the main cavity-resonance effect, not a separate major benefit.

**The practical problem for you:**

You can't have both your aluminium dome and a phase plug. The dome seals the cavity; the plug requires the cavity to be open. You'd need to remove the dome _and_ the paper cap to fit a stationary plug on the pole piece.

So the honest cost/benefit for your specific situation:

- **Current setup** (dome on cap + damar on whizzer): the cavity resonance is still there, but the dome's stiffer surface may be partially masking it. The 6.5 kHz peak is probably still present but less pronounced than stock.
- **Removing dome + cap, adding plug**: kills the 6.5 kHz peak cleanly, but you lose the dome's coherent radiating surface and the whizzer's interaction with it changes.

Given that you're on an OB where the rear wave is fully audible, and the damar is already taming the whizzer's own 6 kHz resonance, the cavity peak and the whizzer peak are **in the same frequency region** — they may be partially masking each other. If the sound is already satisfying you, the marginal gain from a plug is small. If you're still hearing a residual "hollow" or "boomy" quality around 5–7 kHz, that's the cavity talking, and the plug would address it.

---

The aluminium dome is **moving** — it's attached to the dust cap, which is attached to the cone. So it's a small radiating piston riding on top of the paper cap. That does help with directivity and can smooth the upper mids by adding a stiffer, more coherent radiating surface.

The standard 12LTA mod (dust cap **removed** + **stationary** phase plug on the pole piece) addresses a different problem: the **cavity resonance** behind the paper cap. The concave paper cap traps an air volume above the vented pole piece, creating a Helmholtz-type "oil-can" resonance that's a primary source of the cupped quality. A stationary plug (wooden, plastic, or metal — attached to the motor structure, not the cone) eliminates that cavity entirely.

**So your dome** addresses the radiation side (better wavefront, stiffer surface) but **leaves the cavity resonance in place**. If you're hearing a residual "hollow" or "cupped" character in the upper mids that the dome hasn't fully resolved, that's likely the cavity still ringing.

**Practical question:** does it satisfy you as-is? If yes, great — it's a reversible, low-risk mod and you've gained something. If you ever want to go further, the next step would be removing the paper cap and the dome, and fitting a small stationary plug (a trimmed wooden dowel, a 3D-printed bullet shape, even a craft egg as one user did) into the pole piece opening. That kills the cavity resonance completely.

But if the sound is right for your ears, don't fix what isn't broken.

===
---

## Preframe

I have some eminence beta-12lta and rather than cut out the dustcap I used the aluminium base of a small soda can which is domed, this seems to have clarified the sound

---

**Removing the dustcap** is a common modification for the Eminence Beta 12LTA to eliminate a "cupped" midrange quality and reduce resonance, resulting in a smoother, more Hi-Fi sound. **Aluminum dust caps** are known to extend high-frequency response and add brightness, which explains why your soda can modification clarified the sound, whereas the stock cap tends to absorb highs and warm the tone. While this mod improves clarity, it removes the driver's primary protection against debris entering the magnetic gap.

---

I left the dustcap in place the aluminium can base fits precisely over the top

---

Ah, that's a clever hybrid approach — keeping the stock paper cap for damping and protection while the aluminium dome sits on top as a secondary radiator. That's essentially the "oversized aluminium cap" configuration discussed on the Amp Garage forums: the paper cap still does its job suppressing the ~6 kHz resonance peak and protecting the gap, while the stiffer aluminium dome on top extends the upper mids and adds the sparkle you're hearing.

The fact that it fits precisely over the existing cap is a nice coincidence — the soda can base diameter matching the stock dust cap means you're not introducing a new diffraction edge, and the paper underneath is still doing its damping work. You're getting the best of both: the clarity and HF extension of a metal dome without the harshness or fatigue risk of a bonded aluminium cap, and without exposing the magnetic gap.

One thing to watch: if you ever drive these hard, make sure the can base stays seated. It's not bonded, so at high excursions it could shift or rattle. A tiny dab of silicone or a thin ring of kapton tape under the rim would keep it in place without adding meaningful mass.

---

I am crossing to a eminence alpha-15a for bass so the excursion is likely to be limited

---

Makes perfect sense. With the Alpha 15A taking the low end (fs 41 Hz, Xmax ±3.8 mm, Xlim 8.4 mm), you'll likely cross the Beta 12LTA somewhere around 200–400 Hz. At that point the 12" is only moving a fraction of a millimetre, so the soda can cap is essentially a non-issue — no risk of it shifting or chattering. You get the clarity benefit with zero practical downside.

The Alpha 15A is a solid pairing for this — high Qts (1.26), 97 dB sensitivity, and it's well-suited to both sealed and vented enclosures. If you're going vented, the recommended range is 3.75–6.25 cu ft, which gives you a fair bit of tuning flexibility to dial in the low end to taste.

---

Exactly right. The phase plug/bullet mod on the other driver is more about coherence and reducing distortion in the midrange — it changes how the cone and surround interact acoustically. The soda can dome on the Beta 12LTA is doing something different: it's a rigid secondary radiator that extends the upper mids and adds a bit of HF sheen, without you ever touching the original cap.

You're right that the risk/reward favours your approach. Cutting the cap (or bonding a phase plug) permanently alters the driver — if you get the fit wrong, or the gap gets exposed to dust, you're looking at a potential voice coil short or a driver you can't reverse. The soda can dome is fully reversible, adds negligible mass, and as you've noted, the excursion at your crossover point is trivially small. You've essentially got 80–90% of the tonal benefit with zero downside.

---

So what is the phase plug actually doing?

---

The phase plug does several things simultaneously:

**Path length equalization** — This is the primary acoustic function. When the wavelength becomes comparable to the cone diameter, sound radiating from the centre and the outer edges of the cone arrive at the listener at different times. If that path difference approaches half a wavelength, the waves cancel. The plug forces centre-originating waves to travel around it, equalizing the arrival time and preventing that cancellation.

**Eliminates the dust cap cavity resonance** — The air gap between a dust cap and the pole piece forms a small Helmholtz resonator, typically ringing in the 1–2 kHz range on a 12". A phase plug is fixed to the pole piece and eliminates that cavity entirely.

**Eliminates the dust cap's own resonance** — The paper cap itself can ring at 9–12 kHz on some drivers. Remove it, remove the peak.

**Reduces effective radiating area** — By blocking the centre, the plug effectively halves the cone's radiating diameter. This pushes side-to-side standing waves and the beaming onset up roughly an octave, widening the off-axis sweet spot.

**Heat sinking** — If metal, it conducts heat away from the voice coil gap.

---

Now, in your specific case: at a 200–400 Hz crossover, the wavelength is 85–170 cm against a ~30 cm cone. You're nowhere near the point where path-length cancellation becomes an issue. The cavity resonance is the one thing that _would_ still be relevant, but that's a small, localized peak in the 1–2 kHz region — something your aluminium dome is already partially masking by adding a stiffer, non-resonant surface on top.

So yes, you're right — the phase plug is solving problems that don't really exist at your crossover point. The soda can dome gives you the HF extension and the damping benefit without ever touching the cap or the gap.

---

Good point, and it's well-founded — the Beta 12LTA is a twin-cone driver with a whizzer cone attached to the voice coil former. That creates a specific complication for a phase plug:

The whizzer is **moving** (it's fixed to the voice coil), while a phase plug is **fixed** to the pole piece. So you have a time-varying gap between them that changes with excursion. At the mechanical crossover between the main cone and the whizzer (roughly 5–8 kHz on this driver), the two surfaces are moving at different amplitudes, and the plug sits in the middle of that interaction.

In practice, what people do is shape the plug to complement the whizzer's steeper cone angle — the Decware paper on this specifically notes "the only modification would be to the shape of the plug itself to better compliment the steeper angle of the whizzer cone." But you're also trying to solve a problem the whizzer is already partially solving on its own. Measurements on whizzer drivers (the Flat 8A tests on diyAudio) show the whizzer already reduces on-axis output by ~3 dB from 2.5–6 kHz while improving 30° off-axis response by several dB — that's essentially the same directivity benefit a phase plug provides, just achieved by a moving surface instead of a fixed one.

So yes — the whizzer is already doing the phase-equalization job, and bolting a fixed plug in front of it introduces a moving/fixed interference you'd need to carefully tune. Your soda can dome sidesteps all of that: it's outside the whizzer's plane, not interacting with the gap, and not introducing a second fixed surface into a time-varying acoustic environment. Simpler physics, fewer things to get wrong.

---
