# Provenance and citation audit — 2026-12-27

**Scope:** batch 02 as of main commit `6ff55b7`. This is a second source-reading and transcription-comparison pass by an AI research assistant, not a second independent human review, physical remeasurement of fossils, exhaustive literature review, or certification of biological laterality. The primary evidence is the original article/table (including accessible publisher, author-manuscript and archive copies), not a search-result summary of an unrelated study. The cited cell evidence and the links actually consulted are recorded in [the row-level ledger](../data/provenance_audit.csv). Some PDF tables were obtained via indexed document extraction; check their scans where typographic or source discrepancies are noted. Full papers are not redistributed. The original source-file bytes were not downloaded/hashed; no invented checksums.

## Results

| Item | Audit result |
|---|---:|
| Direct paired records with both cited source entries compared | 492 / 492 |
| Raw braincase readings compared | 30 / 30 |
| Derived braincase side-mean pairs independently recalculated from those readings | 3 / 3 |
| Total individually keyed audit entries | 525 / 525 |
| Direct pairs matching original first-hand published measurements | 482 |
| Secondary pairs also matching both sides in earlier source | 7 |
| Secondary pair with original-versus-compilation discrepancy | 1 |
| Secondary pair with original magnitude but side not stated in earlier source | 1 |
| Secondary pair with originating measurement not recovered | 1 |
| Directly cited table/prose value mismatches | 0 |
| Independently approved for biological inference | 0 |

All 492 pairs agree with the publication **actually cited in the canonical row**, including left/right orientation, literal numeric tokens and represented qualifiers. The seven corroborated secondary pairs are not additional independent observations. One conflict and two partial/unverified origins prevent an assertion that all 492 are fully verified at the originating-source level. A matched value can still represent an estimate, photo measurement, nonhomologous feature or damaged bone. The audit does not claim that every possible pair in every paper has been imported.

The canonical corpus has 309 pending and 183 excluded direct records. With the new origin conflict quarantine, effective counts are **308 pending, 184 excluded**. This audit is an additive, versioned overlay; canonical batch values, original identifiers and historical QC fields are deliberately preserved. For any subsequent analysis join on `record_kind=pair`, `record_key=record_id` and use the more restrictive `effective_qc`; never treat historical `pending_review` as approved. Do not select only unequal pairs.

## Per-datapoint provenance

The ledger contains one row per direct pair, raw reading or derived side mean. For each direct pair the `record_key` is exactly the canonical record ID; the other keys are `source_id|specimen_id|structure|side|reading_index` (raw) or `source_id|specimen_id|structure` (derived). `checked_url` and `cell_locator` identify the article copy and precise table, row/structure and side/column/prose location. For raw readings the numerical value is in `source_left_or_value` and the side is in the key; it is not implicitly left. `source_right` is blank for raw records. `source_unit` is the published unit. Numeric normalization is verified separately by the existing validator; cm → mm multiplies by ten. Derived means use separate sets of five scalar values, not assumed positional pairings.

`comparison=matched` means re-read source cells agree with the canonical raw tokens (or derived calculation). `source_tier` differentiates publisher/archival article, author manuscript/copy and secondary compilation. `origin_status` distinguishes direct source, corroborated prior source, conflicting prior source, partial earlier provenance, unrecovered original measurement and project-derived values. For earlier-source records, `origin_url`, `origin_locator`, `origin_left`, `origin_right`, and `origin_unit` capture the actual reported values and units when recovered. For partial origin, a value assigned to a side by the compiler is NOT an original explicit side assignment. Audit date applies to every row. `effective_qc` supplements (does not upgrade) canonical QC. Preserve data lineage when adding/replacing rows. Never use a DOI landing page alone when a table or section locator can be provided.

## Source coverage (claims A01–A20)

Every transcribed source is represented below; precise measurement citations are in the ledger. Stable original publication links are retained even when the accessible evidence copy is hosted elsewhere.

