# Acquisition and review backlog

The initial scan is a pilot, not an exhaustive systematic review. Prioritize sources with paired measurements regardless of asymmetry magnitude.

| Priority | Source ID | Next work |
|---|---|---|
| 0 | All 11 transcribed sources | Independently re-read every value, table header, metric, qualifier and specimen; record reviewer and date; review preservation; resolve repeated or conflicting source labels. |
| 1 | watanabe2021 | Obtain raw bilateral landmarks rather than unilateral or symmetrized analysis coordinates; map homologous landmarks, original scale, specimen IDs and preservation. |
| 1 | hedrick2019 | Obtain original repeat measurements and landmark workbook for Psittacosaurus and extant controls; separate shape asymmetry from actual size. |
| 1 | smith2005dental | Read appendix for explicitly paired homologous tooth dimensions within the same specimen; exclude composite or uncertain side values. |
| 1 | odp2010 | Recover original archived specimen-level ornithischian spreadsheet; original links failed on initial attempt. Confirm that distinct sides are actually retained. |
| 2 | voris2025, lautenschlager2021, sinovenator2023 | Acquire CT/mesh data into external storage if permitted; check scale, laterality, segmentation, mirrored/reconstructed areas and actual pairing. |
| 2 | king2024, cranial_models | Determine whether original left/right data survive alignment and reconstruction. |
| 2 | extant_tooth | Acquire comparable extant bilateral counts with individual identity and separation from fossil data. |
| 3 | mateus2006, ceratosaurus2005 | Locate quantitative underlying measurements or accessible original specimen models, rather than treating qualitative reports as data. |
| 3 | trackways2016 | Develop distinct trace/behavior table; never conflate with skeletal dimensions. |

## Ingestion procedure

1. Register source DOI/URL, version, authors, access date, rights and data locator.
2. Retain originals in an external immutable store with SHA-256 checksums (no restricted full papers or large meshes in Git).
3. Identify source specimen IDs, aliases, side convention, anatomical position, metric definitions, units and missingness.
4. Extract all available homologous pairs under the eligibility rule, including ties. Log single-side and excluded entries in future acquisition manifests; do not infer missing sides.
5. Preserve raw values, source locator, qualifiers, normalization and import script. Record precisely which pages/tables were screened; source-level completeness is a separate field in future acquisition manifests.
6. Independent reviewer compares with source and evaluates preservation. Record review in a versioned audit trail, then approve only eligible records.
7. Validate schema and changes. Retain unresolved cross-source disagreement and do not average across publications until reconciled.
8. For derived 3D values, version mesh/scan and landmark identifiers, transformations, orientation, calibration, algorithm and repeated-measure error. Keep source measurements distinct from computational derivations.

## Search strategy expansion

Use combinations of Dinosauria, tyrannosaurid, ceratopsian, ornithopod, sauropod, theropod, specimen, osteology, measurements, left/right, bilateral, asymmetry, skull, limb, manus, pes, dentary, orbit, labyrinth, endocast and supplementary data. Search source article tables, supplements, major repositories and museum specimen catalogues. Log search date, queries, screening decisions, access failures and exclusion reasons to support a future systematic review.
