# ROM/RAM research archive

This directory contains the technical research structure migrated from the former standalone ROM/RAM research repository. It is now part of the central DWM-Game-Data repository so game datasets, evidence, memory maps, and investigative tools can be found together.

## Contents

- `analysis/` — ROM-header, bank, code, and data-structure analysis areas.
- `disassembly/` — per-game disassembly research scaffolding for DWM1, DWM2 Cobi, and DWM2 Tara.
- `memory_maps/` — address registry conventions and provisional per-game registries.
- `ram_research/` — capture, experiment, and finding organization.
- `research/` — cheat-code research and external-reference provenance.
- `rom_manifest/` — ROM filenames, sizes, and checksums used for identity verification; no ROM binaries are stored here.
- `tools/` — original read-only ROM analyzer and related tool scaffolding.

The more reusable DWM1 monster-farm memory map and field registries are maintained under `games/dwm1/memory_maps/`.

## Asset safety

Never commit ROM binaries, cartridge save files, emulator save states, private RAM captures, credentials, or other sensitive/local-only material. Original ROMs and working copies remain outside the repository. Use checksums to identify exact ROM revisions without distributing the ROM files.

## Evidence standards

Cheat codes and external disassembly are research leads, not proof. Preserve source wording and provenance, label hypotheses, and independently verify candidate fields before treating them as confirmed game interfaces. No live-RAM validation is implied by the migration of these files.
