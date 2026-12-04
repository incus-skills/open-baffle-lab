# Three-way open-baffle system

## System concept

The working driver set is:

- **Bass:** Eminence Alpha-15A
- **Midrange:** Eminence Beta-12LTA
- **Treble:** Fostex FT17H horn tweeter

This is the current system concept, not a completed design. The initial physical arrangement is one continuous baffle carrying all three drivers. Baffle dimensions, outline, driver coordinates, crossover points and electrical networks remain open.

## Initial physical model

The first complete-system model will use a single continuous baffle as the common reference plane for all three drivers.

The initial bass cases are:

1. **Flat open baffle:** Alpha-15A mounted directly to the continuous baffle, with its rear radiation unobstructed apart from the baffle itself.
2. **Slot-loaded bass variant:** Alpha-15A loading modified by a slot/cavity arrangement while retaining the continuous-baffle mounting concept. The exact topology and geometry are not yet selected; model it as a distinct case only after its physical surfaces and openings are explicitly defined.

The first case establishes the reference. The second tests whether slot loading produces a useful change in low-frequency response, excursion, impedance and the transition to the Beta-12LTA without unacceptable resonances or radiation changes.

Separate baffles and an Alpha-15A H-frame are deferred alternative implementations. They should be assessed after the continuous-baffle reference is understood, rather than mixed into the first geometry definition.

See [Initial model baseline](initial-model-baseline.md) for the comparison structure and unresolved parameters. The provisional driver placement and listening observation references are recorded in [initial baffle placement and listening reference](initial-baffle-placement-and-listening-reference.md).

## Development stages

### Stage 1 — Passive three-way

The initial intention is to use an EL34 push-pull amplifier, with a passive three-way crossover. An approximate amplifier power figure of 34 W has appeared in working notes; confirm it against the actual amplifier before using it in power or headroom calculations.

The crossover must be designed around measured or otherwise defensible complex driver impedances and acoustic responses. Nominal impedance and sensitivity figures alone are insufficient to establish component values or acoustic alignment.

### Stage 2 — Hybrid bass amplification

The proposed next stage moves the Alpha-15A to a TPA3255-based amplifier with a T-Bass transformer/network, while the EL34 continues to drive the Beta-12LTA and FT17H through a passive network.

This is a design direction only. The network topology, frequency-dependent load, amplifier output configuration, grounding and signal integration need explicit analysis. Do not assume that a class-D amplifier's speaker negative is ground or can be connected to another amplifier's ground.

### Stage 3 — Fully active

The longer-term direction is independent amplification and active crossover for each driver, potentially using DSP. Candidate hardware and processing architecture are not yet fixed.

### Additional projection — Alpha-15A motion control

A separate, non-sequential possibility is to investigate mechanical motion feedback for the Alpha-15A. A motion sensor, potentially a MEMS accelerometer, could provide a signal to a controller that modifies the driver's electrical drive. This is distinct from the T-Bass transformer/network, which changes the bass loading/amplification arrangement, and from an active crossover, which controls band allocation and driver integration. It may be considered alongside those system-level projections rather than treated as a mandatory fourth development stage.

The feasibility and value are unknown. Relevant questions include how the sensor is coupled to the moving assembly and whether its mass or mounting changes the behaviour being observed; what motion the sensor actually represents; available motor force and amplifier current/voltage authority; excursion and thermal limits; controller delay, bandwidth, phase margin and stability; and how force-factor, suspension and other nonlinearities affect the loop. The Alpha-15A's published force factor alone does not establish adequate feedback authority. No sensor, controller, amplifier topology, control law, target bandwidth or performance benefit is selected or validated. This possibility is specific to the Alpha-15A investigation and is not presently proposed for the FT17H tweeter.

## Integration questions

- What are the measured or defensible on- and off-axis acoustic responses of each driver in the intended mounting geometry?
- What are their complex impedance curves?
- Where do directivity and acoustic output permit useful overlap?
- What are the acoustic-centre offsets and required delay/polarity relationships?
- What excursion, thermal and power limits apply in the intended bands?
- Would an Alpha-15A motion-feedback arrangement provide useful control within its force, excursion, thermal and amplifier limits, and could its sensing and loop dynamics be made sufficiently stable?
- How does the continuous baffle alter front/rear radiation and edge diffraction?
- Does slot loading change the Alpha-15A response or introduce resonances that constrain the bass/midrange handoff?
- Does the physical layout permit the desired vertical and horizontal polar response?

## Design status

The continuous-baffle arrangement is selected as the initial modelling baseline, not as a final construction decision. No baffle dimensions, driver coordinates, slot geometry, crossover frequency, filter alignment, component value, polarity or delay is established here. Treat historical values in working notes as hypotheses until their derivation and applicability are checked.
