# Research corpus inventory

_Last inspected: 2026-12-01_  
_Repository revision inspected: `fc1ca72ee2cb08727c7756339932ee9f0b9189b9` (main)_

## Scope and limitations

This inventory records the material visible in the Git repository at the revision above and compares it with the working-directory inventory previously supplied by the user. It is not a file-by-file audit of the original `/var/tmp/open-baffle-lab` directory: that directory was not accessible to the session, and the original local files cannot be compared byte-for-byte.

The inventory records repository presence and apparent subject matter. It does not establish authorship, source provenance, technical correctness, licence status or completeness. Those require review of the source files and, where possible, their original context.

## Material present in the repository

### Project continuity and design records

| Path | Inventory note |
|---|---|
| `README.md` | Project overview and navigation |
| `AGENTS.md` | Contributor and AI-agent working conventions, including adopted diagram policy |
| `PROJECT-STATE.md` | Current project state, decisions and uncertainties |
| `PROGRESS.md` | Chronological continuity record |
| `CHANGELOG.md` | Durable repository changes |
| `docs/design/three-way-open-baffle.md` | Three-way system concept and development stages |
| `docs/design/baffle-geometry.md` | Baffle-geometry investigation record |
| `docs/design/initial-model-baseline.md` | Initial continuous-baffle model baseline |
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
| `docs/h-frame_vs_slot-loading.md` | Historical H-frame and slot-loading discussion; quantitative claims need source review |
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
| `docs/research/treatments/EnABL_mod.md` | EnABL treatment notes; process descriptions and claims require provenance/technical review |
| `docs/research/treatments/whizzer-doping.md` | Damar treatment discussion for the Beta-12LTA whizzer; claims and procedure require source verification |
| `docs/research/alternative-tweeter/ribbon-tweeter-rationale.md` | Scope and rationale for the alternative-tweeter contingency |
| `docs/research/alternative-tweeter/gyroid-ribbon-press.md` | Ribbon diaphragm pressing and die concept; quantitative claims are not independently validated in the note |
| `docs/research/alternative-tweeter/gyroid-ribbon-press.png` | Image associated with the ribbon-press investigation |
| `docs/research/alternative-tweeter/parametric-ribbon-motor.md` | Exploratory parametric ribbon-motor concept |

### External resource index

| Path | Inventory note |
|---|---|
| `docs/resources.md` | External research, publication and software discovery index |

## Relationships and review flags

1. **Two baffle-geometry documents are present.** `docs/baffle-geometry.md` preserves the inherited working note. `docs/design/baffle-geometry.md` is the more cautious investigation record. They should not be silently merged or treated as equivalent: the former contains specific claims about fixed dipole peaks/nulls and automatic crossover-slope contribution that the latter explicitly leaves unvalidated.
2. **The ribbon-press note is populated.** It describes a proposed silicone/PETG embossing arrangement and patterned diaphragm concepts. Quantitative assertions about isotropy, resonance, stress, mass and forming pressure lack adequate traceable evidence in the note; treat them as hypotheses, not established material or acoustic properties.
3. **Treatment notes are present under `docs/research/treatments/`.** Their procedural and performance claims need source verification and should not be treated as validated modifications.
4. **Some notes are conversational in form and have no explicit provenance record.** This applies in particular to phase-plug and rear-mounting discussions. Preserve them as historical working material while provenance is established.
5. **The parametric ribbon-motor note contains quantitative design assertions without traceable supporting references in the note itself.** Keep it exploratory until the underlying claims are sourced or tested.
6. **Driver parameter notes are present, but this inventory does not verify them against the corresponding manufacturer datasheets or independent measurements.**

## Items reported in the original working-directory inventory but not present as such in this repository snapshot

The user has since committed the previously missing EnABL and whizzer-treatment notes under `docs/research/treatments/`, and the ribbon-press Markdown note now contains its research text. Those three earlier absence/empty-file flags are resolved at the repository-presence level. This does not validate their contents or establish that every item from the original local directory has been reconciled.

The following items from the supplied local inventory were not found at corresponding paths in the inspected Git tree. Their absence here does not imply that they were intentionally excluded or are no longer needed.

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

These are manufacturer or third-party documents. Prefer stable source links and bibliographic metadata unless redistribution rights are clear.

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

The external resource index carries forward several destinations, but a link is not a substitute for identifying the exact version previously used. Verify publisher, integrity, current distribution and redistribution terms before downloading, running or committing software.

### Files represented under different repository paths

- `resources/eminence_alpha-15a_TS.md` is represented by `docs/eminence_alpha-15a_TS.md`.
- `resources/eminence_beta-12lta_TS.md` is represented by `docs/eminence_beta-12lta_TS.md`.
- `resources/open-baffle_resources.md` is represented in subject matter by `docs/resources.md`.

## Next reconciliation steps

1. Compare this repository with the original local directory when it is available, to identify any remaining omissions.
2. Establish provenance and supporting references for the EnABL, whizzer-treatment, ribbon-press, phase-plug and rear-mounting notes. Preserve historical material while separating sourced findings from AI-assisted suggestions.
3. Add bibliographic records for datasheets and publications; do not commit third-party files until redistribution rights are known.
4. Record software names, exact versions, source URLs and integrity information for tools that are actually used.
5. Identify duplicates or superseded files only after reconciliation. Do not delete or consolidate material silently.

## Completion status

**Preliminary repository inventory only.** The user-reported missing text notes are now present in the repository, but the original local directory has not been directly inspected and the remaining PDFs, software and archived assets have not been reconciled. The completion condition in [issue #2](https://github.com/incus-skills/open-baffle-lab/issues/2) is therefore not yet met.
