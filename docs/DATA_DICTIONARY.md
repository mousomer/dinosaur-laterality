# Data dictionary

## Measurement table

One row records a published positive scalar pair, not a reconstructed measurement or an independently sampled individual. The current schema intentionally supports mm, count and degree; area/volume and 3D landmarks require a versioned extension.

| Field | Definition |
|---|---|
| record_id | Stable unique source/specimen/locator/trait identifier |
| source_id | Foreign key to sources.csv |
| source_locator | Table number, section or exact row where needed |
| specimen_id | Published catalog identifier; not yet globally alias-normalized |
| taxon, group | As reported or cautious clade designation; not certified current taxonomy |
| region | limb, skull, pelvis, dentition or braincase (including endosseous labyrinth and cranial bone) |
| structure | Anatomical element |
| position | Homologous serial position, e.g. digit IV-2 or alveolus 12 |
| metric | Source measurement definition, retaining specific axis when known |
| left_raw, right_raw | Published numeric text with qualifiers retained |
| original_unit | Unit in source: mm, cm, count or degree |
| left, right | Numeric magnitudes normalized to unit |
| unit | mm, count or degree |
| flags | Semicolon-delimited review issues; empty only after justified review |
| qc_status | pending_review, excluded or approved |
| verification | single_transcription or independently_verified |
| notes | Context about side, methods, conflicts or preservation |

Left and right always mean anatomical sides, not page orientation. cm → mm is the only length conversion used in the seed. Numerical parsing does not remove epistemic uncertainty: qualifiers remain in raw text and flags. No missing values are imputed. Duplicate source measurements for the same specimen and trait are not new independent observations.

## Flags

| Flag | Meaning |
|---|---|
| preservation_unreviewed | Source preservation information not fully reviewed |
| mixed_measurement_method | Comparability of acquisition methods uncertain |
| photo_derived | Source measurement made from photograph |
| secondary_table | Reproduced from secondary comparative table; trace original |
| reported_damage, reported_compression, reported_pathology, reported_obscuration | Explicit source descriptions |
| different_view | Sides measured in inconsistent view or orientation |
| reconstructed_or_estimated | Source reconstruction or estimate |
| preserved_length, incomplete | Part of structure only, true full dimension unavailable |
| approximate, rounded_to_mm, single_reading | Precision/replicate limitations |
| source_side_conflict, ambiguous_position | Side, specimen identification or homologous position ambiguous |
| cross_source_conflict | Published values conflict for a specimen/trait |
| uncertain_count | Count uncertainty explicit in source |
| tooth_stage_unreviewed | Eruption, wear, functional/replacement state and crown comparability not yet evaluated |

Excluded rows are retained for audit/negative controls. Pending rows must not enter confirmatory analysis. Approval requires a second transcription check, specimen-level preservation review and documented disposition of all flags; flags carrying irreversible incompatibilities cannot be silently waived. Preserve the audit trail before editing. The initial data have no approved rows.

## Source registry

Fields: stable source ID, human citation label, article URL, data URL, specific locator, acquisition status, notes. Status: transcribed (at least one row), located_access_unverified (identified dataset not yet downloaded/verified), blocked, or lead. A link is not a verified license; inspect original terms before redistributing source files.

## Braincase readings and derived means

`braincase_replicates.csv` records source, table, specimen, taxon, canal, anatomical side, within-side reading index, measured diameter (mm) and verification. The index preserves source order, not an asserted cross-side match. The sampling unit remains the specimen, not the reading.

`derived_braincase_pairs.csv` stores separately calculated arithmetic means and reading counts per side, source provenance and QC state. A mean of five published values can have more decimal digits than any individual reading; those digits reflect arithmetic, not measurement precision. These rows are not direct published pairs and must not be double-counted with raw readings. Both tables are single-transcription / pending-review evidence.

The acquisition manifest distinguishes a transcribed published table from an original data file that is blocked, unverified or ineligible. A source may be transcribed without acquiring its original models.
