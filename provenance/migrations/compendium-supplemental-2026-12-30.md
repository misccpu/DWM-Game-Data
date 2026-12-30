# Dataset organization and supplemental migration

- Date: 2026-12-30
- Source repository: https://github.com/misccpu/Foreign-Master-Monster-Compendium-v1
- Source branch: `main`
- Source commit: `220dcd804afdc91bd1d15c4eb6646e09496f01ee`
- Destination repository: https://github.com/misccpu/DWM-Game-Data

## Filename normalization

The 13 game-specific CSV files copied in the initial migration were renamed to remove redundant game suffixes. The parent directory now identifies the game. File contents were not changed by the rename.

## Supplemental datasets copied

### Challenge-specific research

- `data/foreign_master_monsters_dwm1.csv` → `research/compendium/foreign_master_encounters_dwm1.csv`

This is game-related encounter data used by the Foreign Master Compendium. It is intentionally excluded from the normal bot-facing data interface.

### Derived bot-evaluation datasets

- `data/monster_stat_growth_analysis.csv`
- `data/monster_resistance_profiles.csv`
- `data/monster_resistance_valuations.csv`
- `data/monster_shared_valuations.csv`
- `data/monster_tiers_dwm1.csv`
- `data/monster_tiers_dwm2.csv`

These were copied to `derived/bot_evaluation/`. They are project-derived analysis and rankings, not canonical game mechanics. Breeding-difficulty tiers are artificial comparative rankings based on recipe analysis.

## Consumer guidance

The README and DATA_CATALOG.md now define the intended consumer boundaries. Bot integrations must use an explicit allowlist and must not automatically ingest `research/compendium/`. Directory placement does not provide security isolation; repository-level permissions apply to the entire repository.

No source files were modified. No CSV contents were normalized or recalculated during this step.
