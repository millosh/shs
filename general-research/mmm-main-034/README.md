# Latest document is not necessarily the applicable evidence: a finite jurisdiction-and-version audit

**SHS release MMM-MAIN-034 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-034 | Computational methods note | 2026-12-28 | SHS-reviewed research note; noncommercial research.

## Question and source boundary
A document retrieved by recency may be from another jurisdiction, not yet effective, of a different evidential status, or superseded in the stipulated hierarchy. EUR-Lex describes consolidation as a documentation aid with a date tied to the most recent incorporated applicable amendment, not itself a legally effective act [1]. The UK legislation editorial guide also distinguishes changes to text from effects on application and explains revision lag [2]. These motivate, but do not establish, the artificial selection rule below. No legal determination, real jurisdiction comparison or advice is made.

## Model and methods
Six invented records carry a jurisdiction A/B, availability time, half-open effective interval, authority rank (0 is documentary), and arbitrary label x/y/z. We enumerate every subset of the six records (64), each of two jurisdictions, and four time points: 512 fixtures. A recency comparator picks the latest available record with an arbitrary stable ID tie-break. The constructed reference first admits applicable, available, non-documentary records and then ranks by stipulated authority and effective start. If equally ranked records disagree, it abstains. This is a methodological test of evidence retrieval, not a model of any actual legal hierarchy. Publication and effectiveness are different variables; the rank is an assumption, not a jurisdiction-independent principle.

## Results
Of 512 fixtures, 86 lack any available document, and 248 lack an eligible document. In 286 fixtures the recency comparator returns a document outside the top eligible set: 213 from the other jurisdiction, 16 not yet effective, 32 documentary-only and 25 lower priority (mutually exclusive ordered classification). In 32 fixtures top eligible labels conflict; choosing a single document cannot resolve this conflict. For instance with all records available at time 3, A has conflicting b and f, but recency selects d, a documentary record. The data are exact counts over deliberately balanced artificial fixtures, not estimates of error frequency in legal practice.

## Interpretations, limitations and falsifier
The failure is one of relevance and evidential authority, not proof that newer documents are usually wrong. Recency can be useful for discovery; a consolidated version can be the best navigation aid while its source acts remain the authority. If all documents share one jurisdiction, have synchronized availability/effectiveness and a unique consistent highest rank, a recency rule may coincide with the reference. The synthetic model omits retroactive changes, exceptions, binding precedent, transitional provisions, jurisdictional conflict rules and legal interpretation. Falsifier: a reproduced fixture violating the pairwise priority oracle, or evidence that the stipulated input ordering was misrepresented. Real-world applicability would require a jurisdiction-qualified historian or legal expert, source-version mapping and separate validation.

## Implementation possibility
A read-only archival search interface could retain source type, jurisdiction, effective interval, version and uncertainty, and present conflicting records without auto-resolving them. Never promote a policy or determine enforceability from this reference. The methodological bridge to software provenance is constructed, not legal equivalence.

## Reproducibility
Run CODE.py (Python standard library) and TEST.py in the same directory, originally named MMM-MAIN-034-CODE.py and MMM-MAIN-034-TEST.py. The 512 fixtures and independently expressed pairwise maximality oracle are deterministic. Tests are not external peer review. No novel general legal principle is claimed.

## References
1. EUR-Lex, Consolidated texts, Publications Office of the EU. https://eur-lex.europa.eu/collection/eu-law/consleg.html?locale=en (accessed 2026-12-28; documentation status, date and source tagging).
2. The National Archives, Understanding legislation. https://www.legislation.gov.uk/understanding-legislation (accessed 2026-12-28; editorial changes and application effects).
