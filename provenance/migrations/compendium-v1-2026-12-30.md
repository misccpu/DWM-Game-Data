# Initial dataset migration: Compendium v1

- Date: 2026-12-30
- Source repository: https://github.com/misccpu/Foreign-Master-Monster-Compendium-v1
- Source branch: `main`
- Source commit: `220dcd804afdc91bd1d15c4eb6646e09496f01ee`
- Destination repository: https://github.com/misccpu/DWM-Game-Data
- Destination branch: `main`

## Migrated files

The following files were copied byte-for-byte from the source repository's `data/` directory. Their original filenames, including game suffixes, are intentionally retained for this initial migration.

### DWM1 — `games/dwm1/`

- `monsters_dwm1.csv`
- `skills_dwm1.csv`
- `resistances_dwm1.csv`
- `upgrades_dwm1.csv`
- `combo_recipes_dwm1.csv`
- `breeding_recipes_dwm1.csv`
- `growths_by_level_dwm1.csv`

### DWM2 — `games/dwm2/`

- `monsters_dwm2.csv`
- `skills_dwm2.csv`
- `resistances_dwm2.csv`
- `upgrades_dwm2.csv`
- `combo_recipes_dwm2.csv`
- `breeding_recipes_dwm2.csv`

### Shared — `shared/`

- `personalities.csv`

## Migration boundaries

This is a content migration, not a history rewrite: the source Compendium repository was not modified, and the original file-specific Git history was not transferred. The source commit above identifies the exact snapshot used.

No schema changes, filename changes, normalization, or data corrections were performed as part of this copy. Those are intentionally deferred to later, reviewable commits.

Derived Compendium analysis files, Foreign Master encounter records, monster tiers and valuations, Bard outputs, generated reports, and project-specific scripts were not migrated.

DWM2 Cobi's Journey and Tara's Adventure are represented by one shared dataset directory. Known differences should be documented explicitly when their underlying data is researched and modeled; this migration does not claim that every DWM2 field has already been fully audited.
