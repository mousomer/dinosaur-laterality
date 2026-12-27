"""Validate the versioned citation audit against canonical data, not live websites."""
from collections import Counter
from decimal import Decimal
from urllib.parse import urlparse
import sys
from validate import ROOT, read_csv, normalize, validate, validate_replicates

ORIGIN = {"origin_direct", "origin_matched", "origin_conflict", "origin_partial",
          "origin_unverified", "origin_derived"}

def raw_key(row):
    return "|".join(row[k] for k in ("source_id", "specimen_id", "structure", "side", "reading_index"))

def derived_key(row):
    return "|".join(row[k] for k in ("source_id", "specimen_id", "structure"))

def is_url(value):
    p = urlparse(value)
    return p.scheme == "https" and bool(p.netloc)

def audit_errors(pairs, raw, derived, audit, sources):
    errors = validate(pairs, sources) + validate_replicates(raw, derived, sources)
    expected = {("pair", r["record_id"]): r for r in pairs}
    expected.update({("raw", raw_key(r)): r for r in raw})
    expected.update({("derived", derived_key(r)): r for r in derived})
    seen = set()
    for a in audit:
        key = a["record_kind"], a["record_key"]
        def need(condition, message):
            if not condition:
                errors.append(f"{key}: {message}")
        need(key not in seen, "duplicate audit key")
        seen.add(key)
        if key not in expected:
            need(False, "audit record has no canonical row")
            continue
        row = expected[key]
        need(row["source_id"] == a["source_id"] and a["source_id"] in sources, "source mismatch")
        need(is_url(a["checked_url"]) and bool(a["cell_locator"]), "missing evidence address")
        need(a["comparison"] == "matched", "unresolved comparison with cited publication")
        need(a["origin_status"] in ORIGIN and bool(a["source_tier"]), "unknown source origin")
        if key[0] == "pair":
            need((a["source_left_or_value"], a["source_right"], a["source_unit"]) ==
                 (row["left_raw"], row["right_raw"], row["original_unit"]), "source cells differ")
            need(a["origin_status"] != "origin_derived", "published pair marked derived")
            effective_qc = "excluded" if a["origin_status"] == "origin_conflict" else row["qc_status"]
            need(a["effective_qc"] == effective_qc, "incorrect effective QC")
        elif key[0] == "raw":
            need(a["source_left_or_value"] == row["value_mm"] and not a["source_right"] and
                 a["source_unit"] == "mm", "reading differs")
        else:
            need(a["origin_status"] == "origin_derived" and a["source_unit"] == "mm", "derived mislabeled")
            need((Decimal(a["source_left_or_value"]), Decimal(a["source_right"])) ==
                 (Decimal(row["left_mm"]), Decimal(row["right_mm"])), "derived means differ")
        origin = a["origin_status"]
        if origin in {"origin_matched", "origin_conflict", "origin_partial", "origin_unverified"}:
            need(is_url(a["origin_url"]) and bool(a["origin_locator"]), "missing originating source")
        if origin in {"origin_matched", "origin_conflict"}:
            try:
                original = tuple(normalize(a[k], a["origin_unit"]) for k in ("origin_left", "origin_right"))
                cited = tuple(normalize(a[k], a["source_unit"]) for k in ("source_left_or_value", "source_right"))
                need((original == cited) == (origin == "origin_matched"), "incorrect origin comparison")
            except (ValueError, ArithmeticError):
                need(False, "invalid origin cells")
        if origin in {"origin_conflict", "origin_partial", "origin_unverified"}:
            need(a["effective_qc"] != "approved" and bool(a["notes"]), "unresolved origin must not be approved")
        if a["effective_qc"] == "approved":
            need(row.get("verification") == "independently_verified", "independent review required")
    if set(expected) != seen:
        errors.append(f"Missing audit keys: {sorted(set(expected)-seen)}")
    return errors

def main():
    def read(name):
        return read_csv(ROOT / "data" / (name + ".csv"))[1]
    pairs, raw, derived, audit = (read(n) for n in ("bilateral_pairs", "braincase_replicates",
                                                   "derived_braincase_pairs", "provenance_audit"))
    sources = {r["source_id"]: r for r in read("sources")}
    errors = audit_errors(pairs, raw, derived, audit, sources)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    print(f"Audit coverage: {len(audit)} of {len(pairs)+len(raw)+len(derived)} records.")
    print("Origin status:", dict(Counter(a["origin_status"] for a in audit)))
    print("Effective pair QC:", dict(Counter(a["effective_qc"] for a in audit if a["record_kind"] == "pair")))
    print("Checks passed against saved evidence; no live-source or biological certification.")

if __name__ == "__main__":
    main()
