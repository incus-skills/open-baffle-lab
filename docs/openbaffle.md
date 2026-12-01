That's a sensible 3-way OB layout. Here's how I'd approach the crossovers:

## Suggested Crossover Points

| Driver              | HPF           | LPF          | Slope                |
| ------------------- | ------------- | ------------ | -------------------- |
| ALPHA-15A (sub)     | —             | **60–80 Hz** | 18–24 dB/oct (steep) |
| Beta-12B (mid-bass) | **80–100 Hz** | **2–3 kHz**  | 12 dB/oct each       |
| Super tweeter       | **3–5 kHz**   | —            | 12–18 dB/oct         |

## Why these points

**Alpha-15A as sub:** Its high Qts (1.26) means it naturally rolls off smoothly below ~45 Hz on a large baffle. A steep LPF at 60–80 Hz keeps it out of the mid-bass range where it would compete with the Beta-12Bs and adds no useful content. One diyaudio user specifically noted that on the Alpha-15, the _electrical_ crossover point sits well below the _acoustic_ crossover — so 60 Hz electrical gives a smooth handoff around 80–100 Hz in practice.

**Beta-12B as mid-bass:** This is where it actually works well. You're not asking it to reproduce 40 Hz — the Alpha-15A handles that. Its Qts of 0.58 only becomes a problem near Fs (~47 Hz), which is now well below its operating range. HPF at 80–100 Hz (a couple of octaves above Fs) keeps it in its sweet spot. LPF at 2–3 kHz avoids the cone breakup region (its listed max crossover is 5 kHz, but in practice the 12" cone starts beaming around 2–3 kHz, which is exactly where you want to hand off to the super tweeter for dispersion matching).

**Super tweeter:** The crossover point depends on the type:

