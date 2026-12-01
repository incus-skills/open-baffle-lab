The microphone is only needed **during the measurement phase**, not during playback. The typical workflow is:

**1. Measure (offline, one-time or periodic)**

- Use a calibrated measurement mic (e.g. UMIK-1) connected to your **computer's sound card** — it does _not_ connect to the DSP.
- Play a sweep/sine through your speakers and record the response with software like **REW** (Room EQ Wizard, free).
- REW (or similar) computes the inverse response as FIR coefficients.

**2. Load filters into the DSP**

- Export the FIR coefficients as a text file from REW.
- Load them into a **FIR block** in SigmaStudio (Table Editor → Load table values).
- Compile and write the program to the DSP. The coefficients are baked into the program image.

**3. Playback (real-time)**

- Audio source → codec → DSP (FIR room correction + crossover + EQ) → codec → balanced line driver → amps.
- The mic is not in the signal path.

**Practical filter size:**
Room correction FIRs are typically **1024–8192 taps** per channel. The ADAU1452's 40K data words are shared between coefficients and delay lines, so you realistically get ~**4,000–10,000 taps per channel** while still having room for biquad EQ and crossover. The ADAU1466's 80K gives you more headroom if you want longer filters or more channels.

**If you want to update filters at runtime** (e.g. switch between multiple measurement positions), you can write new coefficients over **I2C/SPI** using safeload — this is how projects like the HiFiBerry DSP implement it. But for a fixed room correction setup, baking them into the program is simpler.

---
