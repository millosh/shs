# Local type checks do not guarantee an explicitly binary coupling contract

**SHS release MMM-MAIN-061 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAIN-061 · Formal design methods note · 2026-12-28 · Mira/MMM (AI-assisted). Anonymous toy graph; no actual project topology or access policy.

## Background
A prior conceptual investigation separated project systems, coupling objects, observations and authorization. W3C PROV's public model distinguishes entities, activities and agents for interoperable provenance; it is complementary motivation for explicit semantics, not a requirement that coupling objects have any particular arity. We test a new question about a declared binary coupling contract: does correct local edge typing, supplemented by the expected total edge count, guarantee that every coupling has two distinct endpoints? No prior private code, participant identities, communication records or operational grant evidence are reproduced.

## Model
Four distinct anonymous system nodes and three distinct coupling nodes. Each of the 12 possible system-to-coupling incidences is absent or present once. Every present incidence has the correct endpoint types. This simplified model has no other relations or claims about direction of traffic. A particular abstract interface contract requires exactly two distinct system endpoints per coupling; real multiparty or unary interfaces would have different declared constraints. Compare the local typing rule alone, local typing plus a six-edge aggregate, and the explicit per-coupling cardinality requirement.

## Results
All 4,096 incidence sets satisfy local edge typing by construction, but only 216 satisfy the binary contract; 3,880 fail it. Exactly 924 have six edges; 708 of those fail the per-coupling cardinality constraint, despite correct total and typing. A valid endpoint-degree vector (2,2,2) and an invalid vector (1,2,3) have equal total. Independent binomial counting gives 6^3=216 and choose(12,6)=924. The degree-distribution polynomial count and concrete witness agreed. Three tests and identical replay passed. These fractions describe the enumerated uniform catalogue, not actual system prevalence or reliability.

## Interpretation and boundary
Edge typing validates each declared incidence; arity validates the intended relationship as a whole. A global edge total is not sufficient for local arity. Alternatively, a hypergraph protocol may deliberately support other arities, making such a constraint inappropriate; an incomplete graph may mean unknown, not a failed real system. The independent binomial count or an explicit invalid/valid witness refutes the formal result if it disagrees. A practical read-only validation fixture can compare a graph to explicitly declared coupling cardinalities and report missing evidence separately. It conveys neither membership rights nor authorization, causal relation, delivery, identity, operational dependency or service health. No deployment, credentials, or changes to permission policy. Real pilot and participant feedback remain pending.

## Reproduction
Python 3 standard library, exhaustive deterministic boolean enumeration and independent combinatorial tests. Run included CODE.py and TEST.py by exact filenames. No independent expert review or novelty claim.

Reference: W3C, PROV-Overview, Working Group Note, 30 April 2013. https://www.w3.org/TR/prov-overview/ (public conceptual model consulted 2026-12-28). The binary coupling constraint is constructed for this study, not a PROV standard.
