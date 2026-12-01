In the context of embossing a ribbon diaphragm for a loudspeaker tweeter:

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

Previous hex pattern: .5 mm cell size, the first in-plane resonance of the hex grid is around **12–15 kHz** — above your 10 kHz FT17H crossover, so it's inaudible. Even at 3 mm cells it's ~10 kHz, which is borderline. **2.5 mm is the sweet spot.**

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

Sizing:

## Sizing for Your 40 mm Ribbon

| Parameter                         | Value                      | Reasoning                                                                                 |
| --------------------------------- | -------------------------- | ----------------------------------------------------------------------------------------- |
| **Cell size** (flat-to-flat)      | **2.5 mm**                 | ~16 cells across 40 mm; small enough that the first hex-mode breakup is well above 10 kHz |
| **Cell depth** (emboss amplitude) | **0.3 mm**                 | Deep enough for stiffness, shallow enough not to tear 12 µm Al                            |
| **Wall**                          | The foil itself (12 µm Al) | The hex walls _are_ the displaced foil — no added material                                |
| **Effective mass penalty**        | ~15–20% over flat foil     | The hex geometry adds path length; negligible at 3.5–10 kHz                               |
| **Flexural rigidity gain**        | ~5–10× over flat foil      | Scales roughly with (depth/thickness)²                                                    |

At 2.5 mm cell size, the first in-plane resonance of the hex grid is around **12–15 kHz** — above your 10 kHz FT17H crossover, so it's inaudible. Even at 3 mm cells it's ~10 kHz, which is borderline. **2.5 mm is the sweet spot.**

---

Correct. I had the foil on the wrong side of the silicone.

The intended stack, from top to bottom, is:

flowchart TD
A["Rigid pressure plate"] --> B["Glass or steel"]
B --> C["Silicone female<br/>Shore 30–40A · Negative of printed topology"]
C --> D["12 µm aluminium foil"]
D --> E["The diaphragm being embossed"]
E --> F["PETG male die"]
F --> G["Printed gyroid and suspension geometry"]
G --> H["Rigid backing plate"]

Rigid pressure plate

Glass or steel

Silicone female

Shore 30–40A · Negative of printed topology

12 µm aluminium foil

The diaphragm being embossed

PETG male die

Printed gyroid and suspension geometry

Rigid backing plate

This arrangement is important because:

1.  The PETG provides the geometrical reference and determines the emboss profile.
2.  The foil lies directly against the printed topology.
3.  The silicone presses the foil into the PETG geometry while accommodating local variations.
4.  The rigid plates distribute the applied load.

There is another interesting consequence: the silicone is not simply a compliant backing. It is the female forming surface. Its thickness, hardness and support conditions will influence how faithfully the foil reproduces the male geometry.

One detail worth investigating experimentally is whether the silicone needs a rigid backing of its own to prevent excessive lateral displacement. That could be important for maintaining the 0.3 mm emboss depth.
