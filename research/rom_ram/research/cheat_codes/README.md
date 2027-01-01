# Cheat code database

## Purpose

This database preserves externally published cheat codes as research leads for DWM1, DWM2 Cobi, and DWM2 Tara. It is separate from the address registry because a cheat code is a source artifact, not a verified memory-map entry.

## Collection rules

- Preserve each code exactly as published, including spacing, separators, capitalization, and line grouping where relevant.
- Record the original description rather than silently rewriting it.
- Record the source URL and title whenever available.
- Identify the game and region as precisely as the source allows.
- Do not assume that a code's encoded address is a direct CPU RAM address. Formats may transform addresses, encode banks, or implement conditional/continuous writes.
- Do not mark a code as tested unless it has been tested against the stated ROM and environment.
- Do not infer a monster structure from a code description alone.

## Columns

| Column | Meaning |
|---|---|
| `code_id` | Stable unique ID, e.g. `CHEAT-0001`. |
| `game_id` | `DWM1_EN`, `DWM2_COBI_EN`, `DWM2_TARA_EN`, or `UNKNOWN` pending identification. |
| `rom_sha1` | Exact ROM SHA-1 if the code's compatibility is established; otherwise blank. |
| `platform`, `region` | Platform and game region stated by the source. |
| `code_format` | GameShark, Game Genie, Action Replay, emulator-specific, or unknown. |
| `code_exact` | Original code string, unchanged. |
| `description_original` | Original published description. |
| `source_title`, `source_url`, `source_author`, `publication_date` | Provenance details, when available. |
| `tested` | Yes, no, or unknown. |
| `test_environment` | Emulator/hardware, version, and relevant configuration. |
| `test_result` | Observed result, including failure or partial behavior. |
| `decoded_address`, `decoded_value` | Decoded interpretation only when the code format is understood. |
| `decode_notes` | Explanation of decoding and any uncertainty. |
| `research_status` | UNEXPLORED, HYPOTHESIS, ROM_VERIFIED, RAM_VERIFIED, BEHAVIOR_VERIFIED, or IMPLEMENTED. |
| `evidence_ids` | Semicolon-separated experiment/finding IDs. |
| `notes` | Additional context. |

## How codes support RAM research

1. Identify the code format and its decoding rules.
2. Establish the code's intended game and ROM revision.
3. Decode the code without assuming the resulting address is ordinary RAM.
4. Capture memory before and after enabling the code.
5. Compare the affected bytes and repeat under controlled conditions.
6. Verify the candidate field by changing the same game value without the code.
7. Only then add a supported address/field to the game's address registry.

A code that cannot be tested remains a useful lead, but it must remain clearly marked as unverified.
