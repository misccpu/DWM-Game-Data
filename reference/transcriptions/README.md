# DWM Library Screenshot Transcriptions

This directory preserves the monster names and three listed skills transcribed from the in-game Library screenshots. Screenshot content is the evidence source; transcription values are normalized to the game-specific canonical spelling in `games/dwm1/skills.csv`, `games/dwm2/skills.csv`, and the canonical monster datasets. DWM1 and DWM2 are maintained independently; genuine differences between the games are preserved.

## Reconciliation status

**Reconciliation complete.** The canonical monster datasets in `games/dwm1/monsters.csv` and `games/dwm2/monsters.csv` have been reconciled against their respective Library screenshot transcriptions. Dependent transcription indexes use the canonical game-specific spellings.

- DWM1: 215 screenshot entries; 211 unique printed monster names.
- DWM2: 312 screenshot entries; 307 unique canonical monster names.
- All transcribed monster names and three listed skills match the corresponding canonical game records after game-specific spelling normalization.
- Skill order in the canonical monster records follows the order shown in the screenshots.
- No DWM1 values were normalized to DWM2, or vice versa.
- Other canonical fields not shown in these Library screenshots (stats, resistance values, growth, and other metadata) were not changed by this reconciliation.

## Audit trail

- [Canonical reconciliation audit](library_canonical_reconciliation.csv) — one row for every canonical monster record changed, including its previous name/skills, screenshot-verified name/skills, monster ID, and source screenshot.

## DWM1

- [Consolidated transcription](dwm1_library_transcription.csv) — 215 screenshot entries.
- [Monster-name list](dwm1_library_monster_names.csv) — unique names exactly as printed.
- [Unique skill-name list](dwm1_library_skill_names.csv).
- Family source transcriptions: `dwm1_library_beast_bird.csv`, `dwm1_library_boss_bug.csv`, `dwm1_library_devil_dragon.csv`, `dwm1_library_material.csv`, `dwm1_library_plant.csv`, `dwm1_library_slime.csv`, and `dwm1_library_zombie.csv`.

## DWM2

- [Consolidated transcription](dwm2_library_transcription.csv) — 312 screenshot entries.
- [Monster-name list](dwm2_library_monster_names.csv) — unique names exactly as printed.
- [Unique skill-name list](dwm2_library_skill_names.csv).
- Family source transcriptions: `dwm2_library_beast.csv`, `dwm2_library_bird.csv`, `dwm2_library_boss.csv`, `dwm2_library_bug.csv`, `dwm2_library_devil.csv`, `dwm2_library_dragon.csv`, `dwm2_library_material.csv`, `dwm2_library_plant.csv`, `dwm2_library_slime.csv`, `dwm2_library_water.csv`, and `dwm2_library_zombie.csv`.

## Columns

The consolidated CSVs contain:
- `game`
- `monster_name` — screenshot-derived monster name, normalized to the canonical game spelling
- `skill_1`, `skill_2`, `skill_3` — the three skills shown in the screenshot, in screenshot order, normalized to canonical game spellings
- `source_screenshot` — repository-relative source image
- `review_status` — transcription review status

Repeated printed names are retained as separate transcription rows when the game shows multiple forms/screenshots.