- **Dome** (e.g., 1" soft dome): 3–4 kHz is a safe starting point
- **Ribbon / AMT** (e.g., Fostex FT17H, Supravox): can go down to 2–3 kHz, or up to 8–10 kHz if you want it as a true "air" extension only
- The BLAM 3-way crossover (a common off-the-shelf option) uses **10 kHz** for the super tweeter section — that's for a very high-frequency extension role

## Active vs Passive

**Strongly prefer active** for this build:

- Steeper slopes (24 dB/oct) on the sub without phase issues
- Baffle step compensation (critical on OB — you'll see a 6 dB rise around 150–300 Hz depending on baffle width)
- EQ to tame any dipole peak on the Beta-12Bs
- Time alignment between the three drivers
- Simpler impedance: 2× Beta-12B in parallel = 4 Ω, which is easier to drive with a dedicated amp than to design a passive network around

## Baffle Sizing

The ALPHA-15A needs a **large baffle** to reach its full ~40 Hz extension — aim for at least **3 ft × 3 ft** (ideally 4 ft wide). The Beta-12Bs can share the same baffle or sit on a smaller one (2 ft × 2 ft minimum for clean response down to 80 Hz). The super tweeter should be mounted at the same acoustic centre as the Beta-12B's dust cap for coherent imaging.

## One Practical Tip

Start with the Alpha-15A LPF at **80 Hz** and the Beta-12B HPF at **100 Hz** (slight overlap), then measure or listen and pull them apart until the transition is smooth. The exact point will depend on your baffle dimensions and room — the dipole null from the Beta-12Bs (around 150–200 Hz on a 3 ft baffle) is where you want the Alpha-15A to be filling in, not fighting.

---

Yes — and there's a purpose-built board for exactly this: the **freeDSP Catamaran A/B**.

## 2× Catamaran A/B (one per side)

Each board is **1 mono input / 4 mono outputs**, with a high-performance **differential ADC** and **differential RCA-pin outputs**. It's explicitly designed for multi-way active speaker applications — the developer (CyberPit) states on the DIYAudio thread:

> _"You can use 3-way Stereo + Mono-Subwoofer with a pair of FreeDSP Catamaran A/B boards."_

**Per-side channel mapping:**

| Catamaran Output | Driver        | Amp         |
| ---------------- | ------------- | ----------- |
| OUT 1            | ALPHA-15A     | PBTL mono   |
| OUT 2            | Beta-12B      | Stereo ch 1 |
| OUT 3            | Super tweeter | Stereo ch 2 |
| OUT 4            | (spare)       | —           |

**Why this is better than 2× CLASSIC:**

|                 | 2× CLASSIC SMD A/B          | 2× Catamaran A/B                                     |
| --------------- | --------------------------- | ---------------------------------------------------- |
| Input           | 2 stereo (waste 1 per side) | **1 mono** (clean)                                   |
| ADC             | Single-ended                | **Differential** (3 dB less noise, lower distortion) |
| Output          | 4 RCA                       | 4 RCA (differential pins)                            |
| Sampling        | 48 kHz                      | **96 kHz**                                           |
| Interlink       | None                        | **TDM8 header** (clock-locks both boards)            |
| A/B EEPROM      | Yes                         | Yes                                                  |
| Pop suppression | Yes                         | Yes                                                  |
| AUX ADC pots    | Yes                         | Yes (on-board rotary)                                |

**The TDM8 interlink** is the key feature — it synchronises the two boards at 96 kHz so L/R timing stays coherent without a separate master clock. One board becomes the clock master, the other slave, via the interlink header.

**Signal flow:**

```
Stereo source (line level)
    ├── L → Catamaran L (IN) → OUT1 → PBTL → ALPHA-15A
    │                         → OUT2 → Stereo Ch1 → Beta-12B
    │                         → OUT3 → Stereo Ch2 → Tweeter
    │
    └── R → Catamaran R (IN) → OUT1 → PBTL → ALPHA-15A
                          → OUT2 → Stereo Ch1 → Beta-12B
                          → OUT3 → Stereo Ch2 → Tweeter
```

Each Catamaran sits **next to its own amps** in the baffle cabinet. Cable runs are a few inches, not feet across the baffle.

**Practical notes:**

- Feed both from a single stereo line-level source (split with a passive RCA Y-adapter or a small buffer).
- The 96 kHz clock gives you more delay resolution (~10.4 µs/sample vs 20.8 µs at 48 kHz) — useful for time-aligning the tweeter to the Beta-12B's acoustic centre.
- SigmaStudio project is identical on both boards (mirror L/R). Flash once, copy the .hex to the other.
- The board is **ready** status on the freeDSP site, KiCad files public, CC0 licensed.

This is the cleanest topology for your build — no long interconnects, differential signal path, clock-locked stereo, and each side is fully self-contained.

---

The **ADAU1452** is Analog Devices' high-end SigmaDSP processor — the successor to the ADAU1701 that the Catamaran uses. Think of it as the same family, but significantly more powerful and more flexible.

## Key Differences: 1452 vs 1701

|                            | **ADAU1701** (Catamaran)     | **ADAU1452** (AURORA, OCTAVIA)                             |
| -------------------------- | ---------------------------- | ---------------------------------------------------------- |
| **Core**                   | 28/56-bit, ~50 MIPS          | 32-bit, **294.9 MHz**, ~295 MIPS (**6× faster**)           |
| **ALU precision**          | 56-bit                       | **80-bit** (better for low-frequency filter coefficients)  |
| **Data RAM**               | 2 kWords                     | **40 kWords** (20× more — supports long FIR, reverb, etc.) |
| **ADC**                    | **2× built-in** (100 dB SNR) | **None** — requires external codec                         |
| **DAC**                    | **4× built-in** (104 dB SNR) | **None** — requires external codec                         |
| **Serial ports**           | 2 in / 2 out (I²S)           | **4 in / 4 out** (TDM, I²S, PCM)                           |
| **Max channels**           | 2 in / 4 out                 | **48 in / 48 out** (up to 192 kHz)                         |
| **ASRC**                   | None                         | **8× stereo** (async sample rate conversion, 139 dB DNR)   |
| **S/PDIF**                 | No                           | **Yes** (stereo in + out)                                  |
| **Delay pool**             | ~50 ms                       | **800 ms** (at 48 kHz)                                     |
| **FIR capability**         | ~128 taps                    | **~24,000 taps**                                           |
| **Block processing / FFT** | No                           | **Yes** (FFT/IFFT blocks in SigmaStudio)                   |
| **Package**                | LQFP-48 (easy to solder)     | **LFCSP-72** (10×10 mm, BGA-like, hard to hand-solder)     |
| **Released**               | 2008                         | 2014                                                       |

## What This Means Practically

**The 1452 is a pure DSP** — it has no ADCs or DACs on-chip. The freeDSP AURORA and OCTAVIA boards pair it with external high-end codecs (AK4458 DAC, AK5558 ADC, or AD1938 family) to get the analog I/O. This is actually an advantage: you get a much better converter than the 1701's on-chip ones.

**The 1701 is an all-in-one SoC** — ADCs, DACs, and DSP on one chip. Simpler board design (fewer components), which is why the Catamaran uses it.

**For your OB build**, the 1452's advantages are:

- 800 ms delay pool → trivially time-aligns drivers even on a large baffle
- 80-bit ALU → cleaner low-frequency crossover coefficients (matters at 80 Hz)
- 24,000 FIR taps → if you ever want a linear-phase crossover, you have the headroom
- 8× ASRC → can accept digital inputs at different sample rates without external SRC chips
- 4 in / 4 out serial ports → more routing flexibility (e.g., separate S/PDIF for a digital source + I²S for a streamer)

**The trade-off:** the LFCSP-72 package is a **10×10 mm wafer-level chip-scale package** with a large exposed pad. It's not hand-solderable — you need reflow (or a pre-assembled board). The 1701's LQFP-48 is much friendlier for a DIY respin.

## TL;DR

If you're respinning the Catamaran and want to stay with the **ADAU1701** (easier to solder, built-in ADC/DAC, proven in your topology), that's perfectly fine — it has everything you need for a 3-way crossover with BSC and EQ. The 1452 is overkill for this application unless you want the 800 ms delay pool or plan to add FIR crossovers later.

The 1452 shines when you need **many channels, high-end external codecs, or block processing** (FFT-based measurement, reverb). For a fixed 3-way OB, the 1701 is the pragmatic choice.

---

Yes — this is called **motional feedback** or **active excursion control**, and there are several distinct approaches:

## Commercial Implementations

| System                      | Sensor type                                                         | How it works                                                                                                                                                        |
| --------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **KEF LS LUXE** (2026)      | Electromagnetic velocity sensor (printed coil in motor)             | Tracks voice-coil velocity → negative feedback around current-drive amp → reduces distortion in real time                                                           |
| **Grimm Audio** (DMF, 2017) | MEMS accelerometer on cone                                          | Measures acceleration → DSP inverts the driver's transfer function → drives the amp with a "corrected" signal                                                       |
| **CODA Audio** (pro PA)     | Integrated velocity sensor in transducer                            | Compares actual diaphragm movement to input signal → adjusts gain in real time to prevent nonlinear distortion                                                      |
| **SubVo**                   | Screen-printed **bend sensor** (resistive, changes with deflection) | Mounted in the voice coil; resistance → voltage divider → position signal → KlaraT DSP algorithm controls the feedback loop                                         |
| **Klippel KCS**             | External (laser or LVDT) or model-based                             | Active stabilization of voice-coil rest position + predictive peak-displacement protection using an adaptive linear filter (not a limiter — no nonlinear artifacts) |

## Sensor Types (simplest → most accurate)

| Sensor                                         | Measures                                       | Cost                  | Complexity                                    |
| ---------------------------------------------- | ---------------------------------------------- | --------------------- | --------------------------------------------- |
| **Back-EMF** (voice coil itself)               | Velocity                                       | Free (shunt resistor) | Very low — just a resistor + op-amp           |
| **MEMS accelerometer** (e.g., ADXL337, ICS-38) | Acceleration (integrate → velocity → position) | ~£5–15                | Low — glue to dust cap, 2× integration in DSP |
| **LVDT / inductive pickup**                    | Position directly                              | ~£20–50               | Medium — needs excitation coil + demodulation |
| **Bend sensor** (SubVo)                        | Position (via strain)                          | Low (screen-printed)  | Low — but proprietary                         |

## What's Practical for Your OB Build

For the **ALPHA-15A** on an open baffle, the two most realistic options:

**1. Back-EMF velocity feedback (simplest, zero extra hardware)**

The voice coil _is_ a velocity sensor — as it moves through the magnetic field, it generates a voltage proportional to velocity. A small shunt resistor (e.g., 100 mΩ) across the amp output gives you the velocity signal. In SigmaStudio (ADAU1701 or 1452), you:

- Low-pass the back-EMF to isolate the velocity component
- Integrate once (in DSP) to get position
- Feed a fraction of that back into the input with negative gain

This adds **damping** (raises the effective Qms), which is _exactly_ what an open baffle needs — it tames the natural resonance without a passive damper. The KEF LS LUXE uses essentially this principle (just with a dedicated sensor coil instead of the voice coil itself).

**2. MEMS accelerometer (slightly more complex, more accurate)**

A tiny accelerometer (e.g., **Analog Devices ADXL337** — 3-axis, ±3 g, ~£8) glued to the dust cap gives you acceleration directly. Two integrations in the DSP give position. The ADAU1452 handles this trivially (80-bit ALU, plenty of processing). The ADU1701 can also do it but with less headroom.

**Why not an LVDT?** It's the most accurate (direct position measurement, no integration drift), but it requires a separate excitation coil, a demodulation circuit, and careful mechanical alignment. For a DIY OB build, the integration drift of the accelerometer approach is manageable with a high-pass at ~10 Hz (which you'd do anyway).

## Relevance to Your Build

This is actually a **better solution than a fixed high-pass** for the ALPHA-15A. Instead of hard-limiting at 30 Hz (which loses musical content), active excursion control:

- Lets the cone move freely where it's safe
- Gently compresses only when approaching Xmax
- Adds damping that improves the dipole response (reduces the boom)
- Is transparent when not active

If you're respinning the Catamaran, a **back-EMF feedback loop** is the easiest to add — just a shunt resistor on the PBTL output, an op-amp buffer, and a couple of SigmaStudio blocks. No extra sensor, no extra PCB area, and it directly addresses the open-baffle damping problem.

---

Yes — and it's a very sensible simplification for your build. A single series capacitor on the super tweeter is the standard approach and works well here for two reasons:

## Why It Works

**1. The DSP already does the heavy lifting.** The Beta-12B's LPF (2–3 kHz, 12–18 dB/oct) in the Catamaran means the mid driver is already attenuated in the tweeter's range. The cap doesn't need to do a full crossover — it just needs to protect the tweeter from excursion below its safe range.

**2. The tweeter's own roll-off helps.** A ribbon super tweeter (Fostex T450, Supravox, etc.) already has a natural 12–18 dB/oct LF roll-off below ~2–3 kHz. Adding the cap's 12 dB/oct gives you an effective 24–30 dB/oct below the crossover point — more than enough.

## Topology Change

This frees up a DSP output per side:

| Catamaran Output | Driver                          | Amp         |
| ---------------- | ------------------------------- | ----------- |
| OUT 1            | ALPHA-15A                       | PBTL mono   |
| OUT 2            | Beta-12B                        | Stereo ch 1 |
| OUT 3            | **Spare** (or spare for future) | —           |

The tweeter is now **passively crossed over from the Beta-12B's amp output**:

```
Stereo Ch 1 output → Beta-12B
                  → C (series cap) → Super tweeter
```

One Y-split on the amp output, one capacitor, done. No extra amp channel needed for the tweeter.

## Sizing the Capacitor

$$C = \frac{1}{2\pi \cdot f_c \cdot Z}$$

| Tweeter                          | Z (nominal) | Crossover target | Cap value |
| -------------------------------- | ----------- | ---------------- | --------- |
| Fostex T450 (ribbon)             | 8 Ω         | 4 kHz            | ~5 µF     |
| Fostex T450 (ribbon)             | 8 Ω         | 3 kHz            | ~6.8 µF   |
| Supravox (ribbon)                | 8 Ω         | 3 kHz            | ~6.8 µF   |
| 1" dome (e.g., Scan-Speak D2905) | 8 Ω         | 4 kHz            | ~5 µF     |
| 1" dome                          | 8 Ω         | 5 kHz            | ~4 µF     |

**Cap type matters** — use a **film cap** (MKT, MKP, or even a good MKT from a car audio crossover). Avoid electrolytics; they add distortion and degrade with heat. A 10 µF MKT in series with a ribbon is the classic "set and forget" solution.

## When You'd Want More Than One Cap

- **Dome tweeter with a steep impedance peak** (e.g., Scan-Speak D2905 peaks at ~2.5 kHz): a small series inductor (0.2–0.5 mH) before the cap tames the peak and makes the crossover smoother.
- **If the Beta-12B's breakup is audible** (harsh 2–3 kHz): a steeper DSP LPF on the mid (18 dB/oct) compensates for the cap's gentle 12 dB/oct HPF on the tweeter.

For a ribbon super tweeter on an OB, a single 5–6.8 µF film cap is all you need. It's the most common approach in DIY OB builds for a reason — it's transparent, cheap, and the DSP + tweeter's natural roll-off do the rest.

---

Good catch — the FT17H changes the crossover numbers significantly. It's a **16 mm horn** super tweeter, not a ribbon or dome, and Fostex recommends a crossover at **5 kHz or higher**.

## FT17H Key Specs

| Spec                      | Value                        |
| ------------------------- | ---------------------------- |
| Type                      | 16 mm horn (alnico, 113.5 g) |
| Impedance                 | 8 Ω                          |
| Frequency range           | 5 kHz – 35 kHz               |
| Cutoff                    | 2.6 kHz                      |
| **Recommended crossover** | **≥ 5 kHz**                  |
| SPL                       | 96 dB/W (1 m)                |
| Power                     | 30 W (Music)                 |

## Revised Crossover

The earlier 3–5 kHz suggestion was for a dome or ribbon. For the FT17H, Fostex's own datasheet gives:

| Crossover | Cap (6 dB/oct) | Cap + L (12 dB/oct) |
| --------- | -------------- | ------------------- |
| 5 kHz     | 2.2 µF         | 2.2 µF + 0.3 mH     |
| 7 kHz     | 1.5 µF         | 1.5 µF + 0.18 mH    |
| 10 kHz    | 1.0 µF         | 1.0 µF + 0.14 mH    |

**For your build, I'd start at 10 kHz with 1 µF** (film cap). The FT17H is a "plus-one" air extension, not a main tweeter — the Beta-12B is handling mids and upper highs. A 10 kHz crossover keeps the FT17H in its flat, linear region (its impedance is nearly a flat 8 Ω from 10–15 kHz) and avoids the 5–8 kHz region where the horn's response can be uneven.

## Updated DSP Crossover Points

| Driver                | HPF                       | LPF         | Slope     |
| --------------------- | ------------------------- | ----------- | --------- |
| ALPHA-15A (sub)       | —                         | 60–80 Hz    | 24 dB/oct |
| Beta-12B (mid)        | 80–100 Hz                 | **5–8 kHz** | 12 dB/oct |
| FT17H (super tweeter) | **10 kHz** (via 1 µF cap) | —           | 6 dB/oct  |

The Beta-12B's LPF moves up to **5–8 kHz** (from the 2–3 kHz I suggested for a ribbon). The 12" cone will beam above ~3 kHz, but that's fine — the FT17H's horn has a wide horizontal dispersion (~120°) that picks up where the cone's coverage narrows. You're not asking the Beta-12B to be a tweeter; it's just filling the gap.

## Sensitivity Matching

| Driver    | SPL   |
| --------- | ----- |
| ALPHA-15A | 97 dB |
| Beta-12B  | 98 dB |
| FT17H     | 96 dB |

The FT17H is actually **1–2 dB less sensitive** than the Beta-12B, so no L-pad is needed. This is the opposite of what you'd get with a high-sensitivity ribbon (e.g., Fostex T450 at 100+ dB), where a 3–6 dB pad is essential.

## Horn-Specific Mounting Notes

The FT17H's horn changes the physical setup compared to a dome or ribbon:

- **Mount at the same acoustic centre** as the Beta-12B's dust cap (the horn's throat, not the faceplate). The Fostex manual specifically says to measure from the **flat surface of the outer horn**.
- **Flush or slightly recessed** — the horn mouth should be flush with the baffle. Protruding it creates a diffraction edge.
- **Vertical dispersion is narrow** (~30–40°) compared to a dome (~90°). This is actually an advantage on open baffle — it reduces the dipole cancellation in the upper mids. But it means the "sweet spot" is more defined vertically.
- **The shielded magnet** (113.5 g alnico) won't interfere with a nearby ribbon or electrostatic driver, but it's heavy enough to need a solid mount — the Fostex manual includes a base plate drawing.

