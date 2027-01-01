"""Unit tests for the read-only ROM analyzer."""
import csv
import tempfile
import unittest
from pathlib import Path

from rom_analyzer import (
    BANK_SIZE,
    NINTENDO_LOGO,
    analyze_banks,
    analyze_rom,
    calculate_checksums,
    parse_cartridge_header,
    validate_header,
    verify_manifest,
)


def make_test_rom() -> bytes:
    data = bytearray(BANK_SIZE * 2)
    data[0x100:0x104] = bytes.fromhex("00 C3 50 01")
    data[0x104:0x134] = NINTENDO_LOGO
    data[0x134:0x13F] = b"TEST ROM   "
    data[0x13F:0x143] = b"TST1"
    data[0x143] = 0x80
    data[0x146] = 0x03
    data[0x147] = 0x1B
    data[0x148] = 0x00  # 32 KiB
    data[0x149] = 0x02  # 8 KiB RAM
    checksum = 0
    for value in data[0x134:0x14D]:
        checksum = (checksum - value - 1) & 0xFF
    data[0x14D] = checksum
    global_sum = (sum(data[:0x14E]) + sum(data[0x150:])) & 0xFFFF
    data[0x14E:0x150] = global_sum.to_bytes(2, "big")
    return bytes(data)


class RomAnalyzerTests(unittest.TestCase):
    def test_checksums_match_known_values(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sample.bin"
            path.write_bytes(b"abc")
            result = calculate_checksums(path)
            self.assertEqual(result["size_bytes"], 3)
            self.assertEqual(result["sha1"], "a9993e364706816aba3e25717850c26c9cd0d89d")
            self.assertEqual(result["sha256"], "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
            self.assertEqual(result["crc32"], "352441c2")

    def test_header_parse_and_validation(self):
        data = make_test_rom()
        header = parse_cartridge_header(data)
        validation = validate_header(data, header)
        self.assertEqual(header["title"], "TEST ROM")
        self.assertEqual(header["manufacturer_code"], "TST1")
        self.assertEqual(header["cartridge_type"], "MBC5+RAM+BATTERY")
        self.assertTrue(all(value is True for key, value in validation.items() if key.endswith("_valid")))
        self.assertTrue(validation["declared_rom_size_matches_file"])

    def test_bank_analysis(self):
        data = bytes(BANK_SIZE) + bytes([0xFF]) * BANK_SIZE + bytes(BANK_SIZE)
        result = analyze_banks(data)
        self.assertEqual(result["bank_count"], 3)
        self.assertEqual(result["zero_filled_bank_indices"], [0, 2])
        self.assertEqual(result["ff_filled_bank_indices"], [1])
        self.assertEqual(result["duplicate_bank_groups"], [[0, 2]])

    def test_manifest_verification(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            rom = root / "sample.gbc"
            rom.write_bytes(make_test_rom())
            checksums = calculate_checksums(rom)
            manifest = root / "roms.csv"
            with manifest.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=[
                    "game_id", "game_title", "region", "filename", "size_bytes",
                    "sha1", "sha256", "crc32",
                ])
                writer.writeheader()
                writer.writerow({
                    "game_id": "TEST", "game_title": "Test ROM", "region": "Test",
                    "filename": rom.name, **checksums,
                })
            result = verify_manifest(rom, manifest)
            self.assertTrue(result["matched"])
            self.assertEqual(result["status"], "verified")
            self.assertTrue(analyze_rom(rom, manifest)["manifest_verification"]["matched"])


if __name__ == "__main__":
    unittest.main()
