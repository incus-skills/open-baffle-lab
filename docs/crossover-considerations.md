#

The Beta-12LTA's **Qts of 0.51** is the problem — on OB it rolls off steeply below the dipole peak, and one builder's sim on a ~19.5" baffle showed it effectively dying out around **200 Hz**. The Alpha-15A's **Qts of 1.26** is why it's the go-to OB woofer — it extends to roughly **40 Hz** on a reasonably sized baffle, and its ringing near fs actually props up the dipole rolloff.

A few things to watch for with this specific pairing:

**The crossover region (80–120 Hz)** is where you'll spend most of your time. One builder who ran the 12LTA full-range with an Alpha-15 sub in H-frames found the 12LTA has a **rising response of 5+ dB starting just above 1 kHz** — that interacts with the crossover slope and the baffle peak. You'll likely want a **1st-order low-pass on the 12LTA** (a single inductor, or a high-pass on the Alpha) rather than trying to do a 2nd-order link. Keep it simple; the baffle peak in the low end of the 12LTA's response may partially match its midrange rise, which works in your favour.

**Sensitivity matching** is the other variable. The 12LTA is rated 97.7 dB/1W/m; the Alpha-15A is around 92.5 dB/1W/m (measured, per Martin King's work). That's a **~5 dB gap**, so you'll need to either:
- Run the Alpha on a dedicated sub channel with a level trim of +4 to +6 dB, or
- Accept that the crossover region will be slightly bass-heavy and use a small cut around the xover frequency

**Measurement approach for this pairing:**

1. Measure the 12LTA alone on the baffle first — establish where the dipole peak sits and where the rolloff begins. That tells you your practical upper xover limit.
2. Measure the Alpha-15A alone on its baffle (or H-frame) — find its dipole peak and extension.
3. Measure the combined system and look for a **notch or bump at the crossover junction**. Adjust the xover frequency or the sub level trim to fill it.
4. Room correction / boundary gain will add 6–12 dB below ~120 Hz depending on your rear-wall distance, so don't over-boost the Alpha to compensate for what's actually room gain.

**The reversible-changes-first approach is especially important here** because the baffle geometry (size, driver position, rear-wall distance) will interact with both drivers differently. Get the passive geometry right before touching any electronics. If the 12LTA's baffle is smaller than the Alpha's, the dipole peaks will be at different frequencies, and you'll want to know that before you commit to a crossover design.


