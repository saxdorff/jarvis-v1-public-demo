import unittest

from demo import normalize_title


class NormalizeTitleTests(unittest.TestCase):
    def test_trims_outer_whitespace_and_lowercases(self):
        self.assertEqual(normalize_title("  Mixed Case  "), "mixed case")

    def test_whitespace_only_becomes_empty(self):
        self.assertEqual(normalize_title(" \t\n"), "")
