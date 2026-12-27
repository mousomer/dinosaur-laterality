"""Structural and numeric validation; not a substitute for source review."""
import csv
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path
import math
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
FIELDS = "record_id source_id source_locator specimen_id taxon group region structure position metric left_raw right_raw original_unit left right unit flags qc_status verification notes".split()
FLAGS = set("ambiguous_position approximate cross_source_conflict different_view incomplete mixed_measurement_method photo_derived preservation_unreviewed preserved_length reconstructed_or_estimated reported_compression reported_damage reported_obscuration reported_pathology rounded_to_mm secondary_table single_reading source_side_conflict uncertain_count tooth_stage_unreviewed".split())
DISQUALIFYING = set("ambiguous_position cross_source_conflict different_view incomplete preserved_length reconstructed_or_estimated reported_compression reported_damage reported_obscuration reported_pathology source_side_conflict uncertain_count".split())

def read_csv(path):
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)

def normalize(raw, unit):
    tokens = re.findall(r"\d+(?:\.\d+)?", raw)
    if len(tokens) != 1 or re.search(r"-\s*\d", raw):
        raise ValueError(f"ambiguous magnitude: {raw!r}")
    value = Decimal(tokens[0])
    return value * (10 if unit == "cm" else 1)

def validate(rows, sources):
    errors = []
    ids = set()
    for r in rows:
        k = r["record_id"]
        def need(condition, message):
            if not condition: errors.append(f"{k}: {message}")
        need(k not in ids, "duplicate record_id")
        ids.add(k)
        need(r["source_id"] in sources, "unregistered source")
        need(r["source_id"] not in sources or sources[r["source_id"]]["status"] == "transcribed", "source not marked transcribed")
        need(all(r[x] for x in FIELDS if x not in ("position", "flags", "notes")), "blank required field")
        need(r["region"] in {"limb", "skull", "pelvis", "dentition", "braincase"}, "unknown region")
        need(r["original_unit"] in {"mm","cm","count","degree"}, "unknown original unit")
        need(r["unit"] == ("mm" if r["original_unit"] == "cm" else r["original_unit"]), "inconsistent units")
        flags = set(filter(None, r["flags"].split(";")))
        need(flags <= FLAGS, "unknown flag")
        need(r["qc_status"] in {"pending_review", "excluded", "approved"}, "invalid QC status")
        need(r["verification"] in {"single_transcription","independently_verified"}, "invalid verification")
        if r["qc_status"] == "approved":
            need(r["verification"] == "independently_verified", "approval requires independent verification")
            need(not (flags & (DISQUALIFYING | {"preservation_unreviewed","tooth_stage_unreviewed"})), "unresolved exclusion flags")
        if r["qc_status"] == "excluded":
            need(bool(flags), "excluded without flags")
        for side in ("left","right"):
            try:
                value = Decimal(r[side])
                need(value.is_finite() and value > 0, "nonpositive/nonfinite value")
                need(value == normalize(r[side + "_raw"], r["original_unit"]), "raw/normalized mismatch")
                if r["unit"] == "count":
                    need(value == value.to_integral_value(), "noninteger count")
            except Exception as e:
                errors.append(f"{k}: invalid {side} ({e})")
    return errors

def asymmetry(left, right, unit):
    """Signed dimensional asymmetry; not population or neural inference."""
    l, r = Decimal(left), Decimal(right)
    if l <= 0 or r <= 0:
        raise ValueError("positive values required")
    if unit == "degree":
        return r - l, None
    if unit not in ("mm", "count"):
        raise ValueError("unsupported unit")
    return r - l, 2 * (r - l) / (r + l)

def validate_replicates(raw, derived, sources):
    """Check that means are based on unique positive side-specific readings."""
    errors = []
    groups = defaultdict(dict)
    for r in raw:
        key = tuple(r[x] for x in ("source_id","source_locator","specimen_id","taxon","structure"))
        side = r["side"]
        if side not in {"left","right"} or r["source_id"] not in sources:
            errors.append(f"{key}: invalid side or source")
            continue
        idx = int(r["reading_index"])
        value = Decimal(r["value_mm"])
        if idx <= 0 or value <= 0 or not value.is_finite() or (side,idx) in groups[key]:
            errors.append(f"{key}: invalid or duplicate reading")
        groups[key][side,idx] = value
    seen = set()
    for r in derived:
        key = tuple(r[x] for x in ("source_id","source_locator","specimen_id","taxon","structure"))
        if key in seen or key not in groups:
            errors.append(f"{key}: missing/duplicate derived group")
        seen.add(key)
        for side in ("left","right"):
            values = [v for (s,i),v in groups[key].items() if s == side]
            if not values or len(values) != int(r["n_"+side]) or sum(values)/len(values) != Decimal(r[side+"_mm"]):
                errors.append(f"{key}: invalid {side} mean or reading count")
        if r["qc_status"] not in {"pending_review","excluded"}:
            errors.append(f"{key}: derived record not independently approved")
    if set(groups) != seen:
        errors.append("raw/derived group mismatch")
    return errors

def main():
    fields, rows = read_csv(ROOT / "data/bilateral_pairs.csv")
    if fields != FIELDS:
        sys.exit("ERROR: unexpected measurement schema")
    _, source_rows = read_csv(ROOT / "data/sources.csv")
    sources = {r["source_id"]:r for r in source_rows}
    if len(sources) != len(source_rows):
        sys.exit("ERROR: duplicate source IDs")
    errors = validate(rows, sources)
    _, raw = read_csv(ROOT / "data/braincase_replicates.csv")
    _, derived = read_csv(ROOT / "data/derived_braincase_pairs.csv")
    errors += validate_replicates(raw, derived, sources)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    print("Schema and numeric validation passed. Source accuracy and preservation are not certified.")
    print(f"{len(rows)} pairs; {len({r['specimen_id'] for r in rows})} specimen IDs; {len({r['taxon'] for r in rows})} taxon labels.")
    print(f"{len(raw)} raw braincase readings; {len(derived)} derived pairs (separate table).")
    print("Regions:", dict(Counter(r["region"] for r in rows)))
    print("QC:", dict(Counter(r["qc_status"] for r in rows)))
    print("Units:", dict(Counter(r["unit"] for r in rows)))
    print("Source status:", dict(Counter(r["status"] for r in source_rows)))
    print("Equal pairs:", sum(Decimal(r["left"]) == Decimal(r["right"]) for r in rows))
    print("Pairs by source:", dict(Counter(r["source_id"] for r in rows)))
    repeated = defaultdict(list)
    for r in rows:
        key = tuple(r[x] for x in ("specimen_id","structure","position","metric","unit"))
        repeated[key].append(r)
    for key, group in repeated.items():
        if len(group) > 1:
            print("REVIEW repeated trait:", key, [r["record_id"] for r in group])

if __name__ == "__main__":
    main()
