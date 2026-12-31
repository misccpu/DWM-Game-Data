import unittest

from scripts.validate_integrity import duplicate_values


class DuplicateValueTests(unittest.TestCase):
    def test_no_duplicates(self):
        self.assertEqual(duplicate_values(["1", "2", "3"]), [])

    def test_reports_each_duplicate_once(self):
        self.assertEqual(duplicate_values(["2", "1", "2", "1", "2"]), ["1", "2"])

    def test_empty_input(self):
        self.assertEqual(duplicate_values([]), [])


if __name__ == "__main__":
    unittest.main()
