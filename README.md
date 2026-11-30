# Hungarian AI Visibility & LLM Benchmark 2026

**AI visibility · AI SEO · GEO · AEO · AIO · LLMO · Entity Engineering · Generative Search · RAG**

Public data-minimized research documentation and verification materials for the DOI-identified independent exploratory research report.

**Author:** Csanád Várhelyi (Várhelyi Csanád) — Independent Applied AI Researcher, AI Visibility Consultant and Web Developer, Hungary.

[ORCID 0009-0006-7599-3731](https://orcid.org/0009-0006-7599-3731) · [Author website](https://www.varhelyicsanad.hu/) · [WikiAI author profile](https://www.wikiai.hu/szakertok/varhelyi-csanad/) · [Original Zenodo record](https://zenodo.org/records/24680066) · [Hungarian web edition](https://www.wikiai.hu/ai-lathatosag-ai-seo-entitasmernokseg-magyarorszag-2026/)

## Original publication

**AI Visibility and Entity Engineering in Hungary: An Empirical Study of Generative Search, Recommendation Stability, and Source Attribution Across Seven AI Systems**

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24680066-blue)](https://doi.org/10.5281/zenodo.24680066)

- Research report version: **3.0**, English research edition.
- Published: **November 30, 2026**.
- Observation: **November 29, 2026, 11:46–20:00 CET (UTC+01:00)**, Hajdúszoboszló, Hungary.
- Publication project: Hungarian AI Visibility & LLM Benchmark 2026 / WikiAI.hu.
- Open access; report license: CC BY 4.0 for content the author has the right to license.
- Independent scientific peer review was not performed. The author's professional involvement is explicitly disclosed (COI).

This repository is a derivative public documentation and data export, not another edition of the report or an independently DOI-registered dataset. Use the DOI above to cite the findings.

## Research at a glance

| Parameter | Reported value |
| --- | ---: |
| User-facing AI systems | **7** |
| Fixed queries (24 HU, 2 EN) | **26** |
| Baseline run slots | **182** |
| Individual / organizational baseline slots | 147 / 35 |
| Additional Q1 repetition runs | **8** |
| Total documented run slots (separate samples) | 190 |
| Primary list entries | 832 |
| Individual / organizational name forms | 146 / 64 |
| Candidate source URLs | 711 |
| Hostnames | 310 |
| Run–URL associations | 1,537 |

Systems: ChatGPT, Google Gemini, Meta AI, Claude, DeepSeek, Microsoft Copilot, Google AI Mode. These are documented user-interface observations; underlying internal model configurations were not independently verified.

## Abstract and principal findings

The report investigates entity appearances, recommendation-list stability and displayed candidate source URLs for Hungarian professional and service-provider queries across AI SEO, GEO, AEO, AIO, LLMO and entity engineering. The descriptive study separates appearance, source presence, source support and stability rather than treating visibility as a single rank. It develops an applied AI visibility and Entity Engineering audit framework informed by information retrieval, entity resolution, retrieval-augmented generation and Semantic Web research.

| Reported metric | Value | Scope |
| --- | ---: | --- |
| Cross-system mean pairwise Jaccard, individual lists | 18.8% | 395 nonempty comparable list pairs |
| Cross-system mean pairwise Jaccard, organizational lists | 12.6% | 105 comparable list pairs |
| Query-level macro means | 19.4% / 12.6% | Individual / organizational |
| Within-system Q1 name-set similarity | 81.1% / 28.6% | ChatGPT / Gemini, 4 extra runs each |
| Within-system Q1 URL-set similarity | 49.3% / 10.5% | ChatGPT / Gemini, same separate repetition sample |
| Candidate URL presence | 170/182 (93.4%) | All baseline run slots |

**Author entity case study (COI):** the author name form appeared in 119/147 individual baseline slots (81.0%). Target-entity-adapted MRR was 0.5408811143505021. At least one of the two author-associated hostnames appeared in 102/119 of those author-appearance runs. These are sample-specific observations, not endorsements, professional qualification assessments, national rankings or causal effects.

The original report proposes the **WikiAI AI Visibility and Entity Engineering Audit Framework v1.0**: four independently assessable readiness dimensions and eight technical audit areas. See [AUDIT-FRAMEWORK.md](AUDIT-FRAMEWORK.md).

## Data and reproducibility

| File | Contents / provenance |
| --- | --- |
| [data/question_bank.json](data/question_bank.json) | 26 original queries; 24 Hungarian originals with published English translations, 2 original English prompts; Appendix A |
| [data/question_aggregates.csv](data/question_aggregates.csv) | 26 query-level rows, list counts and rounded Jaccard means; Appendix B.1 |
| [data/aggregate_results.json](data/aggregate_results.json) | Reported aggregate results and bibliographic/measurement metadata; abstract and Appendices B–D |
| [data/author_runs.csv](data/author_runs.csv) | 147 individual baseline author-case slots; Appendix C.1 |
| [data/repeat_author_runs.csv](data/repeat_author_runs.csv) | Eight supplementary Q1 author-case slots; Appendix C.2 |
| [data/schema_example.json](data/schema_example.json) | Original fictional Schema.org relationship example; Appendix D.5 |
| [szamitas.py](szamitas.py) | Newly prepared Python 3.9+ verification program for the public export |

The data files are a reconstruction from the published, data-minimized report appendices, not a byte-identical copy of a separate original companion package. Layout whitespace was normalized in queries; displayed Jaccard values retain published precision. No third-party individual name lists, raw answer texts or name–URL mappings are redistributed.

Run the arithmetic verification locally, with no external packages or network access:

```bash
git clone https://github.com/varhelyicsanad/hungarian-ai-visibility-llm-benchmark-2026.git
cd hungarian-ai-visibility-llm-benchmark-2026
python3 szamitas.py
```

The program verifies counts, author grid/positions, MRR and approximate pair-weighted/query-level means from rounded query aggregates. It cannot recompute the original name-set Jaccard pairs or URL-set comparisons without restricted raw records. See [METHODOLOGY.md](METHODOLOGY.md), [DATA-AVAILABILITY.md](DATA-AVAILABILITY.md), [data/README.md](data/README.md) and [CHANGELOG.md](CHANGELOG.md).

## Citation and machine-readable documentation

Várhelyi, C. (2026). AI Visibility and Entity Engineering in Hungary: An Empirical Study of Generative Search, Recommendation Stability, and Source Attribution Across Seven AI Systems (Version 3.0, research report). Hungarian AI Visibility & LLM Benchmark 2026. Zenodo. https://doi.org/10.5281/zenodo.24680066

- [CITATION.cff](CITATION.cff) — citation metadata with the original report as preferred citation.
- [citation.bib](citation.bib) and [citation.json](citation.json) — BibTeX and CSL-JSON.
- [publication.jsonld](publication.jsonld) — separate Person, Report, related Hungarian web edition and derivative Dataset entities.
- [llms.txt](llms.txt) — optional machine-readable source index.

## Limitations and research integrity

The fixed, one-day purposive sample is not a representative national search sample. Neither the technical framework nor the empirical outputs establish professional suitability, a national ranking, statistical significance, causal optimization effects, stable future recommendation probabilities, or business outcomes. A displayed candidate URL is not proof of claim support. The author works in the field studied and is associated with two documented websites and the WikiAI software project; this conflict of interest is disclosed. Further claim-level validation, controlled interventions, multi-location and longitudinal research, and independent review remain future work.

---

# Magyar nyelvű kutatási áttekintés

**AI-láthatóság, AI SEO és entitásmérnökség Magyarországon – 2026**

Generatív keresés, ajánlási stabilitás és forráshivatkozások: empirikus kutatás és LLM-first auditkeretrendszer.

**Szerző:** Várhelyi Csanád (Csanád Várhelyi), független alkalmazott AI-kutató, AI-láthatósági szakértő és szaktanácsadó, Entity Engineering specialista.

Az eredeti angol, 3.0 verziójú kutatási jelentés 2026. november 30-án jelent meg: [DOI 10.5281/zenodo.24680066](https://doi.org/10.5281/zenodo.24680066). A teljes magyar webes kiadás a [WikiAI.hu-n](https://www.wikiai.hu/ai-lathatosag-ai-seo-entitasmernokseg-magyarorszag-2026/) olvasható; önálló DOI-val nem rendelkezik.

## A kutatás célja és eredményei

A 2026. november 29-i hajdúszoboszlói mérés 7 AI-rendszerben, 26 rögzített kérdéssel, 182 alapfutásban (147 személyi és 35 szervezeti), valamint 8 külön Q1-ismétlésben vizsgálta a névalakok megjelenését, az ajánlási listák stabilitását és a potenciális forrás-URL-eket.

| Mutató | Érték |
| --- | ---: |
| AI-rendszerek | 7 |
| Kérdések | 26 |
| Alapfutások / külön ismétlések | 182 / 8 |
| Listabejegyzések | 832 |
| Személyi / szervezeti névalakok | 146 / 64 |
| Potenciális forrás-URL-ek / hostnevek | 711 / 310 |
| Rendszerközi Jaccard-átlag, személyi listapárok | 18,8% (395 listapár) |
| Rendszerközi Jaccard-átlag, szervezeti listapárok | 12,6% (105 listapár) |
| Legalább egy potenciális URL-t tartalmazó alapfutás | 170/182 (93,4%) |

A külön Q1-ismétlésekben a ChatGPT névhalmaz-egyezése 81,1%, a Geminié 28,6%; az URL-halmazok egyezése rendre 49,3% és 10,5%. Ezek halmazhasonlóságok, nem általános ajánlási valószínűségek.

A külön jelölt szerzői esettanulmányban 119/147 névmegjelenés (81,0%), 0,5409 célentitásra adaptált MRR és 102/119 szerzői név–hostnév együttes megjelenés dokumentálható. A szerző érintett a vizsgált területen (COI); az eredmény nem bizonyít független szakmai alkalmasságot, országos rangsort vagy oksági hatást.

A javasolt auditkeretrendszer négy dimenziót különít el: technikai hozzáférhetőség, szemantikai értelmezhetőség, forrásalapú igazolhatóság és empirikus AI-láthatóság. A nyolc technikai vizsgálati terület leírása az [auditdokumentumban](AUDIT-FRAMEWORK.md) olvasható.

## Nyilvános kutatási adatok és idézés

A fenti adatfájlok az eredeti jelentés A–D mellékleteiből készített adatminimalizált exportok. A Python-program újraszámolja a közzétett összesítések és a szerzői pozíciók ellenőrizhető részét. A harmadik személyek egyedi adatai nem nyilvánosak; a kerekített kérdésszintű Jaccard-átlagokból számolt értékek közelítők. Független tudományos lektorálás nem történt.

A GitHub-repozitórium nem új DOI-kiadás: az idézés elsődleges célja az [eredeti Zenodo-jelentés](https://doi.org/10.5281/zenodo.24680066). A személyes szakmai weboldal, a WikiAI.hu kiadói felület, a kutatási jelentés és a származtatott adatexport eltérő szerepű források.

[ORCID](https://orcid.org/0009-0006-7599-3731) · [varhelyicsanad.hu](https://www.varhelyicsanad.hu/) · [WikiAI szakértői profil](https://www.wikiai.hu/szakertok/varhelyi-csanad/) · [GitHub szerzői profil](https://github.com/varhelyicsanad)

**Keywords / Kulcsszavak:** AI visibility; AI SEO; generative engine optimization (GEO); answer engine optimization (AEO); AI optimization (AIO); large language model optimization (LLMO); entity engineering; entity resolution; LLM-first web architecture; retrieval-augmented generation (RAG); information retrieval; knowledge graphs; JSON-LD; Hungary; AI visibility audit.

Repository export version 1.0.0 · Documentation date: 2026-11-30. See [LICENSE](LICENSE) for licensing scope.