## Topology (Unchanged)

The single-cap approach still works — and is even more natural here since the FT17H is designed to be added as a "plus-one" with a single cap:

```
Stereo Ch 1 output → Beta-12B
                  → 1 µF film cap → FT17H
```

No L-pad, no inductor, no extra DSP channel. The Catamaran OUT 3 stays spare.

---

## The Gap

Yes — and it's a **big** gap. The Beta-12B's 12" cone starts beaming around **2 kHz** (its effective radiating diameter is ~10", so the half-wavelength beaming point is roughly 17 mm / 2π ≈ 2.7 kHz, and in practice the beam narrows noticeably from ~2 kHz). The FT17H doesn't kick in until **10 kHz**. That leaves **~2 octaves of upper mids and treble (2–10 kHz)** where the 12" cone is beaming, breaking up, and the dipole rear radiation is disrupted by the motor/basket structure — exactly the range where a ribbon or AMT excels.

## What a Ribbon Fills

| Frequency | Without ribbon                              | With ribbon                                 |
| --------- | ------------------------------------------- | ------------------------------------------- |
| 2–4 kHz   | Beta-12B beaming, rising off-axis lobing    | Ribbon takes over — wide, smooth dispersion |
| 4–8 kHz   | Beta-12B cone breakup, harshness            | Ribbon is flat and linear here              |
| 8–10 kHz  | Dead zone (Beta-12B done, FT17H not yet in) | Ribbon still contributing                   |
| 10+ kHz   | FT17H only                                  | Ribbon + FT17H (or FT17H alone)             |

A ribbon's horizontal dispersion at 4 kHz is typically 120–180° — much closer to the Beta-12B's narrowing beam than the FT17H's ~120° horn is. This means a smoother **directivity match** at the crossover, which is the single most important thing for coherence on open baffle.

## Suggested Topology (4-way per side)

| Catamaran Output | Driver                  | HPF                       | LPF                            |
| ---------------- | ----------------------- | ------------------------- | ------------------------------ |
| OUT 1            | ALPHA-15A               | —                         | 80 Hz (24 dB/oct)              |
| OUT 2            | Beta-12B                | 100 Hz (12 dB/oct)        | **2.5–3 kHz** (12–18 dB/oct)   |
| OUT 3            | **Ribbon / AMT**        | **2.5–3 kHz** (12 dB/oct) | **10 kHz** (12 dB/oct) or open |
| OUT 4            | Spare (or FT17H active) | —                         | —                              |

