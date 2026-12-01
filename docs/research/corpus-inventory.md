# Research corpus inventory

_Last inspected: 2026-12-01_  
_Repository revision inspected: `fc1ca72ee2cb08727c7756339932ee9f0b9189b9` (main)_

## Scope and limitations

This is an inventory of the material visible in the Git repository at the revision above, compared with the working-directory inventory previously supplied by the user. It is not a file-by-file audit of the original `/var/tmp/open-baffle-lab` directory: that directory was not accessible to the session, and the original local files cannot be compared byte-for-byte.

The inventory records repository presence and apparent subject matter. It does not establish authorship, source provenance, technical correctness, licence status or completeness. Those require review of the source files and, where possible, their original context.

## Material present in the repository

### Project continuity and design records

| Path | Inventory note |
|---|---|
| `README.md` | Project overview and navigation |
| `AGENTS.md` | Contributor and AI-agent working conventions |
| `PROJECT-STATE.md` | Current system concept, constraints and uncertainties |
| `PROGRESS.md` | Chronological continuity record |
| `CHANGELOG.md` | Durable repository changes |
| `docs/design/three-way-open-baffle.md` | Current three-way system concept |
| `docs/design/baffle-geometry.md` | Reworked baffle-geometry investigation record |
| `templates/investigation.md` | Investigation template |

### General open-baffle, geometry and crossover notes

| Path | Inventory note |
|---|---|
| `docs/openbaffle.md` | Large general open-baffle working note |
| `docs/baffle-geometry.md` | Inherited baffle-geometry note; contains claims not yet technically validated |
| `docs/classic-3way-openbaffle.md` | Three-way system and crossover working note |
| `docs/crossover-considerations.md` | Crossover considerations |
| `docs/crossover_passive_to_active.md` | Passive-to-active development notes |
| `docs/active-crossover_room-correction.md` | Active crossover and room-correction notes |
| `docs/h-frame_vs_slot-loading.md` | H-frame and slot-loading comparison |
| `docs/hinged-wings.md` | Hinged baffle-wing concept |
| `docs/frame-damping.md` | Frame damping notes |
| `docs/supertweeter.md` | Supertweeter notes |
| `docs/t-bass_alpha-15a.md` | T-Bass / Alpha-15A investigation notes |

### Driver and transducer notes

| Path | Inventory note |
|---|---|
| `docs/eminence_alpha-15a_TS.md` | Alpha-15A T/S parameter notes |
| `docs/eminence_beta-12lta_TS.md` | Beta-12LTA T/S parameter notes |
| `docs/phase-plug.md` | Phase-plug and dust-cap modification discussion |
| `docs/rear-driver-mounting.md` | Rear-mounting discussion |
| `docs/research/treatments/EnABL_mod.md` | EnABL treatment notes; contains process descriptions and claims requiring provenance/technical review |\n| `docs/research/treatments/whizzer-doping.md` | Damar treatment discussion for the Beta-12LTA whizzer; claims and suggested procedure require source verification |
| `docs/research/alternative-tweeter/ribbon-tweeter-rationale.md` | Scope and rationale for the alternative-tweeter contingency |
| `docs/research/alternative-tweeter/gyroid-ribbon-press.md` | Ribbon diaphragm pressing and die concept; substantial AI-assisted discussion includes quantitative claims that are not independently validated in the note |
| `docs/research/alternative-tweeter/gyroid-ribbon-press.png` | Image associated by filename with the ribbon-press investigation |
| `docs/research/alternative-tweeter/parametric-ribbon-motor.md` | Exploratory parametric ribbon-motor concept |

### External resource index

| Path | Inventory note |
|---|---|
| `docs/resources.md` | External research and software links; being structured in PR #4 |

## Relationships and review flags

