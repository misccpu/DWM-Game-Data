# DWM Library Screenshot Transcriptions

This directory contains transcriptions of monster names and the three listed skills from the uploaded in-game Library screenshots.

## Review status

**Canonical game data has not been modified.** These files are a proofreading layer. Please review the printed names and skill spellings before any changes are proposed for `games/dwm1/` or `games/dwm2/`.

## Files

### DWM1
- [Consolidated transcription](dwm1_library_transcription.csv) — 215 screenshot entries.
- [Monster-name list](dwm1_library_monster_names.csv) — unique names as transcribed.
- [Unique skill-name list](dwm1_library_skill_names.csv).
- Family source transcriptions: `dwm1_library_beast_bird.csv`, `dwm1_library_boss_bug.csv`, `dwm1_library_devil_dragon.csv`, `dwm1_library_material.csv`, `dwm1_library_plant.csv`, `dwm1_library_slime.csv`, and `dwm1_library_zombie.csv`.

### DWM2
- [Consolidated transcription](dwm2_library_transcription.csv) — 312 screenshot entries.
- [Monster-name list](dwm2_library_monster_names.csv) — unique names as transcribed.
- [Unique skill-name list](dwm2_library_skill_names.csv).
- Family source transcriptions: `dwm2_library_beast.csv`, `dwm2_library_bird.csv`, `dwm2_library_boss.csv`, `dwm2_library_bug.csv`, `dwm2_library_devil.csv`, `dwm2_library_dragon.csv`, `dwm2_library_material.csv`, `dwm2_library_plant.csv`, `dwm2_library_slime.csv`, `dwm2_library_water.csv`, and `dwm2_library_zombie.csv`.

### Canonical comparison
- [Library transcription vs. canonical data comparison](library_canonical_comparison.csv) — exact printed-name and starting-skill set differences. Skill ordering is ignored in this comparison; spelling and membership differences are retained for review.

### Ambiguities
- [Items needing a closer proofread](library_transcription_ambiguities.csv).

## Columns

The consolidated CSVs contain:
- `game`
- `monster_name` — name read from the screenshot header, not normalized against canonical data
- `skill_1`, `skill_2`, `skill_3` — the three skills shown in the screenshot
- `source_screenshot` — repository-relative source image
- `review_status` — `transcribed` or `needs_review`

## Counting notes

The number of screenshot entries can exceed the number of unique monster names because some bosses have multiple forms/screenshots. Those repeated printed names are retained as separate transcription rows.
