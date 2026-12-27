import sys
import unittest
from pathlib import Path
from decimal import Decimal

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate import ROOT, read_csv, validate, normalize, asymmetry, validate_replicates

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

    def test_braincase_replicates(self):
        _, raw = read_csv(ROOT / "data/braincase_replicates.csv")
        _, pairs = read_csv(ROOT / "data/derived_braincase_pairs.csv")
        self.assertEqual(len(raw), 30)
        self.assertEqual(len(pairs), 3)
        self.assertEqual(validate_replicates(raw, pairs, self.sources), [])
        changed = [dict(pairs[0], left_mm="99"), *pairs[1:]]
        self.assertTrue(validate_replicates(raw, changed, self.sources))
        self.assertTrue(validate_replicates([*raw,raw[0]], pairs, self.sources))

    def test_batch02_provenance(self):
        tap = next(r for r in self.rows if r["source_id"]=="wilson2016" and r["structure"]=="skull")
        self.assertEqual((tap["left_raw"],tap["right_raw"],tap["left"],tap["right"]),("39.8","44.1","398.0","441.0"))
        self.assertEqual(tap["qc_status"],"excluded")
        ear = [r for r in self.rows if r["source_id"]=="lautenschlager2012"]
        self.assertEqual(len({r["specimen_id"] for r in ear}),2)
        self.assertEqual([(r["left"],r["right"]) for r in ear],[("12.85","13.79"),("13.80","11.92")])
        self.assertEqual(len([r for r in self.rows if r["source_id"]=="smith2005dental" and r["qc_status"]=="excluded"]),8)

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
