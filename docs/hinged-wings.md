If I divide the perspex baffle in 3, the centre the same width as the drivers and add shower hinges and sealing strip from glass show doors will it have the same effect. What happens as I fold the side `doors`|wings backward?

---

This is essentially a **variable-geometry SLOB** — and it's been tried. From the DIYAudio thread on Pass's SLOB:

> "A friend recently made a SLOB using some 12″ GRS woofers and the reports seem to be very positive. **The wings fold, giving a sort of U baffle shape to them.**"

The hifizine "Subwoofer Origami" article also covers the V-frame / W-frame family that your design sits on the spectrum of.

## What happens as you fold the wings back

The key variable is the **slot cross-section shape** and the **effective acoustic path length** through the slot:

| Angle         | Slot shape                | Acoustic effect                                                                                                                                         |
| ------------- | ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **0° (flat)** | Parallel channel          | Maximum air mass loading, lowest Fs, strongest front/rear asymmetry. Full SLOB behaviour.                                                               |
| **30–45°**    | Diverging (wider at rear) | Reduced air mass, Fs rises slightly. The ¼λ cancellation frequency shifts **up** (shorter effective path). Front/rear asymmetry weakens.                |
| **60–90°**    | Open V / U-shape          | Slot loading effect largely gone. You're approaching H-frame / U-frame behaviour. The driver sees a cavity open at the front with minimal mass loading. |

**The physics in detail:**

1. **Mass loading drops.** The SLOB's Fs reduction comes from the air mass in the slot being "attached" to the cone. A parallel channel presents maximum acoustic mass. A diverging channel presents less — the air has an easier path out, so it doesn't "load" the cone as heavily. You lose the Fs benefit progressively.

2. **The ¼λ cancellation moves up.** In a flat SLOB the cancellation is at c/(2 × slot depth). As the wings fold back, the effective path length through the slot shortens (the air takes a more direct route out the rear rather than being forced forward). The cancellation peak shifts from, say, 450 Hz (flat) toward 600–800 Hz (folded back). This is actually _good_ — it moves the resonance further above your 125 Hz crossover.

3. **Front/rear asymmetry decreases.** The whole point of the SLOB is that the front wave is "squeezed" (higher velocity, narrower lobe) while the rear wave is slower and broader. As the slot opens up, the rear wave gains velocity and the asymmetry collapses toward a symmetric dipole. You lose the ~2.5 dB front/rear pressure advantage Pass measured.

4. **Radiation pattern changes.** Flat SLOB: focused forward lobe, broad rear lobe. Folded back: approaches a symmetric figure-8 dipole. You lose the slight directional focus.

## Practical considerations for your build

- **Sealing is critical.** The shower-door gasket is the right idea, but any leakage at the hinge line or slot edges will ruin the mass loading effect. The slot works by _pressure_ — if air escapes around the seal instead of through the slot, you get none of the benefit. Test with a thin strip of blue tape before committing.

- **Perspex rigidity.** 6 mm (¼″) perspex will flex at low frequencies and add its own resonance. 10 mm (⅜″) or thicker is better. The hinge line is the weak point — consider a metal reinforcement strip along the hinge edge.

- **The "centre = driver width" geometry** gives you two narrow slots flanking the driver rather than one wide slot. This is actually preferable — two narrower slots give more uniform air velocity and less turbulence than one wide slot. Total slot area should still be ~⅓ Sd split between the two (so ~100 cm² each for your Alpha-15A).

- **Practical sweet spot:** I'd expect the best compromise around **30–45°** — you retain most of the mass loading (maybe 70–80% of the flat SLOB effect), the cancellation peak moves up out of your crossover region, and the physical depth is halved versus flat. At 90° you've just built an H-frame and lost the SLOB advantage entirely.

## Summary

| Configuration  | Fs (Alpha-15A) | −3 dB (est.) | Cancellation peak | Character                                        |
| -------------- | -------------- | ------------ | ----------------- | ------------------------------------------------ |
| Flat SLOB (0°) | ~27 Hz         | 25–27 Hz     | ~450 Hz           | Full SLOB, focused forward                       |
| 30–45° fold    | ~29–30 Hz      | 27–29 Hz     | ~550–650 Hz       | Compromise — less depth, still some mass loading |
| 90° (H-frame)  | ~31 Hz         | 28 Hz        | ~260 Hz           | Clean dipole, no slot effect                     |

The fold gives you a **tunable trade-off** between depth, extension, and mid-bass colouration. If I were building it, I'd set it at ~45° and measure, then adjust from there.
