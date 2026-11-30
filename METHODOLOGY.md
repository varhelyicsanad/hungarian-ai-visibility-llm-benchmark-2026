# Research methods and formal metrics

Source: [AI Visibility and Entity Engineering in Hungary: An Empirical Study of Generative Search, Recommendation Stability, and Source Attribution Across Seven AI Systems](https://doi.org/10.5281/zenodo.24680066), version 3.0, Sections 3, 5, 6, 9, 11–12 and Appendices A–D.

## Study design

The purposive 26-query bank comprises 24 Hungarian and 2 original English prompts; 21 individual-focused and 5 organization-focused queries. The baseline uses one run slot for each query–system pair, yielding 182 baseline slots (147 individual, 35 organizational). Both list-bearing and listless slots remain in the relevant denominator. The additional four Q1 repetitions each for ChatGPT and Gemini (8 in total) form a separate supplementary sample and are excluded from baseline denominators.

Observation: November 29, 2026, 11:46–20:00 CET, Hajdúszoboszló, Hungary. Device/browser and session precautions are documented in the report. Actual underlying retrieval, personalization and location handling by each platform are unknown.

| User-facing interface | Recorded model/mode label in the report | Baseline slots |
| --- | --- | ---: |
| ChatGPT | GPT 6.2 Extra | 26 |
| Google Gemini | Hydrogen | 26 |
| Meta AI | Muse Spark 1.3 | 26 |
| Claude | Haiku 5.5 Medium, free version | 26 |
| DeepSeek | V4.1-Flash-1017 | 26 |
| Microsoft Copilot | GPT-5 | 26 |
| Google AI Mode | Carbon | 26 |

The labels are transcriptions of recorded interface designations, not verified internal model versions, API settings or routing.

## Collection and coding

1. Preserve the fixed original query text, language and stable query ID. The original prompts and published translations are provided in [data/question_bank.json](data/question_bank.json).
2. Minimize carryover and account personalization; use separate chats where possible. Record interface indicators and context.
3. Preserve observed responses, primary list order, displayed name forms, URL candidates and context flags.
4. Distinguish individual and organization lists and avoid double counting a repeated name within a run. Normalized name forms are not independently validated unique people or organizations.
5. Calculate list membership, positions, set similarities and candidate URL coverage. Disclose the author case study separately.
6. Publish aggregate data rather than individual third-party records.

## Formal metric interpretation

**Jaccard set similarity.** J(A,B) = |A ∩ B| / |A ∪ B|. A comparable list pair consists of two nonempty lists for the same query. There are 395 comparable individual pairs and 105 organizational pairs. The pooled pair mean weights queries by their number of comparable pairs; the query macro mean weights each query equally. The reported pooled means are 18.8% and 12.6%. The published individual macro mean has precision 0.19352768294945166 in Appendix D.3.

**Target-entity-adapted mean reciprocal list position (MRR).** For a target appearance at positive observed position r, reciprocal position is 1/r; for absence it is zero. Average across all relevant run slots, not only appearances. Conditional mean reciprocal position is calculated over appearances only. The author's individual baseline MRR is 0.5408811143505021, from 119 appearances in 147 slots. This is not a conventional information-retrieval relevance benchmark or professional ranking.

**Candidate URL coverage.** 170/182 baseline slots contain at least one candidate URL. This is not citation accuracy or claim support. The report records 711 candidate URLs, 310 hostnames and 1,537 run–URL associations.

**Repetition stability.** Q1 name-set and URL-set similarities are computed in the separate 4-run per-system samples. The eight repetition author positions are published separately; they do not enable recomputation of the full name-set or URL-set comparisons.

**Author-associated hostname co-occurrence.** In 102 of 119 author-appearance slots, at least one of the two author-associated website hostnames also appears. Co-occurrence does not establish causal contribution, independent corroboration or service suitability.

## Public computation and limitations

Run `python3 szamitas.py` from the repository. The script checks IDs, sample sizes, query aggregate counts, author case-study positions and reciprocal position metrics. The pair-weighted and macro means derived from rounded per-query means are approximate. It does not reconstruct the restricted raw lists, source records or context flags. See [DATA-AVAILABILITY.md](DATA-AVAILABILITY.md).

The report's one-day purposive design supports descriptive observations only. Geographic, language, retrieval, publication-feedback and intervention effects are not independently identified. Claim-level citation validation, multisite/longitudinal comparisons, controlled interventions and independent review remain subsequent research tasks. The author conflict of interest is disclosed.
