# ROM Analyzer

**Version:** 0.1.0  
**Runtime:** Python 3.10+  
**Dependencies:** Python standard library only  
**Safety:** Read-only; never writes to or patches the input ROM.

The ROM Analyzer produces a reproducible structural and integrity report for a Game Boy or Game Boy Color ROM. It is the first-stage inspection tool; it does not disassemble code or infer the meaning of unknown game data.

## Functions

| Function | Purpose |
|---|---|
| `calculate_checksums(path)` | Streams the file and calculates byte size, SHA-1, SHA-256, and CRC32. |
| `parse_cartridge_header(data)` | Parses the entry point, Nintendo logo, title/manufacturer, CGB/SGB flags, cartridge type, ROM/RAM size codes, destination, licensee, and version. |
| `validate_header(data, header)` | Checks Nintendo logo bytes, header checksum, global checksum, and declared ROM size against actual file size. |
| `analyze_banks(data, bank_size=0x4000)` | Hashes each 16 KiB bank; reports offsets, zero-filled/FF-filled banks, and identical bank groups. |
| `load_manifest(path)` | Loads the project CSV manifest. Accepts lowercase or uppercase SHA checksum column headings. |
| `verify_manifest(path, manifest_path)` | Identifies a ROM by SHA-1 (filename fallback) and compares size, SHA-1, SHA-256, CRC32, and filename. |
| `analyze_rom(path, manifest_path=None)` | Combines checksums, header parsing, validation, bank analysis, and optional manifest verification. |
| `write_bank_csv(report, output_path)` | Exports per-bank details from an analysis report to CSV. |

## Command-line usage

Run from the repository root:

```powershell
python tools/rom_analyzer/rom_analyzer.py "C:\DWM_ROM_Archive\Dragon Warrior Monsters (USA, Europe) (SGB Enhanced) (GB Compatible).gbc" --manifest rom_manifest/roms.csv --json-out out/dwm1_rom_report.json --bank-csv out/dwm1_banks.csv
```

Analyze another ROM by changing the input path and output names. Create the output directory first; the tool does not create parent directories automatically.

Exit codes:

- `0`: analysis completed and header checks passed; manifest also matched when supplied.
- `1`: analysis completed, but one or more header validity checks failed.
- `2`: manifest mismatch/unknown ROM or an input/output error.

## Report interpretation

- **Manifest verification** establishes whether the file matches a recorded canonical ROM identity. A filename match alone is not sufficient for verification.
- **Header checks** validate standard cartridge metadata and checksums. They do not prove physical cartridge provenance or game authenticity.
- **Bank hashes** identify exact byte-for-byte bank contents. A zero-filled bank is reported as such, not automatically classified as unused.
- **Bank offsets** are file offsets. For standard 16 KiB ROM banks, CPU mapping still depends on the active memory-bank-controller state.

## Scope and limitations

This initial version supports standard Game Boy ROM-size header codes and common cartridge-type labels, including MBC5. Unknown header codes are reported rather than guessed. It does not yet parse MBC registers, disassemble instructions, identify game-specific tables, or inspect live emulator RAM.

The analyzer reads the ROM bytes only. JSON and CSV outputs are separate files supplied by the user.
