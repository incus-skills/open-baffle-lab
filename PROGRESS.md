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

## 2026-12-01 — Resource index and diagram-policy adoption

### Work undertaken

- Reworked the existing `docs/resources.md` into a structured external-resource index, preserving its listed destinations while correcting Markdown, grouping references by purpose and adding provenance and executable-download cautions.
- Added the resource index to the README navigation.
- Adopted Diagram Policy revision 2.2 for diagrams authored or maintained in this repository, with the exact upstream policy and companion skill revisions pinned in `AGENTS.md`.
- Clarified that the policy governs diagram authoring and validation; it does not make diagrams authoritative over evidence or design decisions.

### Findings and boundaries

- Resource destinations were retained from the existing notes; their current availability, integrity, version and technical suitability were not independently verified during this change.
- The zero-byte file `docs/research/alternative-tweeter/gyroid-ribbon-press.md` remains untouched. Its intended content cannot be recovered from the repository state inspected here, so no replacement text was invented.
- No third-party downloads were added to the repository.
- No engineering conclusions, design parameters or system decisions were changed.

### Resume from

- Review the resource links and establish source/version records for any references used in active investigations.
- Recover or recreate the intended content for `gyroid-ribbon-press.md` from the original source material.
- Apply the adopted diagram policy when the first substantive project diagrams are authored.