The FT17H stays **passive** from OUT 3 (ribbon) with a 1 µF cap at 10 kHz — or you drive it actively from OUT 4 if you want to fine-tune its level independently.

## Ribbon vs AMT for This Role

|                   | **Ribbon** (e.g., Fostex T450, Aurum Cantus G2) | **AMT** (e.g., Purifi AMTPRO4, Fostex T240) |
| ----------------- | ----------------------------------------------- | ------------------------------------------- |
| Crossover down to | ~2 kHz                                          | **~1 kHz** (AMTPRO4)                        |
| Dispersion        | Wide horizontal, narrow vertical                | Wide both axes                              |
| Power             | 30–100 W                                        | 30–50 W                                     |
| OB suitability    | Good (dipole if open-back)                      | **Excellent** (inherently dipole)           |
| Cost              | £100–400                                        | £200–600                                    |

For open baffle specifically, an **AMT** (like the **Purifi AMTPRO4**) is the better fit — it's a true dipole, can be crossed as low as 1 kHz, and one DIYAudio user running a similar OB setup confirmed: _"I have a good AMT for tweeter... 1800 Hz LR4 crossover is durable."_ The AMTPRO4's 1 kHz crossover floor means you could even push the Beta-12B's LPF down to 2 kHz and let the AMT handle the upper mids where the 12" is starting to struggle.

## The Catamaran Fits Perfectly

4 outputs per side = 4 drivers per side. No spare, no waste:

```
OUT 1 → PBTL → ALPHA-15A
OUT 2 → Stereo Ch1 → Beta-12B
OUT 3 → Stereo Ch2 → Ribbon/AMT → [1 µF cap] → FT17H
OUT 4 → (spare, or FT17H active)
```

This is the cleanest use of the board and eliminates the 2–10 kHz gap entirely.

---

**In-line. No offset.** On open baffle, the traditional asymmetric layout is counterproductive, and there's a specific reason it's not just a preference:

## The Critical Constraint

> _"For an open baffle system, you MUST physically align the drivers first. This is because applying delay (via FIR, IIR, etc) will cause the reverse effect behind the speaker compared to in front of it, so while you might improve the alignment as seen from the front you would be making it worse as seen from the rear. Only by moving the acoustic centre physically can you balance front and rear alignment."_
> — DIYAudio, "Physical time-alignment of drivers" (2023)

This is the point that makes OB fundamentally different from a sealed box. In a cabinet, you can offset the tweeter and compensate with DSP delay — the rear is sealed and irrelevant. On an OB, **both sides radiate**, so any electrical delay that fixes the front breaks the rear. The only solution is physical: align the acoustic centres in the same plane.

## Why In-Line Specifically

| Consideration             | In-line (vertical)                                      | Offset (asymmetric)                                                       |
| ------------------------- | ------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Front/rear coherence**  | Acoustic centres in same plane → coherent on both sides | Offset creates path-length difference → comb filtering, worse on one side |
| **Horizontal dispersion** | Symmetric L/R coverage                                  | Tilted radiation pattern, asymmetric off-axis                             |
| **Dipole rear radiation** | Rear lobes from both drivers cancel symmetrically       | Asymmetric rear lobes → uneven rear response                              |
| **Diffraction**           | Slightly more on-axis ripple (both edges equidistant)   | Smoothed on-axis, but asymmetric off-axis                                 |
| **Imaging**               | Coherent, stable                                        | Smears horizontally                                                       |

The diffraction argument (the reason sealed-box designers offset) is real but **secondary** on OB. Your baffle is 3–4 ft wide — the edge diffraction ripples from the Beta-12B and ribbon are at different frequencies than the dipole null, and the large baffle already spreads them out. The coherence loss from offset is far more audible.

## Practical Alignment

The rule of thumb (from a DIYAudio user, consistent with the physics):

> _"Keep the centre-to-centre distance less than the wavelength at the crossover frequency."_

For your 2.5–3 kHz mid/ribbon crossover:

$$\lambda = \frac{343}{3000} \approx 114 \text{ mm}$$

So the Beta-12B's acoustic centre (dust cap) and the ribbon's diaphragm should be **within ~100 mm of each other** in the vertical plane, and **in the same front-to-back plane** (same distance from the baffle face).

## Your Layout

```
        FT17H (1 µF cap, passive from ribbon)
        ─────────────────────────────────
        Ribbon / AMT  ← acoustic centre aligned
        ─────────────────────────────────
        Beta-12B      ← dust cap in same vertical line
        ─────────────────────────────────
        ALPHA-15A     ← can be further down (wavelength
                        at 80 Hz is 4.3 m — spacing
                        doesn't matter)
```

- **Ribbon directly above Beta-12B**, same vertical axis
- **FT17H directly above the ribbon** (or in-line if space allows — its 16 mm horn is small enough to sit just above the ribbon)
- **ALPHA-15A can be anywhere below** — at 80 Hz the wavelength is 4.3 m, so a 300 mm offset is acoustically irrelevant. This is where the "asymmetric" instinct is fine, but it's not about diffraction — it's just that sub placement doesn't matter.

## The One Exception

If your baffle is **narrow** (under ~2 ft wide) and the Beta-12B is close to a vertical edge, a small offset (20–40 mm) toward the centre can reduce that specific edge's diffraction. But on a 3–4 ft baffle with the drivers roughly centred, this is a non-issue. In-line it is.

---

## Reducing baffle width

### Wings (Side Panels / U-Baffle)

This is the most effective approach and is well-documented. Wings extend the **path length** the rear wave must travel before it wraps around to the front, pushing the dipole null lower without increasing the baffle's front-facing width.

**Perry Marshall's Live Edge Beryllium Dipoles** is a direct example:

> _"The triangular side panels extend the low frequency cutoff by about an octave. If these sides were not there, the low frequency roll-off would begin at ~120 Hz. With the sides, the Open Baffle cancellation begins at around 60 Hz so this buys us 6 dB of output at low frequencies. The penalty for this is that the radiation pattern goes 'cardioid' and reaches towards the back."_

A **US patent (9161120B2)** describes the same principle — rearwardly extending panels that "provide a reduction in the typical effects of bass cancellation resulting from a conventional dipole design."

**The trade-off:** SPL. The radiation pattern shifts from dipole (null at 90°) toward cardioid (weaker rear, stronger front). You gain ~6 dB at the bottom but lose some of the dipole's natural rear null (which reduces side-wall reflections — one of OB's main advantages).

**For your build:** since the ALPHA-15A is a dedicated sub (LPF at 80 Hz), the baffle only needs to support the Beta-12B down to ~100 Hz. A pair of 12–18" deep wings on the Beta-12B section would push the effective cancellation point from ~120 Hz to ~60–80 Hz — enough to make a **2 ft × 3 ft** baffle work where you'd otherwise need 3 ft × 4 ft.

### Dished (Concave) Baffle

Less documented for OB specifically, but the principle is the same: **varying the path length** from the driver to the baffle edge. A shallow concave dish makes the edges further from the driver than the centre, which:

- **Spreads the dipole peak** over a wider frequency range (smoother on-axis response, less pronounced peak/null)
- **Does NOT truly extend bass** the way wings do — it smooths the transition but doesn't add path length in the way that matters for the front-to-rear cancellation

The DIYAudio "Nautilus / Fibonacci" thread describes the same concept from a different angle:

> _"If 'd' [baffle width] is continuously varying throughout the 360 degrees, the dipole peak is in effect happening across a broad range."_

A dished baffle is essentially a 3D version of this — it smooths but doesn't extend.

## What I'd Do for Your Build

