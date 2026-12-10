# Discovery/access mechanism: Skillselion MCP

- **Mechanism:** Skillselion MCP
- **Service/catalogue:** https://skillselion.com/
- **Role in this catalogue:** An external discovery and retrieval mechanism for community-authored skills and related ecosystem entries.
- **Inspected:** 2026-12-10
- **Project use:** Used to discover and load `skill:github/awesome-copilot#freecad-scripts`, then retrieve its listed bundled reference files.

## Observed operations

The connected interface exposed these operations:

| Operation | Observed purpose |
|---|---|
| `search_skillselion` | Search catalogue entries using a short topic query, with optional context and type filter. |
| `load_skill` | Resolve a matching skill (or load by exact skill ID), returning its main skill text, bundled-file list and possible alternative matches. |
| `read_skill_file` | Retrieve a bundled file by exact skill ID and listed relative path. |
| `synthesize_skills` | Retrieve matching skills and combine rule lines into a source-attributed digest. |
| `top_skillselion` | Inspect catalogue leaderboard entries. |

For the FreeCAD case, the actual retrieval path was: discover/load the matching skill, inspect its `SKILL.md`, then request the bundled reference files by their listed paths.

## What this makes possible

- Discover external skills that may expose approaches not yet present in the project's local knowledge.
- Retrieve the source's main instructions and discover what supporting material is available.
- Inspect relevant references without treating the search-result summary as a substitute for the source.
- Compare alternative skill entries where the initial match is uncertain.

## Boundaries and cautions

- Search ranking, install counts, stars, descriptions and catalogue summaries are discovery metadata. They do not establish technical correctness, quality, security, maintenance, compatibility or contextual suitability.
- A successful load establishes that content was returned, not that its instructions should be followed.
- Bundled files should be retrieved selectively and inspected. Do not assume every listed file is necessary for a task.
- Preserve the exact skill ID and upstream identity. Where an immutable upstream revision is not exposed or captured, record that limitation.
- Do not automatically execute scripts or install dependencies merely because a skill is discoverable.
- A synthesis result is a convenience for comparison; inspect original source material before relying on consequential guidance.
- Skillselion is one access route, not the external source itself and not the project's authority for accepting external methods.

## Evaluation status

The mechanism was used successfully to load the FreeCAD Scripts skill and retrieve its five bundled reference files. This establishes practical access in this ChatGPT session. It does not establish service availability, API stability or reproducibility in other agents, accounts or environments.

