# Project progress trace

This file is a chronological navigation and continuity record. It is not a substitute for technical documents, issue history or Git history. Append new entries; do not rewrite earlier entries to make the history appear more conclusive.

## 2026-12-01 — Repository initialisation

### Work undertaken

- Established the `incus-skills/open-baffle-lab` repository.
- Added the initial project overview and continuity conventions.
- Recorded the three-way driver concept and staged amplification direction.
- Preserved the origin and scope of the ribbon-tweeter contingency investigation.

### Findings and boundaries

- The local working directory reported by the user, `/var/tmp/open-baffle-lab`, was not mounted or accessible in this session. Its contents have therefore not been migrated or independently inventoried.
- The supplied baffle-geometry note contains a mixture of physical principles, simplified estimates, attributed claims and design recommendations. These need to be separated and tested before they become design constraints.
- The actual physical baffle arrangement and driver layout remain unspecified.

### State changes

- Repository continuity files and initial design-context documents created.
- No acoustic, electrical or mechanical design parameters accepted or changed.
- No simulation or measurement result claimed.

### Outstanding work

- Inventory and migrate the user's existing notes and reference material.
- Review the dipole response and finite-baffle claims in the inherited baffle note.
- Establish whether the drivers share one baffle or occupy separate baffles.
- Define candidate geometry and measurement/simulation conditions.
- Characterise the Beta-12LTA/FT17H transition before deciding whether an alternative tweeter is needed.

### Resume from

- [#1 — Investigate baffle geometry and dipole response](https://github.com/incus-skills/open-baffle-lab/issues/1)
- [#2 — Inventory and migrate the existing research corpus](https://github.com/incus-skills/open-baffle-lab/issues/2)
- [#3 — Characterise Beta-12LTA to FT17H integration](https://github.com/incus-skills/open-baffle-lab/issues/3)

### Relevant documents

- `AGENTS.md`
- `PROJECT-STATE.md`
- `docs/design/three-way-open-baffle.md`
- `docs/design/baffle-geometry.md`


## 2026-12-01 — Initial continuous-baffle modelling baseline

### New project definition

- The initial complete-system model uses one continuous baffle carrying the Alpha-15A, Beta-12LTA and FT17H.
- The first bass comparison is a flat open-baffle Alpha-15A against a slot-loaded bass variant integrated with the continuous-baffle arrangement.
- The slot-loading topology and geometry remain undefined; no SLOB/ripole/U-frame/H-frame assumptions or dimensions are imported by default.
- Separate baffles and an Alpha-15A H-frame are deferred alternative implementations.

### Work undertaken

- Updated the project-state and three-way system documents to reflect the selected modelling baseline.
- Added a model-baseline document defining comparison cases, modelling sequence, required outputs and unresolved parameters.
- Reframed issue #1 around the continuous-baffle reference and controlled bass-loading comparison.

### Boundaries

- No dimensions, driver coordinates, slot geometry, crossover targets or component values have been selected.
- The historical H-frame/SLOB and T-Bass notes remain research material; their quantitative claims require source and model review before use.
- No simulation or measurement has yet been performed.

### Resume from

Define candidate continuous-baffle dimensions and driver coordinates, then specify the slot-loading topology sufficiently to create a second geometry. Verify solver capability before interpreting results.

### Source-data discrepancy found

- The historical slot-loading note bases its Alpha-15A slot-area rule on Sd ≈ 600 cm² and Xmax ≈ 5 mm.
- The repository's Alpha-15A parameter note lists Sd = 856 cm² and one-way Xmax = 3.8 mm.
- The historical 150–225 cm² slot-area range therefore does not represent one-quarter to one-third of the listed Sd. It is flagged in the model-baseline document and must not be reused without source reconciliation.

### Modelling tool review

- Reviewed the published ElectroacouPy handbook. Its LEM/BEM split, exterior-radiation focus, diffraction evaluation, multi-radiator surface grouping and polar/pressure-field outputs make it a plausible candidate for the flat-baffle model.
- The handbook does not establish correct two-sided open-baffle diaphragm radiation or coupled slot/cavity behaviour for this project. Structural analysis and acoustic interfaces between domains are documented limitations.
- Added a validation-gate assessment. No software was installed and no simulation was run.

### Published geometry reference located

- Martin J. King's revised Part 1 paper documents a 20 in × 38 in baffle with the Alpha-15A centre 10 in above the bottom edge and a Fostex FE103E at 32 in, offset 2 in from centre.
- Recorded this as a reproducible reference geometry only. It is a two-way FE103E/Alpha-15A design and is not adopted as the three-way layout; the Beta-12LTA and FT17H require a new driver-position study.