1. **Two baffle-geometry documents are present.** `docs/baffle-geometry.md` preserves the inherited working note. `docs/design/baffle-geometry.md` is the more cautious investigation record. They should not be silently merged or treated as equivalent: the former contains specific claims about fixed dipole peaks/nulls and automatic crossover-slope contribution that the latter explicitly leaves unvalidated.
2. **The ribbon-press note is now populated.** Its contents describe a proposed silicone/PETG embossing arrangement and patterned diaphragm concepts. Quantitative assertions about isotropy, resonance, stress, mass and forming pressure are not accompanied by adequate traceable evidence in the note; treat them as hypotheses, not established material or acoustic properties.
3. **Some notes are conversational in form and have no explicit provenance record.** This applies in particular to the treatment, phase-plug and rear-mounting discussions. They should be treated as historical working material, not as validated technical references.
4. **The parametric ribbon-motor note contains quantitative design assertions without traceable supporting references in the note itself.** Keep it exploratory until the underlying claims are sourced or tested.
5. **The treatment note is named `treatments` without a file extension.** Confirm the intended filename and provenance before renaming it.
6. **Driver parameter notes are present, but this inventory does not verify them against the corresponding manufacturer datasheets or independent measurements.**

## Items reported in the original working-directory inventory but not present as such in this repository snapshot

The following items were in the user-supplied local inventory and were not found at corresponding paths in the inspected Git tree. Their absence here does not imply that they were intentionally excluded or are no longer needed.

### Notes whose content still needs reconciliation

- `EnABL_mod.md`
- `whizzer-doping.md`
- The original written content of `gyroid-ribbon-press.md` (the repository copy is empty)

The current `docs/research/treatments` note may overlap with whizzer-treatment material, but its relationship to `whizzer-doping.md` and `EnABL_mod.md` is not established.

### Driver datasheets and reference publications

- `resources/datasheets/Eminence_ALPHA-15A.pdf`
- `resources/datasheets/Eminence_BETA-12LTA.pdf`
- `resources/datasheets/FT17H_OM.pdf`
- `resources/Alignment_Tables.pdf`
- `resources/EnABL White Paper.pdf`
- `resources/OB_Design_Part_1.pdf`
- `resources/OB_Design_Part_2.pdf`
- `resources/Open baffle 1.pdf`
- `resources/U_and_H_Frames.pdf`

These are third-party or manufacturer documents. Prefer stable source links and bibliographic metadata unless redistribution rights are clear.

### Software, spreadsheets and archived web material

- `resources/hornresp_setup.exe`
- `resources/SpeakerSim.jar`
- `resources/Xlbaffle.xls`
- `resources/Tolvan_Data/`
- `resources/VituixCAD Loudspeaker simulator.html` and its companion asset directory
- `resources/VituixCAD3_setup.exe`
- `resources/VituixCAD_Measurement_ARTA.pdf`
- `resources/VituixCAD_Measurement_CLIO.pdf`
- `resources/VituixCAD_Measurement_REW.pdf`
- `resources/VituixCAD_Measurement_SoundEasy.pdf`
- `resources/OBL-15.html` and associated archived assets
- Other installers and binaries reported in the local inventory

The current `docs/resources.md` index carries forward several external destinations, but a link is not a substitute for identifying the exact version previously used. Verify publisher, integrity, current distribution and redistribution terms before downloading, running or committing software.

### Files already represented under different repository paths

- `resources/eminence_alpha-15a_TS.md` is represented by `docs/eminence_alpha-15a_TS.md`.
- `resources/eminence_beta-12lta_TS.md` is represented by `docs/eminence_beta-12lta_TS.md`.
- `resources/open-baffle_resources.md` is represented in subject matter by `docs/resources.md`; the current repository index is being edited for clarity and provenance.

## Next reconciliation steps

1. Compare this repository inventory with the original local directory while that directory is available.
2. Recover the missing note contents, especially `gyroid-ribbon-press.md`, `EnABL_mod.md` and `whizzer-doping.md`, preserving original wording before any editorial review.
3. Decide whether the conversational notes are to be retained as historical records, rewritten as sourced investigations, or both (with clear lineage).
4. Add bibliographic records for datasheets and publications; do not commit third-party files until redistribution rights are known.
5. Record software names, exact versions, source URLs and integrity information for tools that are actually used.
6. Only after reconciliation, identify duplicates or superseded files. Do not delete or consolidate them silently.

## Completion status

**Preliminary repository inventory only.** The user-reported missing text notes are now present in the repository, but the original local directory has not been directly inspected and the remaining PDFs, software and archived assets have not been reconciled. The completion condition in [issue #2](https://github.com/incus-skills/open-baffle-lab/issues/2) is therefore not yet met.
