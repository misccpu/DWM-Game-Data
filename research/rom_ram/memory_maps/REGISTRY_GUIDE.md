# Address Registry Guide

## Purpose

The address registry is the searchable, machine-readable index of memory locations and structures investigated for each game. CSV is authoritative. Markdown documents provide the detailed explanations, diagrams, experiments, and interpretation that do not fit naturally into a row.

The first registry is `dwm1/address_registry.csv`. Cobi and Tara will have separate registries when their investigations begin. Do not copy DWM1 addresses into DWM2 registries without independent verification.

## What a row represents

A row describes one address range, one structure, or one field within a structure.

- Use a range-level row when a region is known but its internal layout is not.
- Use a structure-level row when a contiguous record has been identified.
- Use field-level rows when offsets and interpretations are supported by evidence.
- Link related rows with `record_id` values.

Do not create rows with guessed addresses. Unlocated research questions belong in experiment notes or an issue/task list until an address or range is actually observed.

## Columns

| Column | Meaning |
|---|---|
| `record_id` | Stable unique identifier, e.g. `DWM1-RAM-0001`. Never reuse an ID. |
| `game_id` | `DWM1_EN`, `DWM2_COBI_EN`, or `DWM2_TARA_EN`. |
| `rom_sha1` | Exact ROM identity from `rom_manifest/roms.csv`. |
| `address_space` | `ROM_CPU`, `ROM_FILE`, `WRAM`, `HRAM`, `VRAM`, `SRAM`, `OAM`, `IO`, or `UNKNOWN`. |
| `start_address`, `end_address` | Inclusive address/range, written as hexadecimal strings such as `0xC000`. Leave blank until known. |
| `bank_context` | Relevant ROM/RAM bank and mapping state; use `fixed`, a bank number, or a concise condition when established. |
| `size_bytes` | Byte length when known. |
| `object_type` | Region, structure, field, pointer, code, table, or other concise category. |
| `structure_name` | Research name for the containing structure, if known. |
| `field_name` | Research name for a specific field, if applicable. |
| `data_type` | E.g. `u8`, `u16`, `s8`, `bytes[n]`, pointer, bitfield, or unknown. |
| `endianness` | Little, big, not_applicable, or unknown. |
| `access` | Read, write, read_write, execute, or unknown; only when supported. |
| `description` | Concise interpretation, explicitly qualified if provisional. |
| `status` | One of the controlled statuses below. |
| `confidence` | High, medium, low, or unknown. Confidence is not a substitute for evidence. |
| `evidence_ids` | Semicolon-separated experiment/finding IDs. |
| `source_refs` | Semicolon-separated external references or internal source paths. |
| `related_record_ids` | Semicolon-separated related registry IDs. |
| `notes` | Caveats, unresolved questions, and other short notes. |

## Research status

Use these values consistently:

- `UNEXPLORED`: no meaningful investigation has been performed.
- `HYPOTHESIS`: a candidate interpretation exists but is not yet adequately verified.
- `ROM_VERIFIED`: directly established from ROM bytes or disassembly.
- `RAM_VERIFIED`: confirmed through controlled RAM observation.
- `BEHAVIOR_VERIFIED`: confirmed by reproducible in-game behavior.
- `IMPLEMENTED`: incorporated into a research tool and tested against evidence.

A finding may have multiple kinds of evidence. Use the strongest applicable status, and explain the verification in its evidence record. Do not treat a cheat code, third-party label, or a single unexplained memory difference as verification by itself.

## Address conventions

Keep these concepts separate:

1. **ROM file offset:** byte position in the dumped ROM file.
2. **CPU address:** address visible to the Game Boy CPU at a given moment.
3. **Bank context:** selected ROM or RAM bank that determines what appears in a banked CPU address window.
4. **RAM address:** runtime address in the CPU memory map.

A file offset and CPU address are not interchangeable. For banked regions, record enough context to resolve the mapping. Use hexadecimal strings in CSV so leading zeros and address notation are preserved.

## Evidence and provenance

Every nontrivial interpretation should point to an experiment or finding. Evidence records should include:

- Exact ROM identity and game version.
- Emulator and version, where applicable.
- Initial state and relevant save-state/capture identifiers.
- Actions performed, changing one variable at a time where practical.
- Before/after values or byte ranges.
- Interpretation, alternative explanations, and remaining uncertainty.

External repositories may provide research leads. Record the reference and whether it was only a lead or was independently verified. Do not copy source code or substantial documentation into this project without appropriate permission.

## Change discipline

- Keep the CSV valid and UTF-8.
- Do not silently change the meaning of an existing record ID.
- Corrected interpretations should retain a history in the associated finding or commit history.
- Prefer one row per distinct address/field rather than packing unrelated fields into a single description.
- Use semicolons inside list-valued cells; do not use commas as list separators.
- Keep detailed field layouts in Markdown and link them from the relevant registry rows.
