#!/usr/bin/env python3
"""Read-only Game Boy / Game Boy Color ROM analyzer (standard library only)."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
import zlib
from collections import defaultdict
from pathlib import Path
from typing import Any

VERSION = "0.1.0"
BANK_SIZE = 0x4000
NINTENDO_LOGO = bytes.fromhex(
    "CEED6666CC0D000B03730083000C000D0008111F8889000EDCCC6EE6DDDDD999"
    "BBBB67636E0EECCCDDDC999FBBB9333E"
)
ROM_SIZE_BYTES = {
    0x00: 32*1024, 0x01: 64*1024, 0x02: 128*1024, 0x03: 256*1024,
    0x04: 512*1024, 0x05: 1024*1024, 0x06: 2*1024*1024,
    0x07: 4*1024*1024, 0x08: 8*1024*1024,
    0x52: 1152*1024, 0x53: 1280*1024, 0x54: 1536*1024,
}
RAM_SIZE_BYTES = {0x00: 0, 0x01: 2*1024, 0x02: 8*1024,
                  0x03: 32*1024, 0x04: 128*1024, 0x05: 64*1024}
CARTRIDGE_TYPES = {
    0x00: "ROM ONLY", 0x01: "MBC1", 0x02: "MBC1+RAM",
    0x03: "MBC1+RAM+BATTERY", 0x05: "MBC2", 0x06: "MBC2+BATTERY",
    0x08: "ROM+RAM", 0x09: "ROM+RAM+BATTERY",
    0x0F: "MBC3+TIMER+BATTERY", 0x10: "MBC3+TIMER+RAM+BATTERY",
    0x11: "MBC3", 0x12: "MBC3+RAM", 0x13: "MBC3+RAM+BATTERY",
    0x19: "MBC5", 0x1A: "MBC5+RAM", 0x1B: "MBC5+RAM+BATTERY",
    0x1C: "MBC5+RUMBLE", 0x1D: "MBC5+RUMBLE+RAM",
    0x1E: "MBC5+RUMBLE+RAM+BATTERY",
}


def calculate_checksums(path: str | Path) -> dict[str, Any]:
    """Stream a file and calculate size, SHA-1, SHA-256, and CRC32."""
    sha1, sha256, crc, size = hashlib.sha1(), hashlib.sha256(), 0, 0
    with Path(path).open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            size += len(chunk)
            sha1.update(chunk)
            sha256.update(chunk)
            crc = zlib.crc32(chunk, crc)
    return {"size_bytes": size, "sha1": sha1.hexdigest(),
            "sha256": sha256.hexdigest(), "crc32": f"{crc & 0xFFFFFFFF:08x}"}


def _text(raw: bytes) -> str:
    return raw.split(b"\0", 1)[0].decode("ascii", errors="replace").strip()


def parse_cartridge_header(data: bytes) -> dict[str, Any]:
    """Decode standard cartridge header fields from ROM bytes."""
    if len(data) < 0x150:
        raise ValueError(f"ROM is too short for a cartridge header: {len(data)} bytes")
    cgb = data[0x143]
    # CGB cartridges use 0134-013E for title and 013F-0142 for manufacturer.
    title_end = 0x13F if cgb in (0x80, 0xC0) else 0x144
    rom_code, ram_code, cart_code = data[0x148], data[0x149], data[0x147]
    return {
        "entry_point_hex": data[0x100:0x104].hex(" ").upper(),
        "nintendo_logo_valid": data[0x104:0x134] == NINTENDO_LOGO,
        "title": _text(data[0x134:title_end]),
        "manufacturer_code": _text(data[0x13F:0x143]) if cgb in (0x80, 0xC0) else None,
        "cgb_flag_hex": f"0x{cgb:02X}",
        "cgb_support": {0x00: "No", 0x80: "Yes", 0xC0: "Required"}.get(cgb, "Unrecognized flag"),
        "sgb_flag_hex": f"0x{data[0x146]:02X}",
        "sgb_support": data[0x146] == 0x03,
        "cartridge_type_hex": f"0x{cart_code:02X}",
        "cartridge_type": CARTRIDGE_TYPES.get(cart_code, "Unknown cartridge type"),
        "rom_size_code_hex": f"0x{rom_code:02X}",
        "declared_rom_size_bytes": ROM_SIZE_BYTES.get(rom_code),
        "declared_rom_banks": ROM_SIZE_BYTES.get(rom_code, 0)//BANK_SIZE or None,
        "ram_size_code_hex": f"0x{ram_code:02X}",
        "declared_ram_size_bytes": RAM_SIZE_BYTES.get(ram_code),
        "destination_code_hex": f"0x{data[0x14A]:02X}",
        "old_licensee_code_hex": f"0x{data[0x14B]:02X}",
        "version": data[0x14C],
        "header_checksum_stored": f"0x{data[0x14D]:02X}",
        "global_checksum_stored": f"0x{int.from_bytes(data[0x14E:0x150], 'big'):04X}",
    }


def validate_header(data: bytes, header: dict[str, Any]) -> dict[str, Any]:
    """Validate logo, header checksum, global checksum, and declared file size."""
    checksum = 0
    for value in data[0x134:0x14D]:
        checksum = (checksum - value - 1) & 0xFF
    stored_global = int.from_bytes(data[0x14E:0x150], "big")
    calculated_global = (sum(data[:0x14E]) + sum(data[0x150:])) & 0xFFFF
    declared = header["declared_rom_size_bytes"]
    return {
        "nintendo_logo_valid": header["nintendo_logo_valid"],
        "header_checksum_valid": checksum == data[0x14D],
        "header_checksum_calculated": f"0x{checksum:02X}",
        "global_checksum_valid": calculated_global == stored_global,
        "global_checksum_calculated": f"0x{calculated_global:04X}",
        "declared_rom_size_matches_file": declared == len(data) if declared is not None else None,
    }


def analyze_banks(data: bytes, bank_size: int = BANK_SIZE) -> dict[str, Any]:
    """Hash each bank and identify zero/FF-filled and duplicate banks."""
    if bank_size <= 0:
        raise ValueError("bank_size must be positive")
    banks, zero, ff = [], [], []
    hashes: dict[str, list[int]] = defaultdict(list)
    for index, offset in enumerate(range(0, len(data), bank_size)):
        bank = data[offset:offset+bank_size]
        digest = hashlib.sha1(bank).hexdigest()
        is_zero = bool(bank) and not any(bank)
        is_ff = bool(bank) and all(b == 0xFF for b in bank)
        hashes[digest].append(index)
        if is_zero: zero.append(index)
        if is_ff: ff.append(index)
        banks.append({"bank": index, "bank_hex": f"0x{index:03X}",
                      "file_offset": offset, "file_offset_hex": f"0x{offset:06X}",
                      "size_bytes": len(bank), "sha1": digest,
                      "all_zero": is_zero, "all_ff": is_ff})
    return {"bank_size_bytes": bank_size, "bank_count": len(banks),
            "zero_filled_bank_indices": zero, "zero_filled_bank_count": len(zero),
            "ff_filled_bank_indices": ff, "ff_filled_bank_count": len(ff),
            "duplicate_bank_groups": [v for v in hashes.values() if len(v) > 1],
            "banks": banks}


def load_manifest(path: str | Path) -> list[dict[str, str]]:
    """Load manifest CSV, accepting uppercase or hyphenated checksum headings."""
    with Path(path).open("r", encoding="utf-8-sig", newline="") as stream:
        rows = []
        for raw in csv.DictReader(stream):
            row = {k.strip().lower().replace("-", "_"): v for k, v in raw.items() if k}
            if "sha1" not in row and "sha_1" in row: row["sha1"] = row["sha_1"]
            if "sha256" not in row and "sha_256" in row: row["sha256"] = row["sha_256"]
            rows.append(row)
        return rows


def verify_manifest(path: str | Path, manifest_path: str | Path) -> dict[str, Any]:
    """Identify by SHA-1 (fallback filename) and compare recorded fingerprints."""
    rom_path = Path(path)
    actual = calculate_checksums(rom_path)
    entries = load_manifest(manifest_path)
    match = next((e for e in entries if e.get("sha1", "").lower() == actual["sha1"]), None)
    if match is None:
        match = next((e for e in entries if e.get("filename") == rom_path.name), None)
    if match is None:
        return {"matched": False, "status": "unknown_rom",
                "message": "No manifest entry matches this ROM's SHA-1 or filename.",
                "actual": actual}
    checks = {
        "filename_matches": match.get("filename") == rom_path.name,
        "size_matches": int(match.get("size_bytes", -1)) == actual["size_bytes"],
        "sha1_matches": match.get("sha1", "").lower() == actual["sha1"],
        "sha256_matches": match.get("sha256", "").lower() == actual["sha256"],
        "crc32_matches": match.get("crc32", "").lower() == actual["crc32"],
    }
    verified = (checks["size_matches"] and checks["sha1_matches"]\n                and checks["sha256_matches"] and checks["crc32_matches"])
    return {"matched": verified, "status": "verified" if verified else "manifest_mismatch",
            "game_id": match.get("game_id"), "game_title": match.get("game_title"),
            "region": match.get("region"), "checks": checks,
            "actual": actual, "expected": match}


def analyze_rom(path: str | Path, manifest_path: str | Path | None = None) -> dict[str, Any]:
    """Build a complete read-only report for one ROM."""
    path = Path(path)
    data = path.read_bytes()
    header = parse_cartridge_header(data)
    report = {"analyzer_version": VERSION, "file": path.name,
              "checksums": calculate_checksums(path), "header": header,
              "validation": validate_header(data, header),
              "banks": analyze_banks(data)}
    if manifest_path is not None:
        report["manifest_verification"] = verify_manifest(path, manifest_path)
    return report


def write_bank_csv(report: dict[str, Any], output_path: str | Path) -> None:
    """Export per-bank details to CSV."""
    fields = ["bank", "bank_hex", "file_offset", "file_offset_hex",
              "size_bytes", "sha1", "all_zero", "all_ff"]
    with Path(output_path).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(report["banks"]["banks"])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only Game Boy / Game Boy Color ROM analyzer")
    parser.add_argument("rom", type=Path, help="Path to a .gb or .gbc ROM file")
    parser.add_argument("--manifest", type=Path, help="CSV manifest to verify against")
    parser.add_argument("--json-out", type=Path, help="Write complete analysis report as JSON")
    parser.add_argument("--bank-csv", type=Path, help="Write per-bank details as CSV")
    args = parser.parse_args(argv)
    try:
        report = analyze_rom(args.rom, args.manifest)
        rendered = json.dumps(report, indent=2)
        if args.json_out: args.json_out.write_text(rendered + "\n", encoding="utf-8")
        else: print(rendered)
        if args.bank_csv: write_bank_csv(report, args.bank_csv)
        if args.manifest and not report["manifest_verification"]["matched"]: return 2
        valid_checks = [v for k, v in report["validation"].items() if k.endswith("_valid")]
        return 0 if all(valid_checks) else 1
    except (OSError, ValueError, csv.Error) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
