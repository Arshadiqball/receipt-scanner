import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import receipt_scanner as m
class T(unittest.TestCase):
    def test_parse(self):
        got = m.parse("""merchant: sample-merchant
total: sample-total
tax: sample-tax""")
        self.assertEqual(got["merchant"], "sample-merchant")
        self.assertEqual(len(got), 3)
    def test_missing(self):
        with self.assertRaises(ValueError):
            m.parse("merchant: only")
    def test_blank_value(self):
        with self.assertRaises(ValueError):
            m.parse("merchant: ")
