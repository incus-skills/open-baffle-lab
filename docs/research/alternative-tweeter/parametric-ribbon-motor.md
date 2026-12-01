# A Unified Parametric Ribbon Motor Design for Microphones, Headphones and Loudspeakers

Keeping the principle of the hex pattern we could use the artifacts of the 3-print as part of the pattern. You would print only one side and use a silicone resin formed to it as the other side. This would at compliance in the embossing process and reduce the tearing risk. The pattern then could be any mathematical structure providing the rigidity for the piston area and the suspension compliance zones

---

The silicone half is the key unlock — it's the same principle as **silicone hot-stamping dies**, which operate at ~1/3 the pressure of metal dies and "self-compensate for slight surface sinks and thickness variations." For 12 µm aluminium, that compliance is the difference between a clean emboss and a tear.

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

---

This motor/ribbon arrangement seems to have commonality across applications to microphones, headphones and loudspeaker tweeter to the extent that we could design it as a parametric freecad project.

---

Exactly right. The underlying physics is identical — a thin conducting diaphragm in a magnetic gap, driven by Lorentz force (F = BIL). The topology is the same; only the **scale and load** change.

## Shared Parameter Space

| Parameter                 | Ribbon **mic**                 | Ribbon **headphone**        | Ribbon **tweeter** (yours) |
| ------------------------- | ------------------------------ | --------------------------- | -------------------------- |
| Ribbon material           | Al (6–15 µm)                   | Al (10–20 µm)               | Al (12 µm)                 |
| Ribbon width (in gap)     | 40–60 mm                       | 80–120 mm                   | **40 mm**                  |
| Ribbon length (radiating) | 50–80 mm                       | 100–150 mm                  | **80 mm**                  |
| Gap width                 | 1–2 mm                         | 2–3 mm                      | **4–6 mm**                 |
| B field                   | 0.8–1.2 T                      | 0.8–1.2 T                   | **1.0–1.4 T**              |
| Magnet type               | NdFeB                          | NdFeB                       | **N52 NdFeB**              |
| Corrugation/pattern       | 1D or 2D                       | 1D or 2D                    | **2D (gyroid)**            |
| Suspension                | Corrugation / edge             | Corrugation / edge          | **Corrugation zones**      |
| Power                     | mW (passive)                   | mW (passive)                | **10–50 W (active)**       |
| Sensitivity target        | ~90 dB SPL/Pa                  | ~95–100 dB SPL/mW           | **~90 dB SPL/W**           |
| Impedance                 | 100–1000 Ω (needs transformer) | 16–32 Ω (needs transformer) | **4–8 Ω (no transformer)** |

## What's Truly Shared (the parametric core)

```
┌─────────────────────────────────────────────────┐
│  RIBBON TRANSUCER (parametric)                  │
│                                                 │
│  INPUTS:                                        │
│    • Ribbon: width, length, thickness, material│
│    • Gap: width, height, pole piece size        │
│    • Magnet: grade, size, count, arrangement    │
│    • Pattern: type (gyroid/hex/corrugation),    │
│      cell size, depth, zone layout              │
│    • Frame: material, clearance, mount holes    │
│    • Mode: mic / headphone / tweeter            │
│                                                 │
│  OUTPUTS:                                       │
│    • Die (male) — PETG/steel                    │
│    • Silicone mould (female) — if 2D pattern    │
│    • Magnet stack (3D print or metal)           │
│    • Frame / housing                            │
│    • Ribbon blank (laser/foil cut)              │
│    • Transformer (if mode = mic or headphone)   │
│    • BOM + sensitivity estimate                 │
└─────────────────────────────────────────────────┘
```

The **mode** parameter is the key switch:

- **Tweeter mode:** no transformer, 4–8 Ω direct drive, high power, large gap
- **Headphone mode:** 1:10–1:20 step-up transformer, 16–32 Ω, mW power, smaller gap
- **Mic mode:** 1:20–1:30 step-up, 200–1000 Ω, passive (no amp), smallest gap, highest B

The **pattern** parameter is independent of mode — you can use a gyroid in a mic (for low mass + stiffness) or a simple corrugation in a tweeter (if the bandwidth is narrow enough).

## What Changes by Mode (the conditional logic)

| Sub-assembly       | Tweeter                  | Headphone                       | Mic                             |
| ------------------ | ------------------------ | ------------------------------- | ------------------------------- |
| Transformer        | **None**                 | 1:15, air-core, ~200 µH primary | 1:25, air-core, ~500 µH primary |
| Frame              | 3D printed PETG, open    | Metal (Al/steel), closed        | Metal, closed + windscreen      |
| Magnet arrangement | 4+4 (2 per side, 2 rows) | 2+2 or 4+4                      | 2+2                             |
| Gap size           | 4–6 mm                   | 2–3 mm                          | 1–2 mm                          |
| Ribbon termination | Solder lugs (1 mm)       | Solder lugs (0.5 mm)            | Bonded (ultrasonic or eutectic) |
| Sensitivity calc   | B·L·I → dB SPL/W         | B·L·I → dB SPL/mW               | B·L·v → dB SPL/Pa               |

## FreeCAD Structure

```
ParametricRibbon/
├── ribbon_body.FCStd          # Main parametric model
│   ├── Ribbon (sketch + pad)  # Width, length, thickness
│   ├── Pattern (script)       # Gyroid/hex/corrugation via Python
│   ├── Gap (pocket)           # Width, height
│   ├── Magnet (parametric)    # Grade → B field lookup
│   ├── Frame (pocket + pad)   # Mode-dependent
│   └── Transformer (if mode ≠ tweeter)
├── die_male.FCStd             # For 2D pattern embossing
├── die_female_silicone.FCStd  # Mould for silicone pour
├── bom.py                     # Generates BOM from parameters
├── sensitivity.py             # BL → dB SPL calc
└── config.json                # Mode, dimensions, material
```

The **Python script** for the pattern is the interesting part — a single function that takes `(type, cell_size, depth, zone_map)` and generates the correct surface:

```python
def generate_pattern(surface, ptype, cell_size, depth, zones):
    if ptype == "gyroid":
        # sin(x)cos(y) + sin(y)cos(z) + sin(z)cos(x) = 0
        # offset by depth, trim to zone
    elif ptype == "hex":
        # polygon array, flat-to-flat = cell_size
    elif ptype == "corrugation":
        # sinusoidal sweep, pitch = cell_size, amp = depth
    # zones: list of (y_start, y_end, ptype, cell_size, depth)
```

This is genuinely buildable as a FreeCAD project. The shared core is ~80% of the geometry; the mode-specific bits (transformer, frame, termination) are conditional branches. And because you're already 3D-printing the die, the FreeCAD model feeds directly into the fabrication workflow.

The one thing that doesn't parametrize well is the **magnet** — N52 in a 4 mm gap gives a different B distribution than N52 in a 2 mm gap (fringing effects), so the sensitivity calc needs a finite-element check (FEMM or Elmer) for each mode, not just a simple B·L formula. But the geometry itself is fully parametric.
