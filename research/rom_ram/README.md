# Dragon Warrior Monsters 1+2 ROM/RAM Research

Private reverse-engineering and technical research for the Game Boy Color releases of:

- **Dragon Warrior Monsters** (DWM1, USA/Europe)
- **Dragon Warrior Monsters 2: Cobi's Journey** (DWM2 Cobi, USA)
- **Dragon Warrior Monsters 2: Tara's Adventure** (DWM2 Tara, USA)

The project covers ROM structure and disassembly, bank mapping, live RAM investigation, game-mechanics analysis, and original research tools.

## Research and asset-safety principles

- Original ROM files are protected reference assets. Never modify or overwrite them.
- Keep ROM originals and working ROM copies outside this repository. The `.gitignore` excludes common Game Boy ROM extensions as a safety measure.
- Do not commit ROM binaries, cartridge save files, emulator save states, or private credentials.
- Perform experiments on copies and retain checksums so results can be tied to an exact ROM identity.
- Distinguish **observations**, **hypotheses**, and **verified conclusions** in research notes.
- Record ROM locations using bank number, CPU address, and file offset where applicable.
- Do not assume that DWM1, Cobi, and Tara share identical data layouts or behavior without verification.
- Keep original research code and documentation independently authored. External research may inform hypotheses, but findings must be traced to evidence.

## Repository layout

```text
rom_manifest/       Canonical ROM identities and checksum-verification tooling
disassembly/        Game-specific code, data, and symbol research
analysis/           ROM headers, bank comparisons, data structures, and code analysis
memory_maps/        Per-game CSV address registries and detailed memory documentation
ram_research/       Live-memory experiments, captures, and findings
research/           External references, provenance, and cheat-code research database
tools/              Original utilities for ROM, bank, disassembly, and RAM analysis
documentation/      Hardware notes, architecture, and research records
```

## Address registries and evidence

CSV is authoritative for address indexing. Each game's registry is maintained separately under `memory_maps/<game>/address_registry.csv`. The schema and conventions are defined in [the registry guide](memory_maps/REGISTRY_GUIDE.md).

Cheat codes are collected separately in `research/cheat_codes/cheat_codes.csv`. They are treated as research leads, not proof of an address or structure. Record exact code strings and provenance, then verify candidate behavior through controlled experiments before promoting findings into an address registry.

Research status values and evidence requirements are documented in the registry guide. Detailed explanations and experiment records belong in Markdown.

## ROM identity

The canonical ROM filenames and cryptographic checksums are maintained in `rom_manifest/roms.csv`. ROM binaries themselves are not stored here.

## Development

This repository is private and research-oriented. Do not configure workflows to run automatically on pushes. Any test or workflow execution should be explicitly approved before it is started.
