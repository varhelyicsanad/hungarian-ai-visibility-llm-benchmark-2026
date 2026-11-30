# WikiAI AI Visibility and Entity Engineering Audit Framework v1.0

Developed by Csanád Várhelyi. Source: [original research report v3.0](https://doi.org/10.5281/zenodo.24680066), Section 10, Tables 47–49 (pp. 35–37).

This is a proposed applied diagnostic method, not a formal standard, independent certification, new live technical audit or evidence of causal optimization effects.

## Four independently assessable readiness dimensions

| Dimension | Central question | Example evidence |
| --- | --- | --- |
| D1 — Technical accessibility | Is content accessible, discoverable and processable? | HTTP, canonical, indexability, rendering, crawler access |
| D2 — Semantic interpretability | Are entities and their relationships clearly distinguished? | HTML, Schema.org, JSON-LD, @id, types and content correspondence |
| D3 — Source-based corroboration | Are relevant claims and identifiers verifiable? | Primary, official and independent sources, evidence status |
| D4 — Empirical AI visibility | Do the entity and source appear in documented AI answers? | Fixed queries, multiple platforms, repetitions, accuracy, similarity |

Dimensions are separate, not consecutive maturity levels or an arbitrarily weighted aggregate score.

## Eight-area technical audit protocol

| Code | Area | Evidence and acceptance condition |
| --- | --- | --- |
| EE-01 | Technical access | HTTP, redirects, content type, canonical, noindex, sitemap; archived response and time; accessibility and indexing intent aligned |
| EE-02 | Crawlers | robots.txt, user-agent policies and server/CDN barriers; policy and actual retrieval assessed separately |
| EE-03 | Semantic HTML | Initial HTML, rendered DOM, main content, headings, links; essential content accessible to people and machines |
| EE-04 | Structured data | JSON-LD syntax, Schema.org types/properties, independent validator; valid code and appropriate semantics |
| EE-05 | @id | Stable unique IDs, reference resolution and collision checks; distinct entities have distinct identifiers |
| EE-06 | Entity types | Person, Organization, Service, Product, SoftwareApplication, WebPage and Article; accurate role and legal/entity boundaries |
| EE-07 | External relationships | sameAs, ORCID, DOI and public records; identity, document and authorship relations distinguished |
| EE-08 | Consistency | Visible content, structured data, public records and temporal validity; document gaps and contradictions |

Each inspected URL should have a dated evidence record, object type, method, result status, significance, remediation, responsible party and acceptance test. Statuses: meets criterion, partially meets criterion, does not meet criterion, not applicable (justify), and undetermined. A homepage is not evidence for the entire site.

## Applied workflow

Define entity and objective, version the query bank, select relevant interfaces, repeat, record environment, code separate outcomes, apply EE-01–EE-08, verify claims against source content, aggregate with explicit denominators, and reassess under comparable conditions. The report proposes at least three relevant interfaces and a starting point of at least three separate runs per query/system for an exploratory audit; these are practical suggestions, not validated minimums or guarantees.

The [fictional relationship example](data/schema_example.json) reproduces Appendix D.5 and uses example.org; it is not intended for deployment unchanged. The real bibliographic metadata in [publication.jsonld](publication.jsonld) is a separate graph.
