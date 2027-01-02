# Dataset Catalog

This catalog distinguishes canonical game facts from derived project-specific evaluation data and challenge-specific research. File presence in this repository does not imply that every consumer should load every dataset.

## Canonical game datasets

| Path | Contents | Intended use |
| --- | --- | --- |
| `games/dwm1/monsters.csv` | DWM1 monster reference data, including native IDs and base attributes | General game-data consumers |
| `games/dwm1/skills.csv` | DWM1 skill acquisition requirements | General game-data consumers |
| `games/dwm1/resistances.csv` | DWM1 resistance identifiers and associated skills | General game-data consumers |
| `games/dwm1/upgrades.csv` | DWM1 skill-upgrade relationships | General game-data consumers |
| `games/dwm1/combo_recipes.csv` | DWM1 combo-skill prerequisites | General game-data consumers |
| `games/dwm1/breeding_recipes.csv` | DWM1 breeding recipe records | General game-data consumers |
| `games/dwm1/growths_by_level.csv` | DWM1 level-by-level growth reference | General game-data consumers |
| `games/dwm2/monsters.csv` | DWM2 monster reference data | General game-data consumers |
| `games/shared/monster_forms.csv` | Game-specific mapping of every monster ID to a canonical name, stable form name, and form sequence | Screenshot naming, form-level references, and cross-dataset integrity checks |
| `games/dwm2/skills.csv` | DWM2 skill acquisition requirements | General game-data consumers |
| `games/dwm2/resistances.csv` | DWM2 resistance identifiers and associated skills | General game-data consumers |
| `games/dwm2/upgrades.csv` | Complete DWM2 skill-upgrade relationships, including shared DWM1 upgrades and the DWM2-specific MPass chain | General game-data consumers |
| `games/dwm2/combo_recipes.csv` | DWM2 combo-skill prerequisites | General game-data consumers |
| `games/dwm2/breeding_recipes.csv` | DWM2 breeding recipe records | General game-data consumers |
| `shared/personalities.csv` | Shared personality names and coded attributes | General consumers; applicability should be validated per game |

## Secondary reference transcriptions

| Path | Contents | Intended use |
| --- | --- | --- |
| `resources/guides/prima_dwm2/terry_mode_conversions.csv` | Prima guide's DWM2-to-DWM1 Terry Mode breeding-equivalent conversion chart, transcribed from printed page 44 (PDF page 46) | Cross-game breeding research; guide-derived, not yet independently ROM-verified |
| `resources/guides/prima_dwm2/magic_key_rarity_keywords.csv` | 17 first-part generic Magic Key keywords ordered by monster rarity | Generic Magic Key name interpretation; guide-derived, not ROM-verified |
| `resources/guides/prima_dwm2/magic_key_family_keywords.csv` | 56 second-part generic Magic Key keywords mapped to one or two monster families | Generic Magic Key name interpretation; guide-derived, not ROM-verified |
| `resources/guides/prima_dwm2/named_magic_keys.csv` | Named story and post-game Magic Keys, including version availability, acquisition, and destinations | Named-key reference; guide-derived except explicitly identified user-confirmed information |
| `resources/guides/prima_dwm2/encounter_source_index.csv` | Prima PDF page index for story, post-game, Arena, and special encounter rosters | Extraction roadmap and source locator; individual encounter records are not yet transcribed |

The original copyrighted Prima PDF is retained locally and excluded from Git. This directory stores factual transcriptions and research notes, not the guide's page images or artwork. See `resources/guides/prima_dwm2/README.md` for source details and planned extraction work.

## Derived bot-evaluation data

These files contain calculations, comparative measures, or project-defined rankings. They are not direct descriptions of game mechanics and should be treated as replaceable derived outputs.

| Path | Contents | Intended use |
| --- | --- | --- |
| `derived/bot_evaluation/monster_stat_growth_analysis.csv` | Growth parameters and comparative growth metrics/percentiles | Bot monster evaluation |
| `derived/bot_evaluation/monster_resistance_profiles.csv` | Flattened per-monster resistance profiles for analysis | Bot evaluation and research |
| `derived/bot_evaluation/monster_resistance_valuations.csv` | Resistance means, counts, percentiles, and cross-game comparisons | Bot monster evaluation |
| `derived/bot_evaluation/monster_tiers_dwm1.csv` | DWM1 breeding-difficulty tiers and recipe counts | Bot breeding evaluation |
| `derived/bot_evaluation/monster_tiers_dwm2.csv` | DWM2 breeding-difficulty tiers and recipe counts | Bot breeding evaluation |
| `derived/bot_evaluation/monster_shared_valuations.csv` | Cross-game monster identity and shared tier valuations | Bot monster evaluation |

These metrics reflect the project's chosen evaluation methodology. In particular, breeding tiers are artificial rankings derived from recipe analysis, not an in-game stat or official game classification.

## Memory maps and technical research

| Path | Contents | Intended use |
| --- | --- | --- |
| `games/dwm1/memory_maps/monster_farm.md` | Provisional DWM1 monster-record layout, source reconciliation, and validation notes | RAM integration research; not yet fully live-RAM verified |
| `games/dwm1/memory_maps/monster_farm_fields.csv` | Structured DWM1 monster-record field registry | Memory decoding and application integration |
| `games/dwm1/memory_maps/vault_inventory_slots.csv` | Provisional registry of 40 DWM1 vault item slots | Vault inspection research; slot semantics still require validation |
| `research/sources/dwm1/` | Original externally published GameShark source transcripts | Provenance and research leads |
| `research/rom_ram/` | ROM/RAM research documentation, address registries, cheat-code research, ROM analyzer, and research scaffolding | Technical investigation and evidence tracking |

The memory-map files preserve source-reported and pattern-derived information. Their presence here does not imply that every field has been independently verified against live RAM. See each file's evidence notes before using it as a confirmed interface.

## Challenge-specific research

| Path | Contents | Intended use |
| --- | --- | --- |
| `research/compendium/foreign_master_encounters_dwm1.csv` | DWM1 Foreign Master encounter pools, levels, stats, and starting skills | Compendium and human challenge research |

Foreign Master encounter records are game-related data, but they are not part of the normal bot-facing dataset interface. Do not include them in bot data exports or automatic loaders. Folder placement does not prevent repository-wide access; separate repository permissions will be required if technical isolation is needed.

## Known limitations

- DWM2 growth data is not yet present as a verified level-by-level table.
- DWM2 upgrade coverage is incomplete; the current file contains only confirmed links.
- The DWM1 and DWM2 monster names and three Library-listed starting skills have been reconciled against the in-game Library screenshots. Some starting-skill spellings may still not match entries in the separate skill-acquisition tables; the integrity validator reports these as warnings rather than silently normalizing screenshot text.
- Cobi's Journey and Tara's Adventure share one dataset unless a verified difference requires explicit version-specific representation.
- Derived bot-evaluation datasets should eventually move to a bot-specific repository or be regenerated from canonical game data and documented analysis code.

## Migration provenance

The initial migration and subsequent additions were copied from the Compendium repository. See [the migration record](provenance/migrations/compendium-v1-2026-12-30.md) for the initial snapshot and source commit. Later additions and filename normalization are recorded in Git history.
