# Dinosaur laterality

Research dataset and methods for studying bilateral morphological asymmetry in fossil dinosaurs, with extant archosaurs and fossil avialans as comparative controls.

## Research question

Do homologous left/right structures exhibit reproducible, directionally biased asymmetry within or across dinosaur taxa? Can such patterns be distinguished from taphonomy, injury, measurement error, ontogeny and other non-neural explanations?

Morphological asymmetry alone does **not** establish neural or behavioral laterality.

## Initial data release (2026-12-27)

- 328 paired observations from 11 literature sources.
- 19 specimen identifiers and 12 reported taxa, including an early avialan comparator and Paraves of uncertain placement.
- 306 linear measurements, 21 tooth-position or other counts, one angle.
- 260 pending preservation and independent transcription review; 68 excluded from primary analysis. **Zero independently approved pairs yet.**
- 13 additional acquisition leads, including original 3D landmarks, CT models, and comparative measurements.
- Equal left/right values are retained. The whole research corpus is not yet a systematic sample.

| File | Purpose |
|---|---|
| [data/bilateral_pairs.csv](data/bilateral_pairs.csv) | Paired measurements with anatomical side, source locator, original values and QC status |
| [data/sources.csv](data/sources.csv) | Literature and dataset registry, links and access state |
| [docs/RESEARCH_PLAN.md](docs/RESEARCH_PLAN.md) | Hypotheses, design, inference limits |
| [docs/DATA_DICTIONARY.md](docs/DATA_DICTIONARY.md) | Schema, units and flags |
| [docs/ACQUISITION.md](docs/ACQUISITION.md) | Prioritized acquisition and independent review |
| [scripts/build_seed.py](scripts/build_seed.py) | Reproducible transcription of initial batch |
| [scripts/validate.py](scripts/validate.py) | Data validation and inventory |

## Reproduce

Python 3.10+; no third-party packages required.

```sh
python scripts/build_seed.py
python scripts/validate.py
python -m unittest discover -s tests -v
```

The build script regenerates the seed CSV; do not overwrite later manually reviewed records with it. Append new sources through documented importers and retain original values.

An investigation must use independently approved measurements, homologous landmark definitions, specimen-level clustering and appropriate phylogenetic controls. Neither the number of CSV rows nor an unequal fossil pair is evidence of population-level or brain asymmetry.

No redistribution license is assigned yet. Source articles, data and meshes retain their respective rights and conditions; do not assume public access grants redistribution rights.
