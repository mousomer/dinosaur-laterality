import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_provenance import audit_errors, ROOT, read_csv

class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        def read(name):
            return read_csv(ROOT / "data" / (name + ".csv"))[1]
        self.pairs = read("bilateral_pairs")
        self.raw = read("braincase_replicates")
        self.derived = read("derived_braincase_pairs")
        self.audit = read("provenance_audit")
        self.sources = {r["source_id"]: r for r in read("sources")}

    def check(self, audit):
        return audit_errors(self.pairs, self.raw, self.derived, audit, self.sources)

    def test_complete_audit(self):
        self.assertEqual(self.check(self.audit), [])

    def test_missing_or_duplicate_evidence(self):
        self.assertTrue(self.check(self.audit[1:]))
        self.assertTrue(self.check(self.audit + self.audit[:1]))

    def test_changed_evidence(self):
        changed = dict(self.audit[0], source_left_or_value="999")
        self.assertTrue(self.check([changed, *self.audit[1:]]))

    def test_origin_conflict_quarantine(self):
        conflicted = [r for r in self.audit if r["origin_status"] == "origin_conflict"]
        self.assertEqual(len(conflicted), 1)
        self.assertEqual(conflicted[0]["effective_qc"], "excluded")
        altered = [dict(r, effective_qc="approved") if r in conflicted else r for r in self.audit]
        self.assertTrue(self.check(altered))

if __name__ == "__main__":
    unittest.main()
