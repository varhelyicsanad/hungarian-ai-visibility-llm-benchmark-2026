# Data availability, provenance and research integrity

Original report: [AI Visibility and Entity Engineering in Hungary: An Empirical Study of Generative Search, Recommendation Stability, and Source Attribution Across Seven AI Systems](https://doi.org/10.5281/zenodo.24680066), English research edition 3.0, published 2026-11-30. Observation date 2026-11-29. See also [Zenodo](https://zenodo.org/records/24680066) and the [Hungarian web edition](https://www.wikiai.hu/ai-lathatosag-ai-seo-entitasmernokseg-magyarorszag-2026/).

## Provenance of this export

The working source is the author's 58-page English version 3.0 manuscript, finalized November 30, 2026, with the original report's public appendices. The manuscript was prepared before its DOI was assigned; the DOI is taken from the documented publication record. This repository reconstructs the publicly disclosable tabular and query materials from that manuscript. The separately described original ZIP data package was not available for a byte-for-byte comparison, so the export does not assert identity with it.

| Artifact | Source section | Transformation |
| --- | --- | --- |
| question_bank.json | Appendix A, pp. 46–51 | Verbatim wording and published translations, with page-wrap whitespace normalized; stable query IDs retained |
| question_aggregates.csv | Appendix B.1, p. 51 | 26 rows; printed percentages converted to ratios, preserving rounding |
| aggregate_results.json | Abstract; Appendices B.2, C, D.3; Section 9 | Transcription of reported aggregates; explicitly marked derived ratios from published counts |
| author_runs.csv | Appendix C.1, p. 52 | 21 × 7 author-position cells unpivoted into 147 rows |
| repeat_author_runs.csv | Appendix C.2, p. 53 | Eight separately recorded Q1 runs |
| schema_example.json | Appendix D.5, pp. 56–57 | Fictional JSON-LD example, line-wrap normalization only |
| szamitas.py | Public data and formal metrics described in Sections 3 and 12; Appendix D | New standard-library verification implementation for this repository |

The normalized local system codes META_AI and GOOGLE_AI_MODE are repository export labels, not independently recovered raw-record identifiers. Baseline run IDs are reconstructed from query identifiers and these local system codes. Repetition IDs reproduce Appendix C.2. Blank author positions mean absence from the primary list (including listless runs); the public author-position table does not distinguish reasons for absence or provide per-slot context flags.

## Public and restricted layers

Public: fixed query bank, aggregate counts and similarity means, disclosed author entity positions, measurement metadata and illustrative code. Restricted: identified third-party names and positions, original full responses, individual source records, reidentifiable name–URL mappings, raw context/session records, and third-party KG identifiers. No restricted third-party records are included here. The documented presence of source candidates is not claim-level validation.

The report's CC BY 4.0 license is limited to material the author is authorized to license. See [LICENSE](LICENSE). No new software license is declared for the verification script; license rights in third-party material are not granted.

## Reproducibility

A new run of the fixed query bank under documented conditions is a methodological rerun, not a reproduction of historical outputs. The published aggregates and author positions allow partial arithmetic verification. They cannot establish the exact original pairwise overlaps, URL similarities or source support without controlled access to the underlying records. Jaccard values in Appendix B.1 are rounded to one decimal percentage point, and reconstructed macro and pair-weighted means are approximate.

The author works in the field studied. This is a one-day, purposive study, not a representative ranking, independent validation of expertise or causal evaluation. No new live technical audit was carried out by creating this repository.

## Versioning

Report/data version 3.0 and repository export version 1.0.0 are separate. The original Zenodo DOI identifies the report, not this derivative export. Corrections should be traceable in commit history and CHANGELOG; future measurement cycles should receive distinct dataset versions. No separate dataset DOI has been assigned.

## Magyar összefoglalás

Az adatok az angol 3.0 kézirat nyilvános A–D mellékleteiből készültek. Az eredeti gépi ZIP-csomaggal való bájtszintű azonosság nem ellenőrzött. A 26 kérdés és a szerzői pozíciók közzétett adatai visszaszámolhatók; a teljes eredeti név- és URL-adatállomány, valamint az egyes harmadik felek rekordjai nem nyilvánosak. Az új futtatás eltérhet a történeti méréstől. A kutatás független lektorálása és az oksági hatások igazolása nem történt meg.