| Source ID | Publication | Locator | Pairs/readings | Audit |
|---|---|---|---:|---|
| tschopp2015 | [Original publication](https://palaeo-electronica.org/content/2015/1284-manus-and-pes-of-camarasaurus) | Tables 1 and 4 | 117 | Earlier-source links and exceptions in ledger |
| forster2020 | [Original publication](https://www.palaeo-electronica.org/content/2020/3060-osteology-of-rahonavis) | Tables 7–9 | 40 | Cited cells match |
| mallon2016 | [Original publication](https://doi.org/10.1371/journal.pone.0154218) | Tables 1–2 and description | 49 | Cited cells match |
| carr2025 | [Original publication](https://doi.org/10.1080/27669645.2025.2539638) | Tables 2 and 5 | 65 | Cited cells match |
| smith2005counts | [Original publication](https://doi.org/10.1671/0272-4634%282005%29025%5B0865%3AHITRIF%5D2.0.CO%3B2) | Table 2 | 13 | Cited cells match |
| martinez2016 | [Original publication](https://doi.org/10.1371/journal.pone.0151661) | Dentition, Tables 1–2 | 19 | Cited cells match |
| currie2003 | [Original publication](https://www.app.pan.pl/article/item/app48-191.html) | Tooth-count discussion | 3 | One count is secondary and conflicted |
| pulaosaurus2025 | [Original publication](https://doi.org/10.7717/peerj.19664) | Table 6 | 3 | Cited cells match |
| jeholosaurus2025 | [Original publication](https://doi.org/10.1371/journal.pone.0312519) | Results skull description | 1 | Cited cells match |
| plateosaurus2025 | [Original publication](https://doi.org/10.1186/s13358-025-00368-3) | Hindlimb description | 1 | Cited cells match |
| neobohaiornis2024 | [Original publication](https://doi.org/10.1038/s41598-024-82869-8) | Table 1 | 33 | Cited cells match |
| smith2005dental | [Original publication](https://doi.org/10.1002/ar.a.20206) | Appendix A pp. 722, 724 | 20 | Cited cells match |
| lautenschlager2012 | [Original publication](https://doi.org/10.1371/journal.pone.0052289) | Table 1 | 2 | Cited cells match |
| malawisaurus2019 | [Original publication](https://doi.org/10.1371/journal.pone.0211423) | Table 2 | 30 raw + 3 derived | Five each side and canal; side means derived |
| brown2020 | [Original publication](https://doi.org/10.18435/vamp29361) | Table 1 | 11 | Cited cells match |
| holmes2020 | [Original publication](https://doi.org/10.1016/j.cretres.2019.104308) | Table 1 | 37 | Cited cells match |
| wilson2016 | [Original publication](https://doi.org/10.1111/zoj.12420) | Table 2 | 20 | Cited cells match |
| leahey2015 | [Original publication](https://doi.org/10.7717/peerj.1475) | Appendix 1 | 33 | Cited cells match |
| mannion2023 | [Original publication](https://doi.org/10.1098/rsos.221618) | Table 1 | 6 | Cited cells match |
| boyd2015 | [Original publication](https://doi.org/10.7717/peerj.1263) | Table 1 | 19 | Cited cells match |

## Substantive exceptions and claim ledger

The following IDs identify factual/source interpretation claims in the release README, BATCH02, ACQUISITION, source registry, manifest and methodology, including corrections and unresolved leads. Release statistics are computed from the canonical data and reproduced by `scripts/validate.py`; they are not external empirical claims. Source-specific numerical and side claims are keyed individually in the CSV, not repeated here. Hypotheses, proposed methods and future acquisition priorities are project proposals, not established fossil findings.

| Claim | Existing location / subject | Original evidence and exact evidence location | Outcome |
|---|---|---|---|
| C01 | Tschopp: Table 1 orders right then left; stars indicate photo-based estimates | [Publisher tables](https://palaeo-electronica.org/content/2015/1303-manus-and-pes-of-camarasaurus-tables), Table 1 caption and subheaders | Confirmed; do not silently invert sides. |
| C02 | Tschopp: eight comparison-table pairs from older literature | [Tschopp Table 4](https://palaeo-electronica.org/content/2015/1303-manus-and-pes-of-camarasaurus-tables), caption; [Gilmore 1925](https://www.miketaylor.org.uk/tmp/PDF/Gilmore1925-juvenile-camarasaurus-HIGH-RESOLUTION.pdf#page=37), Comparative Measurements; [McIntosh et al. 1996](https://geology.utah.gov/apps/dino-database/pdf/mcIntosh1996-camarasaurus-monogr.pdf#page=31), Table I; [Borsuk-Bialynicka 1977](https://www.palaeontologia.pan.pl/Archive/1977-37_5-64_1-14.pdf), Table 10 | Seven earlier-source matches (four Gilmore, one McIntosh, two Borsuk-Bialynicka). Original Mc V length of CM 11338 appears as L107/R119 mm in indexed scan; compilation L107/R109 mm. Quarantine; visually verify scan before resolving. |
| C03 | Tschopp: SMA 0002 left tibia length from Klein and Sander | [Klein & Sander 2008 supplement](https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS0094837300019485/resource/name/S0094837300019485sup001.pdf#page=2), specimen SMA 0002 tibia length 61.5 cm; Tschopp T1 caption | Original length corroborated, original side is unstated; compiler attributes it to left. Keep pending. |
| C04 | Smith vs Currie, SDSM 12047 maxilla | [Smith 2005](https://doi.org/10.1671/0272-4634%282005%29025%5B0865%3AHITRIF%5D2.0.CO%3B2), T2 p. 868; [Currie 2003](https://www.app.pan.pl/archive/published/app48/app48-191.pdf), PDF p. 29 tooth-count variability paragraph; [Molnar 1991](https://doi.org/10.5281/zenodo.3251815), originating cited article | Smith L12/R12; Currie L11/R12 cites Molnar. Original Molnar count not recovered. Both excluded, not averaged or counted as two specimens. |
| C05 | Carr CM 9380 alveolus labels | [Carr 2025](https://doi.org/10.1080/27669645.2025.2539638), T5 dentary labiolingual width, duplicate alveolus 12 rows | Literal duplicate label retained as first/second, both excluded rather than guessing which is position 13. |
| C06 | Mallon epiossification position inconsistencies | [Mallon et al. 2016](https://doi.org/10.1371/journal.pone.0154218), T1–2 and descriptive text | Numerical values retained as printed; source side/position concerns recorded in canonical rows. A paired label is not homologous merely because numerals match. |
| C07 | Jeholosaurus orbit discrepancy | [Paper](https://doi.org/10.1371/journal.pone.0312519), Results, skull/orbit description | 1.8 cm left vs 0.8 cm right, author attributes difference to deformation; excluded. |
| C08 | Plateosaurus hindlimb comparison | [Paper](https://doi.org/10.1186/s13358-025-00368-3), hindlimb paragraph before Fig. 16 | Approximate exposed lengths 188/192 cm, not complete limb length; excluded. |
| C09 | Malawisaurus five readings per side and canal | [Table 2](https://doi.org/10.1371/journal.pone.0211423.t002), three canal blocks and left/right entries; [paper scan](https://pmc.ncbi.nlm.nih.gov/articles/PMC6373922/pdf/#page=7) | All 30 readings and three means checked. Publication reports combined measures; local side means not source measurements. Adult/preservation and segmentation quality require specimen-level review; not a claim of neural asymmetry. |
| C10 | Smith et al. Appendix A composite/estimated dental values | [Original paper](https://doi.org/10.1002/ar.a.20206), Appendix A pp. 722,724; [article PDF](https://static1.squarespace.com/static/5d0cf5a1b7cf4c00014ebe21/t/68d68c9f2d44f53f6f872b55/1758891167084/Smith_et_al_2005_Dental_Morphology.pdf) | Visual PDF rechecked. Bold on UMNHVP7819 pm01 CH left and AL both; AMNH 1753 pm02 all four left; NCSM 14345 d05 CBL and AL right. Eight affected pairs excluded. Composite rows are not individual side data. Five paired positions among imported linear records. |
| C11 | Holmes abnormal frill/position | [Holmes et al. 2020](https://doi.org/10.1016/j.cretres.2019.104308), Table 1 and morphology discussion, P3/P4 | Table read literally; frill correspondence is unresolved. Retain exclusions, not a verified pathology diagnosis. |
| C12 | Martínez skull preservation | [Martínez et al. 2016](https://doi.org/10.1371/journal.pone.0151661), Introduction, Preservation, Table 1 caption; Dentition and Table 2 | Authors describe skull as only slightly deformed; 16 dimensional pairs excluded as a conservative local preservation decision, not a claim of severe distortion. Stars = incomplete. Counts explicitly stated. |
| C13 | Wilson deformation | [Wilson et al. 2016](https://doi.org/10.1111/zoj.12420), descriptions and T2; [author manuscript](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/134419/zoj12420_am.pdf?isAllowed=y&sequence=1) | Right then left, cm. Numerical match; keep all excluded for deformation. |
| C14 | Leahey crushed skull and extreme quadrate | [Leahey et al. 2015](https://doi.org/10.7717/peerj.1475), skull description and Appendix 1 | Literal 11.48/90.00 mm quadrate ventral measurement retained, not corrected as typo; right-side crushing excludes. Unlabelled row remains omitted; source-table completeness unverified. |
| C15 | Mannion star qualifier | [Mannion et al. 2023](https://doi.org/10.1098/rsos.221618), Table 1 caption | Star denotes tentative value from incomplete or distorted specimen; five excluded. |
| C16 | Boyd tooth data method | [Boyd & Pagnac 2015](https://doi.org/10.7717/peerj.1263/table-1), T1 caption and note | Digital calipers, mean of three readings, raw not provided; parentheses max width vs occlusal width; starred height only exposed portion. Match 19, one excluded. |
| C17 | Watanabe original bilateral coordinates and specimen counts | [Dryad dataset & usage notes](https://doi.org/10.5061/dryad.qv9s4mwdk), Usage notes and Important Note; [article](https://doi.org/10.7554/elife.68809) | Metadata verified: 72 specimens, six non-avialans, Archaeopteryx, 225 bilateral 3D landmarks, sliding already applied, scale retained; publication uses left/median 119. Download/landmark homology not verified. |
| C18 | Voris Gorgosaurus archive and eligible side pairs | [Dryad README and data files](https://doi.org/10.5061/dryad.fxpnvx12j); [Voris et al. 2025](https://doi.org/10.1002/cne.70056), Fig. 5 ([scan](https://pmc.ncbi.nlm.nih.gov/articles/PMC12036647/pdf/#page=8)) | Archive advertised 4.25 GB; both labyrinths illustrated for three archived IDs plus ROM 1247 (archive presence not confirmed); TMP 1994.012.0602 only left reconstructed. Exact physical scale of files and side provenance not yet verified by opening original objects. |
| C19 | Hedrick 2019 comparative fossil shape and repeated-measure workbook | [Dryad data files and README](https://doi.org/10.5061/dryad.2b6039d), workbook listing 498.49 KB, Fig. S1 postcranial landmarks; [article](https://doi.org/10.1017/pab.2018.42) | Artifact identity and postcranial scope verified; repeated side-specific schema not verified from workbook. No imported measurements. |
| C20 | Hedrick & Dodson 2013 Psittacosaurus skull sample | [Paper](https://doi.org/10.1371/journal.pone.0069265), Fig. 2 and Results, PCA | 28 specimens verified; PC scores cannot recover original bilateral geometry. Original landmark arrays remain an acquisition lead. |
| C21 | King processed coordinate eligibility | [Dryad README and Methods](https://doi.org/10.5061/dryad.3n5tb2rs2), data files, specimen sampling and landmark alignment | 85 reconstructions including 19 non-avialans; right coordinates removed. Aligned left/median matrix and centroid sizes do not recover right geometry. |
| C22 | FAM 03.064 bilateral ears averaged | [Knoll et al. 2019](https://doi.org/10.7717/peerj.7991), T2 and labyrinth description; [article PDF](https://pure-oai.bham.ac.uk/ws/files/91237308/Knoll_et_al_2019_First_palaeoneurological_study_of_a_sauropod_dinosaur_PeerJ.pdf) | Table averages lagena and canals; narrative describes opposite relative rostral/caudal canal heights across sides. Qualitative lead only; no side-specific size pairs from averages. |
| C23 | Proa three-specimen lead | [Dryad](https://doi.org/10.5061/dryad.mcvdnck1j), data file list, Fig S1–3 | Three identifiers MAP AR-1-2012, MAP AR-1-1375, MAP AR-1-7237 listed. Geometry side, scale, and preservation unverified. |
| C24 | Sinovenator model lead | [Primary article](https://doi.org/10.1038/s42003-024-05832-3), specimen IVPP V20378; [Zenodo](https://zenodo.org/records/10081227) | Article publication year **2024**, despite historical source_id sinovenator2023. Archive eligibility and side/scale not verified. |
| C25 | Other leads: odp2010, mateus2006, trackways2016, ceratosaurus2005, extant_tooth, cranial_models | [ODP](https://opendino.wordpress.com/get-the-files/); [Mateus](https://docentes.fct.unl.pt/omateus/publications/left-right-asymmetry-dinosaurs); [trackways](https://doi.org/10.7717/peerj.2059); [Ceratosaurus](https://app.pan.pl/archive/published/app50/app50-601.pdf); [extant comparator](https://pmc.ncbi.nlm.nih.gov/articles/PMC4386932/); [cranial dataset article](https://doi.org/10.1371/journal.pbio.3000801) | Registered leads only, not claims that suitable paired data exist. Links/eligibility not all revalidated during this audit; zero measurements imported. |
| C26 | Research method: directional/fluctuating asymmetry, repeated measurements, shape asymmetry | [Klingenberg 2015](https://doi.org/10.3390/sym7020843), definitions and statistical/design sections | Methodological reference; the proposed project's estimands and inclusion criteria are not measured results. |
| C27 | Phylogenetic dependence and specimen clusters | [Felsenstein 1985](https://doi.org/10.1086/284325), abstract and comparative-method discussion; project data design | Phylogenetic dependence established methodological concern, not result about dinosaurs in this dataset. |
| C28 | Endocasts and orbital dimensions are proxies, not direct brain or eye measurements | [Watanabe et al. 2019](https://doi.org/10.1111/joa.12918), archosaur comparative validation; [Martínez 2016](https://doi.org/10.1371/journal.pone.0151661), External Cranial Fenestrae (ocular vs non-ocular orbit portions) | Proxy limitation supported; no inference of neural lateralization from morphology alone. |
| C29 | Acquisition backlog historical counts | [Canonical registry](../data/sources.csv) and [batch 02](BATCH02.md) | ACQUISITION's “11 transcribed sources” is outdated: 20 transcribed sources, 19 contributing direct pairs plus Malawisaurus. Smith appendix already transcribed; independent review still needed. |

## Validation and release gate

Run from the repository root:

```sh
python scripts/build_batch02.py
python scripts/validate.py
python scripts/validate_provenance.py
python -m unittest discover -s tests -v
```

The audit validator checks one-to-one coverage, source keys, URL syntax, locators, both raw values with side assignment and units, source-origin differences after normalization, raw/derived linkage and means, and the conflict quarantine overlay. Tests also simulate missing/duplicate rows, changed values and attempted override. Ten local tests passed at time of audit. This validator compares the preserved evidence to data; it does not fetch or certify source websites. Any new/changed data require corresponding new audit entries, otherwise validation fails. Full digital dataset downloads, specimen/catalog alias and biological-independence reconciliation, exact homology, file hashes, preservation assessment, permissions, and separate independent-human verification remain open. No claim of population directional asymmetry or brain laterality is supported yet.

The next audit revision should record the independent reviewer's identity, date, exact original page image/archival file hash where permissible, instrument/landmark definition, and formal eligibility decision per record. Resolve the three origin exceptions and retain both conflicting historical values. Until then, the audit is evidence of source traceability, not publication readiness.
