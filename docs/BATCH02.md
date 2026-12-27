# Acquisition batch 02 — 2026-12-27

## Imported measurements

164 additional direct pairs; 12 new specimen identifiers in the direct table, plus Mal-202-1 in the separate braincase tables. This is not a verified count of biological individuals. All are single transcription; 49 direct pairs are pending review, 115 excluded. Retain symmetric pairs and damaged cases rather than selecting on asymmetry.

| Source | Specimen(s) | Direct pairs | QC |
|---|---|---:|---|
| Lautenschlager et al. 2012, T1 | UMNH VP 15000, 15001 | 2 | Pending |
| Brown et al. 2020, T1 | TMP 2009.080.0001 | 11 | Pending |
| Holmes et al. 2020, T1 | UALVP 55900 | 37 | 5 pending; 32 excluded (frill) |
| Martínez et al. 2016, T1 | MDT-PV 2 (already in seed) | 16 | Excluded, conservative deformation review |
| Wilson et al. 2016, T2 | MZSP-PV 807 | 20 | Excluded, deformation |
| Leahey et al. 2015, Appendix 1 | QM F18101 | 33 | Excluded, crushing |
| Mannion et al. 2023, T1 | AODF 0906 | 6 | 1 pending; 5 incomplete |
| Smith et al. 2005, Appendix A | UMNHVP7819, AMNH 1753, FMNHPR2100, NCSM 14345 | 20 | 12 pending; 8 regression-estimated |
| Boyd & Pagnac 2015, T1 | SDSM 8656 | 19 | 18 pending; 1 incomplete |

Malawisaurus (Mal-202-1): 30 numerical measurements (three canals, two sides, five readings each). Computed three side-mean pairs in a dedicated derived table. The paper's combined mean is not a side-specific measurement. No cross-side correspondence between repeat indices is assumed. The adult braincase is reported well preserved; model smoothing, segmentation and local preservation still require review.

Smith Appendix A: screened explicitly side-labelled, numbered tooth positions, matching exact taxon/specimen/position. Matched five bilateral positions. Visually inspected pp. 722 and 724 for bold estimates and excluded every affected dimension. Composite rows are not recoverable sides. Other variables, including angles and serration, are out of scope for this import. Tooth dimensions are not brain dimensions: replacement stage, wear and exposure are confounds.

Holmes: literal table sides retained, with a prose/table conflict flagged on P3/P4 length; asymmetrical ornament counts mean correspondence is not established by matching position numbers. No pairing of missing or transitional S5/P8. All frill rows excluded.

## Original digital datasets

The main bottleneck is access to original bilateral geometries. The manifest documents artifacts, eligibility, accession IDs and acquisition state. A blocked download is not an import.

1. Watanabe et al. 2021: first priority. Dryad README documents original bilateral 225-landmark geometry with retained size across 72 specimens, including six non-avialan fossils and Archaeopteryx. The published analysis uses only one side; acquire the original TXT, validate ordering, specimen metadata, original scale, explicit L/R landmark map and whether sliding preserved side-dependent morphology. Extract paired distances within each side; do not mirror, independently scale, or symmetrize.
2. Voris et al. 2025 Gorgosaurus: the archive is 4.25 GB; three archived specimen labyrinths potentially eligible (see manifest), adult left-only excluded. Recover precise voxel dimensions and side provenance; segment separately and measure paired cochlear duct length, canal curvature and labyrinth volume. Store only derived scalar/landmark data and checksums/provenance in Git, not bulk CT.
3. Hedrick et al. 2019: original workbook located, access blocked. Inspect side and repeated-measurement schema before extracting; mainly postcranial. Hedrick & Dodson 2013 Psittacosaurus skull study is another 28-specimen lead, but published PCA scores cannot restore bilateral shapes.
4. Sinovenator and Proa surfaces: eligibility not confirmed, inspect model provenance, original nonmirrored anatomy, scale and specimen IDs.
5. King et al. 2024: aligned coordinates alone are **ineligible** because right-side landmarks were removed; centroid size does not restore missing right-side shape. Obtain unsymmetrised original landmarks.
6. FAM 03.064: published averages across sides do not recover individual ear measures; obtain original segmentation.

## Inference and review

No confirmatory laterality analysis until independent source verification, taxonomic/catalog reconciliation, preservation and ontogeny review, and trait-level inclusion criteria. Highly distorted or pathologic skulls are useful negative controls, not evidence of brain lateralization. Prefer independent specimens with homologous dimensions over adding many strongly correlated metrics from one skull.
