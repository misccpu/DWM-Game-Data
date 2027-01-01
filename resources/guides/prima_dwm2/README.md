# Prima's Official Dragon Warrior Monsters 2 Strategy Guide

## Source record

- **Title:** *Prima's Official Strategy Guide: Dragon Warrior Monsters 2*
- **Author:** Elizabeth M. Hollinger
- **Publisher:** Prima Publishing
- **Publication year:** 2001
- **Coverage:** Dragon Warrior Monsters 2 — Cobi's Journey and Tara's Adventure
- **Local source file:** `Dragon_Warrior_Monsters_2.PDF` (keep the original PDF locally; it is excluded from Git by the repository's `.gitignore`)
- **Repository policy:** Do not commit the copyrighted PDF, page images, scans, or artwork. This directory contains independently prepared factual data transcriptions and research notes only.

The guide is a secondary reference. It is useful for historical comparison, identifying version-specific encounter information, and locating subjects for in-game/ROM verification. Its condensed stat-growth bars and resistance charts are not substitutes for the precise game data in the canonical datasets.

## Extracted data

| File | Source | Contents | Status |
| --- | --- | --- | --- |
| `terry_mode_conversions.csv` | Printed page 44 (PDF page 46) | 43 DWM2 monster names mapped to their DWM1 Terry Mode breeding equivalents | Transcribed and visually reviewed; monster names normalized to canonical repository spellings |
| `magic_key_rarity_keywords.csv` | Printed page 30 (PDF page 32) | 17 generic Magic Key first-part keywords, ordered from most common to rarest | Transcribed and reviewed |
| `magic_key_family_keywords.csv` | Printed page 30 (PDF page 32) | 56 generic Magic Key second-part keywords, mapped to one or two monster families | Transcribed and reviewed |
| `named_magic_keys.csv` | Printed pages 9, 11, 16, 22, 28–31 | Named story and post-game keys, version availability, acquisition, and destination | Transcribed; GreatLog Key recorded from user confirmation because it was not located in the guide's key summary |
| `encounter_source_index.csv` | PDF pages 9–41 (printed pages 7–39) | Page-by-page index of story, post-game, Arena, tower, and special encounter roster sections, with recruitment treatment | Updated to separate encounter categories and correct Oasis page references |
| `world_encounters.csv` | Printed pages 7–29 | Combined ordinary and post-game world encounter listings, preserving area and Cobi/Tara labels | Initial roster transcription committed; guide HP/MP fields and several unclear names still need verification/completion |
| `tower_challenges.csv` | Printed pages 29–31 | Power, Baffle, and Soul Tower themes and challenge metadata | Theme transcription committed; no full floor-by-floor enemy rosters are provided in the guide's overview |
| `free_battle_pools.csv` | Printed pages 36–38 | Monster pools from which Free Battle opponents are randomly selected for C, B, A, and S classes | C-, B-, A-, and S-class pool names transcribed; version-color assignments and full spelling/roster audit reserved for final guide cleanup |
| `arena_battles.csv` | Printed pages 32–35 | Kid's Club and fixed Challenge Battle round rosters, separated by Cobi/Tara version | Fixed rosters transcribed; numeric stats intentionally omitted from this pass; final guide-wide audit deferred |
| `arena_rewards.csv` | Printed pages 32–38 | Challenge Battle entry costs and guaranteed rewards; Free Battle costs and prize options | Challenge Battle costs/rewards and B/A/S Free Battle prize pools transcribed; C-class prize entries flagged for source recheck |
| `breeding_mechanics.csv` | Printed pages 40–42 | Breeding eligibility, parent roles, Eggs, breeding pattern categories, skill inheritance, + Levels, and Game Link rules | Initial mechanics transcription committed; source-wide review remains pending |
| `breeding_plus_levels.csv` | Printed page 41 | Parent experience-level sum to resulting + Level table | Numeric table transcribed; guide-specific rule, not yet independently verified against game code |\n| `recruiting_dream_egg_mechanics.csv` | Printed pages 43–44 | Wild recruitment, foreign Monster Master recruitment, Dream Egg customization/hatching, and Terry Mode unlock mechanics | Initial mechanics transcription committed; item effects and recruitment claims remain guide-derived pending verification |
| `special_battles.csv` | PDF pages 10–30, 41 (printed pages 8–28, 39) | Scripted story bosses and named post-game character battles; version-specific henchman teams; available levels, HP, MP, and skills | Initial transcription committed; incomplete/uncertain rosters and missing stats explicitly marked for follow-up |


The generic Magic Key datasets describe the two-part naming system only. The first keyword controls the rarity of monsters encountered; the second identifies the monster family or family pair. They do not represent individual keys, destinations, or the additional generation parameters encoded by the game.

For the rarity table, `common_to_rare_rank` is 1 for the most common keyword and 17 for the rarest. `prima_order` preserves the guide's displayed order from rarest to most common. Keyword abbreviations and spelling are retained as printed. Family names are normalized to the repository's canonical family vocabulary; a blank `family_2` means a single-family world. The `Lord` keyword maps to the special `???` family.

## Planned extraction order

1. Confirm named Magic Key records and their story/post-game classification, destinations, acquisition details, and version availability.
2. Story Magic Key world recruitable-monster listings, by version, including the guide's level, HP, and MP values where supplied.
3. Arena opponent/recruitable-monster listings by battle tier and version, including level, HP, and MP where supplied.
4. Consolidated Cobi/Tara availability differences, without interpreting absence from a list as global unavailability.
5. DWM1 and DWM2 Library metadata pass for rarity and size, with matching canonical monster schemas.
6. DWM2 Library breeding-information follow-up, including ROM/RAM research into unlock flags and possible GameShark-assisted screenshots.
7. Monster Compendium metadata not already present in canonical data; compare its rarity and other useful fields with Library screenshots.
8. Breeding Patterns tables.
9. Skills and Spells reference tables.
10. Items Galore and remaining mechanics notes.

## Encounter extraction rules

- Record ordinary encounters in story and Magic Key worlds as recruitable by default, while checking explicit exceptions such as bosses and ??? Family encounters.
- Ordinary story-world and post-game Hidden Key world encounters are combined in `world_encounters.csv`; preserve the world and area fields so their source locations remain distinct. Guide HP/MP values should be captured where legible, and any missing values must remain blank rather than be inferred.
- Arena battles and Challenge Battle classes are never mixed into recruitable-monster encounter data; they receive separate encounter tables.
- Tower challenge battles receive their own dataset, separate from both ordinary encounters and Arena classes.
- Scripted story bosses and named character battles (including Prince Kameha, Terry, and Milayou where documented) belong in `special_battles.csv`. Preserve team composition and enemy order when the guide supplies them. Bosses are not treated as ordinary recruitable encounters even when the guide says a defeated boss may offer to join.
- Preserve version labels at the individual monster/encounter level where the guide marks Cobi-only or Tara-only appearances.
- The encounter source index records where each roster appears before detailed monster records are transcribed.

## Dataset status and limitations

The encounter CSVs are staged transcriptions, not ROM-verified canonical data. `world_encounters.csv` currently captures the roster names and version labels across the indexed story and Hidden Key worlds; numeric HP/MP fields still require a systematic pass against the page images. `arena_battles.csv` contains six Kid's Club entries and all three fixed rounds for C-, B-, A-, and S-class Challenge Battles in both versions. Numeric stats are not included in this pass. `free_battle_pools.csv` currently contains 21 C-class, 21 B-class, 43 A-class, and 39 S-class monster entries; version-color assignments and final roster/spelling checks remain for the end-of-guide cleanup. `arena_rewards.csv` records class entry costs and rewards; the guide says Free Battle prizes are randomly selected from each class's prize list, and a winner chooses one of two chests. A final guide-wide scan for transcription, spelling, and version-color errors remains intentionally deferred to the cleanup pass. `tower_challenges.csv` records the themes the guide explicitly names; the guide overview does not supply a full floor-by-floor enemy roster. `special_battles.csv` preserves scripted encounters and marks incomplete enemy rosters/stat blocks for follow-up. Do not interpret a blank field as zero or as evidence that a monster is absent from a version.

## Source and verification policy

- Preserve guide-specific keyword abbreviations and ordering where they represent in-game behavior.
- Normalize monster and skill names against the canonical game datasets before committing guide-derived records; bring unmatched or ambiguous names forward for review.
- Keep guide-derived data separate from ROM-verified canonical data until independently checked.
- Include printed and PDF page references in extracted datasets.
- Record ambiguous or illegible source entries rather than guessing.
- Use DWM1 and DWM2 canonical datasets as separate game-specific datasets. Version-specific encounter availability should be represented explicitly rather than treated as proof that a monster is globally exclusive.


| File | Source | Contents | Status |
| --- | --- | --- | --- |
| `terry_mode_conversions.csv` | Printed page 44 (PDF page 46) | 43 DWM2 monster names mapped to their DWM1 Terry Mode breeding equivalents | Transcribed and visually reviewed; spelling preserved exactly as printed |

## Planned extraction order

1. Terry Mode conversion chart.
2. Magic Key reference data and key acquisition/destination details.
3. Story Magic Key world recruitable-monster listings, by version, including the guide's level, HP, and MP values where supplied.
4. Arena opponent/recruitable-monster listings by battle tier and version, including level, HP, and MP where supplied.
5. Consolidated Cobi/Tara availability differences, without interpreting absence from a list as global unavailability.
6. Monster Compendium metadata not already present in canonical data; compare its rarity and other useful fields with Library screenshots.
7. Breeding Patterns tables.
8. Skills and Spells reference tables.
9. Items Galore and remaining mechanics notes.

## Source and verification policy

- Preserve the guide's spellings and values as printed in the transcription.
- Keep guide-derived data separate from ROM-verified canonical data until independently checked.
- Include source page references in extracted datasets.
- Record ambiguous or illegible source entries rather than guessing.
- Use DWM1 and DWM2 canonical datasets as separate game-specific datasets. Version-specific encounter availability should be represented explicitly rather than treated as proof that a monster is globally exclusive.
