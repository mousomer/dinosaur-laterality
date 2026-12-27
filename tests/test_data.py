import sys
import unittest
from pathlib import Path
from decimal import Decimal

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate import ROOT, read_csv, validate, normalize, asymmetry

class DataTests(unittest.TestCase):
    def setUp(self):
        _, self.rows = read_csv(ROOT / "data/bilateral_pairs.csv")
        _, sources = read_csv(ROOT / "data/sources.csv")
        self.sources = {r["source_id"]:r for r in sources}

    def test_seed_valid(self):
        self.assertEqual(validate(self.rows, self.sources), [])

    def test_source_side_order(self):
        row = next(r for r in self.rows if r["source_id"]=="tschopp2015" and r["structure"]=="radius")
        self.assertEqual((row["left"],row["right"]),("434","464"))

    def test_conversion_and_sign(self):
        self.assertEqual(normalize("ca. 188", "cm"), Decimal(1880))
        self.assertEqual(asymmetry("90","110","mm"), (Decimal(20),Decimal("0.2")))
        self.assertEqual(asymmetry("110","90","mm"), (Decimal(-20),Decimal("-0.2")))
        self.assertEqual(asymmetry("10","10","count"), (Decimal(0),Decimal(0)))
        self.assertEqual(asymmetry("40","45","degree"), (Decimal(5),None))

    def test_approval_and_duplicates_rejected(self):
        r=dict(self.rows[0],qc_status="approved")
        self.assertTrue(validate([r],self.sources))
        self.assertTrue(validate([self.rows[0],self.rows[0]],self.sources))

if __name__ == "__main__":
    unittest.main()