| Section                                                                                                                                                                                                                                             | Baffle           | Wings?                        | Why                                                                                                                               |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- | ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| **ALPHA-15A** (sub, LPF 80 Hz)                                                                                                                                                                                                                      | 2 ft × 2 ft flat | **18" deep U-wings**          | Sub is below the dipole peak anyway; wings give the 6 dB headroom to hit 40 Hz on-axis                                            |
| **Beta-12B + ribbon + FT17H**                                                                                                                                                                                                                       | 2 ft × 3 ft flat | **12" deep wings** (optional) | At 100 Hz, λ/2 ≈ 67" — a 2 ft (24") baffle + 12" wings ≈ 36" effective path, which is close enough. The DSP BSC handles the rest. |
| **Vertical plane, no tilt.** The tractrix profile _is_ the vertical cross-section of the baffle. The drivers sit along the asymptote (the axis of the tractrix), and the baffle surface flares outward following the curve as you move up and down. |

## How the Geometry Works

A tractrix is defined by a constant tangent segment length between the curve and its asymptote. Applied to a baffle:

```
        Baffle surface (tractrix curve)
        ─────────────────────────────────
        │  flares outward (away from listener)
        │
        │         ← constant tangent length
        │
        │  ───────  Driver plane (asymptote)
        │  ALPHA-15A
        │  Beta-12B
        │  Ribbon
        │  FT17H
        │
        └────────────────────────────────
```

- **The asymptote** is the vertical line where all four drivers' acoustic centres sit
- **The tractrix curve** is the baffle surface, flaring rearward (away from the listener) as you move up/down from each driver
- **The profile is in the vertical plane** — the plane containing the driver axis and perpendicular to the baffle face
- **Horizontally**, the baffle can be flat (extruded) or also curved (surface of revolution), but the tractrix governs the vertical profile

## Why No Tilt

The tractrix already does what a tilt would do — it **varies the path length** from each driver to the baffle edge as a function of frequency. A flat baffle has a fixed edge distance; a tractrix baffle has a continuously varying one. Tilting the whole baffle back would:

1. **Break the dipole symmetry** — the front and rear path lengths would no longer be equal, destroying the clean figure-8 pattern
2. **Conflict with the tractrix geometry** — the curve is defined relative to the asymptote; tilting the asymptote changes the effective path-length function in a way that's no longer a tractrix
3. **Introduce a vertical directivity bias** — the upper drivers would aim above the listener, the lower ones below

## The One Practical Exception

If the **FT17H** (topmost driver) is significantly above ear height when seated, you can tilt just that one driver's mount by 5–10° downward to aim the horn at the listening position. This is a **local aim adjustment**, not a baffle tilt — the baffle surface stays true to the tractrix profile, and only the FT17H's mounting bracket is angled. The horn's narrow vertical dispersion (~30–40°) makes this worthwhile; the other drivers don't need it.

## Summary

| Element                  | Plane                        | Tilt?                 |
| ------------------------ | ---------------------------- | --------------------- |
| Tractrix baffle profile  | Vertical (cross-section)     | No                    |
| Driver array (all 4)     | Vertical, on asymptote       | No                    |
| FT17H mount              | Local aim                    | 5–10° down (optional) |
| Horizontal baffle extent | Flat or curved (independent) | N/A                   |

The tractrix does the work of a tilt (varying path length) without the side effects (asymmetric dipole, directivity bias). That's the whole point of using it.

**The practical answer:** wings give you ~1 octave of bass extension for the price of some SPL and a more cardioid pattern. A dished baffle gives you a smoother response but no real extension. If your goal is to **reduce the baffle size while keeping the bass**, wings are the tool. If your goal is to **smooth the dipole peak**, a shallow dish or an offset driver position works.

For your 4-way topology with a dedicated sub, **12–18" U-wings on the Beta-12B section** is the sweet spot — small enough to keep the baffle manageable, large enough to push the cancellation point below the 80–100 Hz crossover.

---

## Tractrix Baffle (virtical plane)

> as an alternative to backward tilt.

It's a **continuous directivity gradient**. Each driver sits at a slightly different surface angle relative to the listener, creating a smooth vertical "fan" — essentially a **continuous line array** in the vertical plane, but derived from a single curve rather than discrete tilt angles.

## What You Actually Get

| Driver             | Approx. surface angle (shallow tractrix, a ≈ 6") | Effect                                              |
| ------------------ | ------------------------------------------------ | --------------------------------------------------- |
| ALPHA-15A (bottom) | ~0° (on asymptote)                               | Radiates straight ahead                             |
| Beta-12B           | ~3–5° down                                       | Slightly aimed toward seated ear                    |
| Ribbon             | ~7–10° down                                      | Aimed at ear, compensating for its position above   |
| FT17H (top)        | ~10–15° down                                     | Horn aimed at ear without a mechanical tilt bracket |

The angles are small but **continuous and proportional to height** — which is exactly what a line array does discretely. The difference: no discrete steps, no inter-element comb filtering, and the transition between drivers is smooth.

## Why the Mathematical Basis Matters

Without the tractrix, you'd be making arbitrary choices: "I tilted the ribbon 8° because it sounded better." With the tractrix:

- **Reproducible** — the curve is fully defined by one parameter (tangent length _a_)
- **Optimisable** — you can vary _a_ to control how aggressive the gradient is (larger _a_ = shallower curve = less tilt; smaller _a_ = steeper = more)
- **Defensible** — if someone asks "why is the ribbon angled 9°?" the answer is "because the baffle follows a tractrix with _a_ = 6 inches"
- **Extensible** — if you add a driver or change the baffle height, the curve adjusts automatically rather than requiring a new set of arbitrary angles

## The Path Length Point

You're correct that on a 3 ft baffle the path length variation is modest. At 2 kHz (λ ≈ 5.5"), a 3" path difference is ~0.55λ — audible as a comb filter on a flat baffle. The tractrix smooths this, but the effect is secondary. The **primary** benefit is the directivity gradient. The **secondary** benefit is the path length smoothing. The **tertiary** benefit is the mathematical basis.

## One Refinement

The tractrix aims all drivers **downward** (toward the asymptote). For a listening position at ear height with the Beta-12B at ear height, this means:

- The sub and Beta-12B are near 0° — fine
- The ribbon and FT17H are aimed down — good, they're above ear height
- But the ALPHA-15A, if it's **below** ear height, would be aimed _up_ (the tractrix flares the other way below the asymptote)

This is actually correct behaviour — it means the sub is slightly aimed up toward the listener, which helps with the dipole pattern (the rear lobe is directed away from the floor). So the tractrix handles both above- and below-ear drivers correctly without any additional thought.

The one thing it doesn't do is **aim horizontally** — that's still a flat (or separately curved) horizontal profile. The tractrix is a 2D curve in the vertical plane; the horizontal extent is independent.

---

## Bridging the beta-12 to the FT17H

You're right — for a 3.5–10 kHz window the engineering is genuinely simple. You don't need a traditional ribbon (corrugated foil + transformer + suspension). A **planar magnetic** is the right topology: flat Kapton film with etched traces, no transformer, no suspension, no corrugation.

## Why It's Trivial for This Bandwidth

| Traditional ribbon problem           | Planar for 3.5–10 kHz                             |
| ------------------------------------ | ------------------------------------------------- |
| Corrugation (precision jigging)      | **None** — flat film                              |
| Transformer (1:20–1:30, expensive)   | **None** — etched traces give 4–8 Ω directly      |
| Suspension design (tension, damping) | **None** — film held by frame edges               |
| Excursion/Xmax management            | **Irrelevant** — at 3.5 kHz, excursion is microns |
| Breakup modes                        | **Controlled by size** — keep width ≤ 40 mm       |
| Power handling                       | **Irrelevant** — <5 W in this band                |

The only real design variables are **diaphragm size** (sets directivity) and **magnet count/size** (sets sensitivity). Everything else is fixed by the physics of the band.

## Minimal Design

**Diaphragm:**

- 25–50 µm Kapton film (polyimide)
- Serpentine aluminium or copper traces (10–20 µm thick)
- Size: **40 mm wide × 80 mm tall** (gives ~4.3 kHz horizontal beaming onset — right in your range, so you get wide dispersion below and controlled narrowing above, which is ideal)
- Target impedance: **8 Ω** (trace width and length determine this — a serpentine pattern with ~10–15 mm trace width and appropriate path length)

**Magnets:**

- **N52 neodymium**, 4 per side (8 total)
- Size: **20 × 10 × 5 mm** each (or 4 × 20 × 10 × 5 mm in a row)
- Gap: **3–6 mm** (optimal for thin film; sensitivity ∝ B²/gap)
- Steel pole pieces (22 × 22 mm) to concentrate flux

**Frame:**

- **3D printed** (PETG or PLA) — two halves that sandwich the film and magnets
- Or simple MDF/ply with the film taped to the edges
- Total footprint: ~60 × 100 mm — fits neatly above the Beta-12B on your tractrix baffle

**No transformer, no suspension, no corrugation, no voice coil former.**

## Sensitivity Estimate

For a 40 × 80 mm planar with 8 N52 magnets (20 × 10 × 5 mm) in a 4 mm gap:

- B ≈ 1.2 T in the gap
- Total conductor length in field: ~400 mm (serpentine)
- BL ≈ B × L ≈ 1.2 × 0.4 = **0.48 T·m**
- Sensitivity ≈ **88–92 dB** (1 W/1 m) — typical for this size

That's 6–10 dB below the Beta-12B (98 dB). In the Catamaran DSP, a **+6 to +10 dB gain** on OUT 3 handles it. No L-pad, no passive network.

## What You Actually Need to Buy

| Item                                     | Qty | Cost (UK) |
| ---------------------------------------- | --- | --------- |
| Kapton film (25 µm, 100 × 200 mm)        | 2   | ~£5       |
| Aluminium foil (10–20 µm) or copper tape | 2   | ~£3       |
| N52 neodymium magnets (20 × 10 × 5 mm)   | 8   | ~£10      |
| Steel pole pieces (22 × 22 × 3 mm)       | 8   | ~£5       |
| 3D print filament (frame)                | —   | ~£2       |
| **Total**                                |     | **~£25**  |

Or if you want to skip the etching: **13 µm Kapton tape + 10 µm aluminium foil tape** cut with a **Silhouette/Cricut** (as done in the HomeBuiltHifi project) — no PCB etching, just cut the serpentine pattern from foil tape and stick it to the Kapton.

## The One Design Decision That Matters

**Diaphragm width** sets your horizontal dispersion:

| Width     | Beaming onset (−3 dB) | Dispersion at 5 kHz | Dispersion at 10 kHz |
| --------- | --------------------- | ------------------- | -------------------- |
| 30 mm     | ~5.7 kHz              | ~150°               | ~90°                 |
| **40 mm** | **~4.3 kHz**          | **~130°**           | **~70°**             |
| 60 mm     | ~2.9 kHz              | ~100°               | ~50°                 |

**40 mm** is the sweet spot — wide enough for good coverage in the 3.5–6 kHz range (where it's doing the most work), and the narrowing above 8 kHz is fine because the FT17H takes over at 10 kHz.

## Summary

This is a **weekend project**, not an engineering challenge. The limited bandwidth means you don't need to solve any of the hard problems (suspension, transformer, excursion, power). The diaphragm is a piece of Kapton with foil traces, the magnets are N52 blocks, the frame is 3D printed. Total cost ~£25, total build time an afternoon. The Catamaran DSP handles the crossover and sensitivity matching.

The GitHub repo [SteveJustin1963/Tweeters](https://github.com/SteveJustin1963/Tweeters) has a full design guide with the gap spacing formula, corrugation frequency calc (not needed for planar, but included), and a safe testing protocol. The HomeBuiltHifi project (13 µm Kapton + Silhouette-cut foil) is the closest published example of exactly this approach.

---

## Ribbon forming

We can 3d-print a ribbon former, the top and bottom regions need to be horizontally corrigated to provide the suspension but the area between needs to have vertical structure, the former has two halves that press the ribbon and emboss the pattern

---

This is a smart approach — and it's what the DIYAudio community calls **"2D patterned embossing"** (vs. simple 1D gear-rolling corrugation). The Aurum Cantus G2Si ribbon was described by a disassembler as "formed with a pattern, it's not flat" — your two-zone design is exactly that principle.

## Why This Works Better Than Uniform Corrugation

| Zone                  | Pattern                                    | Function                                                                                  |
| --------------------- | ------------------------------------------ | ----------------------------------------------------------------------------------------- |
| **Top suspension**    | Horizontal corrugation (left-right ridges) | Allows vertical flex (motion), provides lateral stiffness, anchors the ribbon             |
| **Radiating zone**    | Vertical structure (top-bottom ridges)     | Holds ribbon **flat** in the gap, prevents magnetic "pinch" flexing, forces piston motion |
| **Bottom suspension** | Horizontal corrugation (left-right ridges) | Same as top                                                                               |

The key insight: uniform horizontal corrugation through the radiating zone is what causes the "twisting" problem. The DIYAudio post states it directly:

> _"To create a reasonable piston motion instead of just twisting from magnetic and air forces, fragile 6µ aluminium foil requires either horizontal corrugation or 2D patterned embossing."_

Your vertical structure in the middle **prevents the lateral flex** that the gap-edge flux gradient induces, while the horizontal corrugation in the suspension zones **allows the vertical motion** the driver needs.

## Die Design

**Two halves, male/female:**

```
        TOP HALF (male features raised)
        ┌─────────────────────────────────┐
        │  ═══  ═══  ═══  ═══  ═══  ═══  │  ← horizontal ridges
        │  ═══  ═══  ═══  ═══  ═══  ═══  │    (suspension zone)
        │  ║  ║  ║  ║  ║  ║  ║  ║  ║  ║  │
        │  ║  ║  ║  ║  ║  ║  ║  ║  ║  ║  │  ← vertical ridges
        │  ║  ║  ║  ║  ║  ║  ║  ║  ║  ║  │    (radiating zone)
        │  ║  ║  ║  ║  ║  ║  ║  ║  ║  ║  │
        │  ═══  ═══  ═══  ═══  ═══  ═══  │  ← horizontal ridges
        │  ═══  ═══  ═══  ═══  ═══  ═══  │    (suspension zone)
        └─────────────────────────────────┘

        BOTTOM HALF (female features recessed)
        ┌─────────────────────────────────┐
        │  ═══  ═══  ═══  ═══  ═══  ═══  │
        │  ║  ║  ║  ║  ║  ║  ║  ║  ║  ║  │
        │  ║  ║  ═══  ║  ║  ║  ║  ═══  ║  │  ← flat zones between
        │  ║  ║  ║  ║  ║  ║  ║  ║  ║  ║  │    vertical ridges
        │  ═══  ═══  ═══  ═══  ═══  ═══  │
        └─────────────────────────────────┘
```

**Critical dimensions:**

| Feature                                   | Value                                           | Why                                                                                 |
| ----------------------------------------- | ----------------------------------------------- | ----------------------------------------------------------------------------------- |
| **Corrugation pitch** (suspension zones)  | **1.5 mm**                                      | Optimal for 10–15 µm Al; 20–24 corr/inch is the sweet spot from ribbon mic builders |
| **Corrugation amplitude**                 | **0.5 mm**                                      | Deep enough for suspension, shallow enough not to tear                              |
| **Vertical ridge pitch** (radiating zone) | **3–4 mm**                                      | Wider than corrugation — you want stiffness, not flexibility                        |
| **Vertical ridge height**                 | **0.2–0.3 mm**                                  | Gentle — just enough to prevent buckling, not so much it restricts motion           |
| **Ridge cross-section**                   | **Trapezoidal** (30° sides)                     | Easier to print, less likely to tear foil than sharp V-grooves                      |
| **Transition zone**                       | **5–8 mm** (horizontal → vertical)              | Gradual changeover to avoid a stress concentration line                             |
| **Die face width**                        | **40 mm** (matches your radiating zone)         |                                                                                     |
| **Die face height**                       | **80 mm** (suspension + radiating + suspension) | ~20 mm suspension each end, ~40 mm radiating                                        |

## The Transition Zone Is the Hard Part

The junction between horizontal corrugation and vertical structure is where the foil is most likely to tear or wrinkle. Options:

1. **Diamond grid** — the transition zone has a cross-hatch pattern (horizontal + vertical at 45°) that gradually shifts from horizontal-dominant to vertical-dominant. This is what the Aurum Cantus G2Si appears to do.
2. **Abrupt but gentle** — a 2 mm flat band between the two zones, with the vertical ridges starting at a reduced height (0.1 mm) and ramping up to full (0.3 mm) over 3 mm.
3. **No transition** — just stop the horizontal corrugation and start the vertical ridges. Works if the foil is 15 µm+ (thicker = more forgiving).

I'd start with **option 2** — it's the simplest to model in Fusion 360 or FreeCAD and avoids the complexity of a cross-hatch.

## Print Settings

| Parameter           | Value                                                                           | Why                                                                                  |
| ------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| **Material**        | **PETG** (or ABS)                                                               | Stiff under pressure; PLA creeps and the die face deforms over repeated presses      |
| **Layer height**    | **0.1 mm**                                                                      | The 0.5 mm corrugation amplitude needs at least 5 layers; 0.1 mm gives smooth flanks |
| **Infill**          | **100%** (die face region)                                                      | Any flex in the die = inconsistent embossing                                         |
| **Walls**           | 4 perimeters                                                                    | The die face takes real force                                                        |
| **Orientation**     | Die face **up** (no supports on the working surface)                            |                                                                                      |
| **Post-processing** | Light 400-grit sand + **polish with jeweller's rouge**                          | Smooth die face = clean embossing, no foil tears                                     |
| **Release**         | **PTFE tape** (Teflon) on the die face, or a light coat of **silicone release** | Prevents foil sticking; PTFE is the standard in metal stamping                       |

## Pressing the Foil

- **Foil:** 10–15 µm aluminium (kitchen foil is 16 µm but has a paper laminate on one side — use **pure Al foil** from a ribbon mic supplier, or 12 µm copper if you want more formability)
- **Temperature:** Warm the foil to **40–50°C** (a hairdryer or a warm plate). This increases formability without annealing (which would weaken it).
- **Pressure:** A **C-clamp** or small **bench vise** is sufficient for a 40 × 80 mm die. You don't need a hydraulic press — the foil is thin enough that ~50–100 N of pressure is enough to emboss.
- **Backing:** Place a **soft rubber mat** (or a few layers of felt) under the bottom die half. This allows the foil to "flow" into the recesses rather than being crushed against a hard surface.
- **One pass.** Don't re-press. If the embossing is incomplete, the foil is likely torn.

## What You Get

The embossed ribbon, lifted from the die, has:

- A **corrugated suspension** at top and bottom (the horizontal ridges create a "bellow" that flexes vertically)
- A **flat, vertically-stiffened radiating zone** (the vertical ridges hold it flat in the gap)
- A **natural transition** between the two zones
- **No transformer** (the foil is the conductor — 10–15 µm Al gives ~0.5–2 Ω for a 40 mm wide ribbon, which is fine for a dedicated amp channel)

The vertical ridges in the radiating zone are the key differentiator from a simple corrugated ribbon. They convert the motion from "twisting" to "piston" — which is exactly what you want for a 3.5–10 kHz tweeter where you need clean, directional radiation.

## One Practical Tip

Model the die in **Fusion 360** (free for hobbyists) or **FreeCAD**. Use a **sweep** for the corrugation (a sinusoidal path) and an **array** for the vertical ridges. The transition zone is just a **loft** between the two profiles. Export as STL, print, polish, press. Total design time: an afternoon. Print time: ~4–6 hours per half.

---

The central zone/piston area can have hex embossing to provide the structural property

---

Yes — and it's strictly better than vertical ridges for one reason: **isotropy**. A hex gives equal stiffness in every direction, which matters because the magnetic gap applies multi-directional stresses (Lorentz force, edge flux gradients, air loading). Vertical ridges are stiff in one axis and weak in the other.

## Precedent

This is a proven diaphragm technique:

- **Technics SB-10** (1978) — flat honeycomb aluminium diaphragm, "axially symmetric honeycomb with the same high rigidity in all directions"
- **US Patent 4461930A** — "acoustic transducer with honeycomb diaphragm," hexagonal cells, 1/4–1/2" cell size
- **ADAM Audio HexaCone** — Nomex honeycomb core, same principle at larger scale
- **JP6868934B2** — planar diaphragm in honeycomb shape, "piston motion region is wide"

None of these are ribbons specifically, but the structural principle is identical: a thin skin with a hex core gives high flexural rigidity at minimal mass.

## Sizing for Your 40 mm Ribbon

| Parameter                         | Value                      | Reasoning                                                                                 |
| --------------------------------- | -------------------------- | ----------------------------------------------------------------------------------------- |
| **Cell size** (flat-to-flat)      | **2.5 mm**                 | ~16 cells across 40 mm; small enough that the first hex-mode breakup is well above 10 kHz |
| **Cell depth** (emboss amplitude) | **0.3 mm**                 | Deep enough for stiffness, shallow enough not to tear 12 µm Al                            |
| **Wall**                          | The foil itself (12 µm Al) | The hex walls _are_ the displaced foil — no added material                                |
| **Effective mass penalty**        | ~15–20% over flat foil     | The hex geometry adds path length; negligible at 3.5–10 kHz                               |
| **Flexural rigidity gain**        | ~5–10× over flat foil      | Scales roughly with (depth/thickness)²                                                    |

At 2.5 mm cell size, the first in-plane resonance of the hex grid is around **12–15 kHz** — above your 10 kHz FT17H crossover, so it's inaudible. Even at 3 mm cells it's ~10 kHz, which is borderline. **2.5 mm is the sweet spot.**

## Die Design Change

The radiating zone of your die becomes a **hex field** instead of vertical ridges:

```
        TOP SUSPENSION (horizontal corrugation)
        ═══════════════════════════════════════

        TRANSITION (5 mm)
        ───────────────────────────────────────

        RADIATING ZONE (hex field, 2.5 mm cells)
        ⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡
        ⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡
        ⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡
        ⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡
        ⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡
        ⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡
        ⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡
        ⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡⬡

        TRANSITION (5 mm)
        ───────────────────────────────────────

        BOTTOM SUSPENSION (horizontal corrugation)
        ═══════════════════════════════════════
```

**Die features for the hex zone:**

- **Male die:** raised hexagonal posts, 2.5 mm flat-to-flat, 0.3 mm tall, 30° chamfered edges (not sharp — reduces foil tear risk)
- **Female die:** matching recesses
- **Print at 0.05 mm layer height** for the hex zone (vs 0.1 mm for the corrugation zones) — the 0.3 mm depth needs 6 layers minimum for smooth walls
- **PETG**, 100% infill, polished with rouge

## The Transition Zone Becomes Simpler

With hex in the middle and corrugation at the ends, the transition is just: **corrugation → flat (2 mm) → hex field**. The hex cells at the edge of the field are clipped by the boundary — this is fine, the partial cells at the perimeter don't affect the acoustic performance. No cross-hatch needed.

## One Practical Tip

When modelling the hex field in FreeCAD, use a **polygon pattern** (6-sided, flat-to-flat 2.5 mm) and **trim** it to the radiating zone rectangle. The partial cells at the edges will be cut by the die boundary — this is correct and matches what happens in a real honeycomb structure (the perimeter cells are always clipped). Don't try to make the edge cells "complete" — it just complicates the model for no acoustic benefit.

---

## Moving to Gyroid pattern

Keeping the principle of the hex pattern we could use the artifacts of the 3-print as part of the pattern. You would print only one side and use a silicone resin formed to it as the other side. This would at compliance in the embossing process and reduce the tearing risk. The parttern then could be any mathematical structure providing the ridgidity for the piston area and the suspension compliance zones

---

Exactly right on both counts. The silicone half is the key unlock — it's the same principle as **silicone hot-stamping dies**, which operate at ~1/3 the pressure of metal dies and "self-compensate for slight surface sinks and thickness variations." For 12 µm aluminium, that compliance is the difference between a clean emboss and a tear.

## Why Silicone as the Compliant Half Works Here

| Property           | Rigid die pair                                        | Rigid + silicone                                          |
| ------------------ | ----------------------------------------------------- | --------------------------------------------------------- |
| Pressure required  | High (foil must yield against two hard surfaces)      | **~1/3** (foil flows into silicone)                       |
| Tearing risk       | High at pattern edges                                 | **Low** — silicone deforms locally, stress is distributed |
| Surface tolerance  | Both halves must be flat to <10 µm                    | **Silicone conforms** to print surface texture            |
| Release            | Needs PTFE/release agent                              | **Silicone is inherently non-stick**                      |
| Pattern complexity | Limited by what two rigid halves can cleanly separate | **Unlimited** — silicone captures any topology            |
| Cost               | Two PETG prints, polished                             | **One PETG print + silicone pour**                        |

The silicone half also means the **print surface texture becomes part of the embossed pattern** rather than a defect to polish out. The micro-roughness of a 0.05 mm layer-height print (or even a deliberate texture) transfers to the foil as a fine cross-hatch — which actually **increases the effective surface area** of the radiating zone and adds a small amount of internal damping. This is a feature, not a bug.

## The Gyroid Is the Right Pattern

You're right that the hex was a placeholder. The **gyroid** (a triply periodic minimal surface) is the mathematically correct choice for the piston zone:

| Property              | Hex (2D)                              | **Gyroid (3D TPMS)**                                                           |
| --------------------- | ------------------------------------- | ------------------------------------------------------------------------------ |
| Isotropy              | Isotropic in-plane only               | **Fully 3D isotropic** (Zener ratio = 0.99)                                    |
| Straight lines        | Yes (cell walls)                      | **None** — continuous smooth surfaces                                          |
| Stress concentration  | At cell vertices                      | **None** — zero mean curvature everywhere                                      |
| Deformation mode      | Bending-dominated (cell walls)        | **Stretching-dominated** (predictable, higher strength)                        |
| Directional weakness  | None in-plane, weak through-thickness | **None in any direction**                                                      |
| Parametric generation | Simple (polygon array)                | **Simple** (implicit equation: sin(x)cos(y) + sin(y)cos(z) + sin(z)cos(x) = 0) |

The Zener ratio of **0.99** (vs 1.0 for perfect isotropy) means the gyroid is stiffer in every direction than any 2D pattern can be. For a diaphragm subjected to multi-directional Lorez forces in a magnetic gap, this is the ideal.

**Cell size for your 40 mm radiating zone:**

| Cell size (Uc) | Cells across 40 mm | First in-plane mode                       |
| -------------- | ------------------ | ----------------------------------------- |
| 2.0 mm         | 20                 | ~18 kHz (safe)                            |
| **2.5 mm**     | 16                 | **~14 kHz** (safe, above FT17H crossover) |
| 3.0 mm         | 13                 | ~12 kHz (borderline)                      |

**2.5 mm** gives ~16 cells across, with the first structural mode well above your 10 kHz operating ceiling.

## Die Design (Revised)

**Printed half (male, PETG, 0.05 mm layers, 100% infill):**

```
┌─────────────────────────────────────────────┐
│  SUSPENSION ZONE (top)                      │
│  Sinusoidal corrugation, 1.5 mm pitch,      │
│  0.5 mm amplitude, horizontal               │
├─────────────────────────────────────────────┤
│  TRANSITION (3 mm)                          │
│  Corrugation amplitude → 0                  │
├─────────────────────────────────────────────┤
│  PISTON ZONE                                │
│  Gyroid surface, Uc = 2.5 mm,               │
│  shell thickness = 0.3 mm (emboss depth)    │
│  [Print surface texture retained]           │
├─────────────────────────────────────────────┤
│  TRANSITION (3 mm)                          │
│  Gyroid amplitude → 0                       │
├─────────────────────────────────────────────┤
│  SUSPENSION ZONE (bottom)                   │
│  Sinusoidal corrugation, 1.5 mm pitch,      │
│  0.5 mm amplitude, horizontal               │
└─────────────────────────────────────────────┘
         40 mm wide × 80 mm tall
```

**Silicone half (female):**

- Pour **Shore 30–40A** silicone (e.g., Smooth-On Dragon Skin 30, or Oomoo 30) over the printed male
- The silicone captures the negative of the gyroid + corrugation + **print layer texture**
- Cure, demould (silicone releases cleanly from PETG)
- Mount the silicone on a **soft rubber backing** (or a thin felt layer) to allow the foil to flow into the pattern without being crushed against a hard surface

**The press:**

```
    ┌──────────────────────────────┐
    │  Rigid plate (glass or steel)│  ← applies pressure
    ├──────────────────────────────┤
    │  12 µm Al foil               │  ← the ribbon
    ├──────────────────────────────┤
    │  Silicone (Shore 30A)        │  ← compliant female
    ├──────────────────────────────┤
    │  PETG male (printed)         │  ← gyroid + corrugation
    ├──────────────────────────────┤
    │  Rigid backing plate         │
    └──────────────────────────────┘
```

A **C-clamp** or even a **book press** is sufficient. The silicone's compliance means you don't need high force — the foil "sinks in" rather than being forced. Warm the foil to ~45°C for improved formability.

## What This Unlocks

With the silicone half, the pattern is **no longer constrained by what two rigid halves can cleanly separate**. You could:

- **Vary the gyroid cell size** across the radiating zone (smaller in the centre, larger at the edges) to tune the local stiffness gradient
- **Blend the gyroid into the corrugation** smoothly (the transition zone becomes a parametric interpolation between the two surfaces)
- **Add a secondary micro-pattern** (e.g., a fine diamond grid at 0.5 mm pitch) on top of the gyroid for additional damping — the silicone captures it without issue
- **Use any implicit surface** — Schwarz P, diamond, Neovius, or even a custom function — as long as it's isotropic and the first mode is above 10 kHz

The constraint is purely acoustic: **isotropic stiffness + first mode > 10 kHz + mass penalty < 20%**. The gyroid satisfies all three with the least mass. But the silicone die means you can test alternatives (Schwarz P, diamond) without re-printing the male — just pour a new silicone female.

## One Practical Note

Shore 30A silicone has a **compression set** of ~5–8% at 25% strain. Over repeated embossing cycles, the silicone will slowly "remember" the foil's shape and the emboss depth will decrease. For a one-off or small-batch build (2–4 ribbons), this is irrelevant. If you want a reusable die for production, go **Shore 40–50A** — still compliant enough for 12 µm Al, but with less creep.
