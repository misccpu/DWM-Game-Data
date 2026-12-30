# DWM Game Data

A centralized repository of standardized, curated, and research-backed data for Dragon Warrior Monsters and Dragon Warrior Monsters 2 on the Game Boy Color.

## Purpose

This repository serves as the shared data foundation for projects across the DWM research and development ecosystem. Its purpose is to maintain authoritative, reusable datasets independently of any particular application, guide, or research project.

Data is organized around the underlying games rather than the needs of an individual tool. This allows projects such as the Foreign Master Monster Compendium, Virtual DWM Farm, and future ROM/RAM research tools to use consistent information without maintaining competing copies of the same datasets.

## Data principles

- **Standardized:** Consistent schemas, naming conventions, and field definitions.
- **Game-specific:** Differences between DWM1 and DWM2 are explicitly represented.
- **Curated:** Maintained datasets contain corrected and validated information rather than unprocessed source dumps.
- **Traceable:** Research sources, assumptions, and unresolved questions are documented.
- **Reusable:** Data is designed to support multiple independent applications and research projects.
- **Version-controlled:** Changes to datasets and schemas are tracked alongside their documentation.

## Scope

The repository may contain data covering:

- Monsters, families, attributes, and starting skills
- Skills, upgrades, combinations, and effects
- Resistances and resistance relationships
- Stat growth and progression parameters
- Breeding relationships and requirements
- Recruitment and encounter information
- Other game mechanics and reference information established through research

## Game organization

The primary organization is by game:

- `games/dwm1/` — Dragon Warrior Monsters
- `games/dwm2/` — shared Dragon Warrior Monsters 2 data

Cobi's Journey and Tara's Adventure are treated as the same underlying DWM2 dataset unless a verified difference requires an explicit version-specific record or overlay. Known variation in wild monster availability and the Sky World gameplay change will be represented explicitly rather than by duplicating otherwise identical datasets.

## Relationship to other projects

This repository is intended to be the shared data source for the wider DWM project ecosystem. Applications and research projects should consume these datasets rather than independently maintaining competing authoritative copies. Project-specific derived data, analysis outputs, and application state should remain in their respective repositories unless there is a clear reason for inclusion here.

## Research integrity

Not all game mechanics and records are equally well understood. Dataset documentation should distinguish verified information, calculated results, sourced claims, and unresolved research. Unconfirmed information should not silently become authoritative data.

## Licensing

Unless otherwise noted, curated datasets and original documentation in this repository are licensed under [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](LICENSE-DATA). Third-party material, game assets, screenshots, and other content identified as belonging to another rights holder are not relicensed by this notice.
