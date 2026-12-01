# Three-way open-baffle system

## System concept

The working driver set is:

- **Bass:** Eminence Alpha-15A
- **Midrange:** Eminence Beta-12LTA
- **Treble:** Fostex FT17H horn tweeter

This is the current system concept, not a completed design. The physical relationship between the drivers, baffle topology, dimensions, crossover points and electrical networks remain open.

## Development stages

### Stage 1 — Passive three-way

The initial intention is to use an EL34 push-pull amplifier, with a passive three-way crossover. An approximate amplifier power figure of 34 W has appeared in working notes; confirm it against the actual amplifier before using it in power or headroom calculations.

The crossover must be designed around measured or otherwise defensible complex driver impedances and acoustic responses. Nominal impedance and sensitivity figures alone are insufficient to establish component values or acoustic alignment.

### Stage 2 — Hybrid bass amplification

The proposed next stage moves the Alpha-15A to a TPA3255-based amplifier with a T-Bass transformer/network, while the EL34 continues to drive the Beta-12LTA and FT17H through a passive network.

This is a design direction only. The network topology, frequency-dependent load, amplifier output configuration, grounding and signal integration need explicit analysis. Do not assume that a class-D amplifier's speaker negative is ground or can be connected to another amplifier's ground.

### Stage 3 — Fully active

The longer-term direction is independent amplification and active crossover for each driver, potentially using DSP. Candidate hardware and processing architecture are not yet fixed.

## Integration questions

- What are the measured on- and off-axis acoustic responses of each driver in the intended mounting geometry?
- What are their complex impedance curves?
- Where do directivity and acoustic output permit useful overlap?
- What are the acoustic-centre offsets and required delay/polarity relationships?
- What excursion, thermal and power limits apply in the intended bands?
- How does the baffle alter front/rear radiation and edge diffraction?
- Does the proposed physical layout permit the desired vertical and horizontal polar response?

## Design status

No crossover frequency, filter alignment, component value, polarity, delay or final baffle geometry is established here. Treat historical values in working notes as hypotheses until their derivation and applicability are checked.
