# Open-baffle resources

A discovery index for external references and software relevant to open-baffle loudspeaker research. These links are starting points for investigation, not endorsements and not evidence that a particular design claim is correct.

For external skills, tools and other resources where the important question is not only what the source is but what capabilities and approaches it may afford, see the [provisional capability-discovery catalogue](capability-discovery/README.md). The two indexes serve different purposes and should not duplicate one another.

## Use and provenance

- Links and download locations below were carried over from the project's research notes. They have not all been independently checked for current availability, version, integrity or suitability as part of this index update.
- Consult the original publication, documentation or software release before relying on a result. Record the exact document revision, software version and relevant assumptions in any project investigation.
- A link to a tool does not establish that the tool models the required physics or validates a design.
- This repository indexes external material; it does not redistribute the linked files. Do not commit third-party PDFs, spreadsheets, installers or executables unless provenance and redistribution rights have been established.

## Open-baffle theory and design

- [Open Baffle Dipoles](https://www.dipolplus.de/downloads/Open%20baffle%201.pdf)
- [Designing a Passive Two Way Open Baffle Speaker System — Part 1](http://www.quarter-wave.com/OBs/OB_Design_Part_1.pdf) — revised 10 May 2022
- [Designing a Passive Two Way Open Baffle Speaker System — Part 2](http://www.quarter-wave.com/OBs/OB_Design_Part_2.pdf) — revised 18 June 2016
- [Comparison of the Bass Performance of Passive Open Baffle, U Frame, and H Frame Speakers](http://www.quarter-wave.com/OBs/U_and_H_Frames.pdf) — dated 25 February 2009
- [Troels Gravesen: OBL-15](http://www.troelsgravesen.dk/OBL-15.htm)

## Spreadsheets and design utilities

- [Thorsten Loesch: downloads](https://www.t-linespeakers.org/downloads.html)
- [Xlbaffle open-baffle spreadsheet](http://p10hifi.net/TLS/downloads/Xlbaffle.xls.zip)
- [Basta v2](https://www.tolvan.com/basta/Basta.exe)
- [SpeakerSim (Java)](https://lightbit.gitlab.io/file/SpeakerSim.jar)

Treat executable downloads with particular care: verify the publisher, source, integrity and compatibility before running them. The presence of a link here is not a recommendation to execute it.

## Horn and electroacoustic tools

- [Hornresp](https://www.hardware-test.de/mcbean/Setup.exe) — installer link retained from the source notes; verify the current authoritative distribution and installer provenance before use.
- [ElectroacPy documentation](https://electroacpy.readthedocs.io/en/latest/) — Python-based electroacoustic modelling.

### ElectroacPy: Conda environment notes

The following is a transcription of the environment setup recorded in the source notes, not a verified current installation recipe:

```bash
conda create -n acoustic_sim
conda activate acoustic_sim
conda install python=3.12 pip
pip install electroacPy
```

Check the current ElectroacPy documentation for supported Python versions, installation instructions and dependencies before using these commands.

## Adding a resource

When adding a resource, record enough context for another contributor to assess it:

- title and author/publisher, where known;
- publication date, revision or software version;
- stable source URL and access date;
- what the resource actually covers;
- known limitations, assumptions or provenance concerns;
- the project investigation(s) for which it may be relevant.

Do not convert a resource listing into a technical conclusion without examining and citing the underlying source.
