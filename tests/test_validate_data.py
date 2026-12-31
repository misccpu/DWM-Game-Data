import unittest

from scripts.validate_data import allows_null, convert_cell, load_registry


class CsvConversionTests(unittest.TestCase):
    def test_integer_conversion(self):
        self.assertEqual(convert_cell("42", {"type": "integer"}), 42)

    def test_decimal_is_not_silently_truncated(self):
        with self.assertRaises(ValueError):
            convert_cell("4.2", {"type": "integer"})

    def test_nullable_blank_becomes_none(self):
        self.assertTrue(allows_null({"type": ["integer", "null"]}))
        self.assertIsNone(convert_cell("", {"type": ["integer", "null"]}))

    def test_non_nullable_blank_remains_empty_string(self):
        self.assertEqual(convert_cell("", {"type": "string"}), "")

    def test_boolean_conversion(self):
        self.assertTrue(convert_cell("1", {"type": "boolean"}))
        self.assertFalse(convert_cell("0", {"type": "boolean"}))


class RegistryTests(unittest.TestCase):
    def test_registry_contains_expected_dataset_count(self):
        datasets = load_registry()
        self.assertEqual(len(datasets), 21)
        self.assertEqual(len({item["path"] for item in datasets}), 21)

    def test_each_registry_entry_has_existing_schema_path(self):
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        for item in load_registry():
            self.assertTrue((root / item["schema"]).is_file(), item["schema"])


if __name__ == "__main__":
    unittest.main()
