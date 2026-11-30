# Public data dictionary

All files are UTF-8. CSV has a header row and comma delimiters. This export reconstructs the public appendix data of report v3.0, not the original restricted research records. Source: [DOI 10.5281/zenodo.24680066](https://doi.org/10.5281/zenodo.24680066); see [data availability](../DATA-AVAILABILITY.md).

## question_bank.json

Top-level metadata and an array named questions. Each query has question_id (stable ID including original language), language (hu/en), subject, target_type (individual/organization), original_query (wording preserved with layout whitespace normalized), english_translation (published translation for HU, null for original EN) and source_section.

## question_aggregates.csv

One row per fixed query (26). dataset_version and study_date distinguish the original report/data edition and observation date. sample_type=baseline. question_id joins to the query bank. language and target_type identify the query group. run_count=7; nonempty_list_count is the number of primary-list-bearing slots; list_entry_count is coded entries; distinct_nameform_count is the number of distinct normalized name forms per query, not globally unique entities; pair_count is the number of comparable nonempty list pairs; jaccard_mean is the published per-query mean, represented as a ratio between 0 and 1, rounded to the source precision of 0.001. source_section identifies Appendix B.1. Distinct name forms overlap across queries, so do not sum them to estimate distinct people.

## author_runs.csv and repeat_author_runs.csv

The first has 147 individual baseline slots; the second has 8 supplementary Q1 slots. dataset_version, study_date, sample_type, question_id, ai_system, run_id, author_present, author_list_position, coi_flag and source_section are provided. ai_system codes are normalized repository labels (see aggregate_results.json). Baseline run_id is reconstructed; repetition IDs reproduce the report. author_present is true/false. A blank position means absence from the primary list, including listless outputs, not zero or missing research documentation; positive integers are observed positions, not professional rankings. coi_flag=true identifies the author case study. No individual third-party records or per-slot source/context details are included.

## aggregate_results.json

Reported summary and research metadata. Similarity and rate fields are ratios (0–1) unless a field explicitly says percent. Counts are integers. The source precision and rounding caveat are documented in cross_system_jaccard. Fractions computed from published numerator/denominator are mathematically derived, not additional measurements. The separate sensitivity subset is reported in aggregate form because per-slot flags are not published in the author-position matrix.

## schema_example.json

The fictional Schema.org example from Appendix D.5, with line-wrap normalization. All example.org identifiers are illustrative only; they do not identify real persons or companies. Separate from the research metadata graph.

Run [szamitas.py](../szamitas.py) to verify the public arithmetic. Raw pairwise similarities and candidate URL sets cannot be reconstructed from these aggregates.
