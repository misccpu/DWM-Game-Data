# DWM Game Data

A centralized repository of standardized, curated, and research-backed data for Dragon Warrior Monsters and Dragon Warrior Monsters 2 on the Game Boy Color.

## Purpose

This repository serves as the shared data foundation for projects across the DWM research and development ecosystem. It maintains reusable datasets independently of any particular application, guide, or research project.

## Data principles

- **Standardized:** Consistent schemas, naming conventions, and field definitions.
- **Game-specific:** Differences between DWM1 and DWM2 are explicitly represented.
- **Curated:** Maintained datasets contain corrected and validated information rather than unprocessed source dumps.
- **Traceable:** Research sources, assumptions, and unresolved questions are documented.
- **Reusable:** Data is designed to support multiple independent applications and research projects.
- **Version-controlled:** Changes to datasets and schemas are tracked alongside their documentation.

## Repository layout

- `games/dwm1/` — factual DWM1 datasets.
- `games/dwm2/` — factual DWM2 datasets shared by Cobi's Journey and Tara's Adventure unless a verified difference requires explicit representation.
- `shared/` — game-independent reference tables.
- `derived/bot_evaluation/` — project-derived evaluation metrics and rankings used to compare monsters for bot planning. These are not canonical game mechanics.
- `research/` — research inputs, source provenance, ROM/RAM investigations, memory-map evidence, and challenge-specific research.
- `games/dwm1/memory_maps/` — DWM1 memory layouts and structured field registries, with evidence status documented alongside them.

See [DATA_CATALOG.md](DATA_CATALOG.md) for the dataset inventory, intended consumers, and interpretation notes.

## Cobi's Journey and Tara's Adventure

The two DWM2 versions are represented by one shared dataset by default. Known differences such as wild monster availability and the Sky World gameplay change should be modeled explicitly when verified; they should not cause unrelated shared data to be duplicated.

## Consumer boundaries

Not every dataset is intended for every application.

- Ordinary game-data consumers should use the curated files under `games/` and `shared/`.
- Bot projects may use `derived/bot_evaluation/` when their evaluation logic calls for those project-defined rankings.
- Foreign Master encounter records under `research/compendium/` are not part of the normal bot data interface. Bot integrations should use an explicit dataset allowlist and must not ingest those records by default.

**Important:** Directory placement is organizational, not an access-control mechanism. Anyone or any application with repository-wide read access can technically read every file. If encounter data must be inaccessible to a bot, it must be kept in a separate repository or other separately permissioned store.

## Research and ROM/RAM materials

All DWM1/DWM2 game research is maintained in this repository so there is one place to find datasets, source material, memory maps, experiments, and supporting tools. Start at [the research index](research/README.md). ROM/RAM investigations are organized under `research/rom_ram/`; original external source transcripts are under `research/sources/`. The ROM identity manifest contains filenames and checksums only. ROM binaries, save files, emulator states, private captures, credentials, and other local-only material must remain outside the repository.

## Research integrity

Dataset documentation should distinguish verified game facts, calculated results, project-defined rankings, sourced claims, and unresolved research. Derived rankings must not be presented as intrinsic game mechanics. Unconfirmed information should not silently become authoritative data.

## Licensing

Licensing is separated by material type:

- **Curated game datasets, derived research datasets, schemas, and original documentation:** [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](LICENSE-DATA). You may share and adapt covered material for permitted noncommercial purposes with appropriate attribution. Commercial use requires separate permission from the relevant rights holder.
- **Original source code and software tools:** [MIT License](LICENSE-CODE), unless a file or directory states otherwise.

These licenses apply only to material the repository contributors have the right to license. They do not grant rights to third-party material, Dragon Warrior Monsters game assets, screenshots, trademarks, or other content belonging to another rights holder. Such material remains subject to its own rights and terms. Where provenance or rights are uncertain, do not assume this repository's licenses authorize redistribution or reuse.
