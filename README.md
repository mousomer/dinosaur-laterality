# Dinosaur laterality

Research dataset and methods for studying bilateral morphological asymmetry in fossil dinosaurs, with extant archosaurs and fossil avialans as comparative controls.

## Research question

Do homologous left/right structures exhibit reproducible, directionally biased asymmetry within or across dinosaur taxa? Can such patterns be distinguished from taphonomy, injury, measurement error, ontogeny and other non-neural explanations?

Morphological asymmetry alone does **not** establish neural or behavioral laterality.

## Data release: batch 02 (2026-12-27)

- 492 bilateral pairs transcribed from 19 sources, up from 328.
- 31 distinct specimen identifiers in the direct-pair table, up from 19; one additional braincase specimen in the replicate/derived tables (32 across all measurement tables). Catalog aliases and biological independence remain to be verified.
- 236 skull, 58 dentition, 4 braincase, 180 limb and 14 pelvic direct pairs.
- 30 separate raw inner-ear diameter readings from Malawisaurus; three side-mean pairs derived from those readings, not 15 independent pairs.
- Historical batch QC: 309 direct pairs pending review and 183 excluded. After the provenance audit overlay: **308 pending and 184 excluded**; 3 derived pairs pending review. Zero independently approved pairs.
- 470 linear, 21 count and one angular direct measurements; 31 equal-sided pairs retained.
- Source registry tracks 34 sources; acquisition manifest records access failures and screening decisions. Unilateral, presymmetrized, averaged or gated arrays are not imported as bilateral observations.

## Provenance audit (2026-12-27)

All 525 measurement records have individually keyed citation evidence and matching values (or recalculated derived means). Of the 492 direct pairs, 489 have matching first-hand or corroborated originating-source measurements; one originating-source discrepancy, one earlier side attribution and one unrecovered original remain unresolved. The audit quarantines the additional conflict without rewriting historical source values. Source verification is not independent scientific approval. See [the full audit](docs/PROVENANCE_AUDIT.md), and join the ledger to canonical records using record_id for effective QC.

| File | Purpose |
|---|---|
| [data/provenance_audit.csv](data/provenance_audit.csv) | Per-record source cells, original source trace, precise locators and effective QC |
| [docs/PROVENANCE_AUDIT.md](docs/PROVENANCE_AUDIT.md) | Claim audit, source coverage, exceptions and review limitations |
| [scripts/validate_provenance.py](scripts/validate_provenance.py) | Enforce row-level audit coverage, numeric consistency and quarantine |
| [data/bilateral_pairs.csv](data/bilateral_pairs.csv) | Paired measurements with anatomical side, source locator, original values and QC status |
| [data/braincase_replicates.csv](data/braincase_replicates.csv) | Raw side-specific canal diameter readings |
| [data/derived_braincase_pairs.csv](data/derived_braincase_pairs.csv) | Reproducible side means, kept apart from published pairs |
| [data/dataset_manifest.csv](data/dataset_manifest.csv) | Dataset acquisition and eligibility inventory |
| [docs/BATCH02.md](docs/BATCH02.md) | Source-specific screening and next acquisition priorities |
| [data/sources.csv](data/sources.csv) | Literature and dataset registry, links and access state |
| [docs/RESEARCH_PLAN.md](docs/RESEARCH_PLAN.md) | Hypotheses, design, inference limits |
| [docs/DATA_DICTIONARY.md](docs/DATA_DICTIONARY.md) | Schema, units and flags |
| [docs/ACQUISITION.md](docs/ACQUISITION.md) | Prioritized acquisition and independent review |
| [scripts/build_seed.py](scripts/build_seed.py) | Reproducible transcription of initial batch |
| [scripts/build_batch02.py](scripts/build_batch02.py) | Recreate both batches and braincase replicate/derived tables |
| [scripts/validate.py](scripts/validate.py) | Data validation and inventory |

## Reproduce

Python 3.10+; no third-party packages required.

```sh
python scripts/build_batch02.py
python scripts/validate.py
python scripts/validate_provenance.py
python -m unittest discover -s tests -v
```

The batch-02 build script imports the seed transcription and regenerates the complete current corpus. Do not run the seed script alone on the current release: it replaces the canonical CSV with only the initial batch. Do not overwrite subsequent independently reviewed records with an old generator. Append new sources through documented importers and retain original values.

An investigation must use independently approved measurements, homologous landmark definitions, specimen-level clustering and appropriate phylogenetic controls. Neither the number of CSV rows nor an unequal fossil pair is evidence of population-level or brain asymmetry.

No redistribution license is assigned yet. Source articles, data and meshes retain their respective rights and conditions; do not assume public access grants redistribution rights.
