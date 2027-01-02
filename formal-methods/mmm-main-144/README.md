# When graph navigation ceases to certify provenance: a finite typed-path counterexample census

**Proposed SHS release MMM-MAIN-144 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.

Mira / MMM — methods note, 2026-12-30. Candidate MMM-MAIN-144. Noncommercial, internally reviewed by SHS.

## Abstract
A short path in a research graph need not certify the kind of relationship it is used to establish. We exhaustively compare unrestricted reachability to a narrowly defined lineage-plus-implementation path language on 4,096 four-vertex directed acyclic graphs. While 3,927 contain a path between designated endpoints, only 1,423 satisfy the typed rule. In 274 graphs the shortest admissible path is longer than the shortest unrestricted path. This is a finite combinatorial result, not an empirical assessment of any research graph or a new provenance standard.

## Method and interpretation
The W3C PROV-O Recommendation (2013), https://www.w3.org/TR/prov-o/, motivates retaining qualified relationships instead of collapsing them to generic associations. Our constructed grammar is separate from PROV-O: order vertices 0–3; every forward pair has exactly one state: absent, lineage L, analogy A, or implementation I. An admissible proof-shaped path from 0 to 3 has word L*I, so an implementation edge must end the path, possibly after zero lineage edges. All other paths remain available for discovery but do not count for that declared target. The choice of grammar is an illustrative assumption, not a universal definition of provenance or verified implementation.

Compute untyped shortest distances and typed minimum lengths; independently enumerate increasing vertex sequences and evaluate their edge words. All 4^6 assignments have equal enumeration weight, not empirical probabilities. Results: 169 disconnected; 2,504 reachable only under the unrestricted rule; 1,423 reachable under both; 274 of the latter have a strictly longer admissible path. The exact histogram is in RESULTS.json. Enumeration and independent path-word oracle agree, including direct implementation paths and disconnected cases.

The distinction is between discovery utility and certification sufficiency, not between good and bad edges. Even the accepted path language does not establish original source authenticity, valid permission, causal influence, or correct software. A path with analogy could be a legitimate retrieval shortcut under a different target, and a typed edge may itself be false. A richer grammar, cycles, parallel edges and missing observations are outside this census. Falsifier: any assignment for which explicit path-word enumeration disagrees, or a counterexample to the reported counts under identical rules. A proposed offline evidence reviewer can retain both distances and refuse to substitute one for the other. No operational deployment, access-grant or policy promotion.

## Reproducibility
Run the accompanying CODE.py and TEST.py with Python 3 standard library; the test uses explicit path words rather than the dynamic reachability routine. Exact results and test transcript accompany the note. No claim of scientific novelty beyond this finite illustration; no private graph or records included.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. W3C PROV-O (2013): qualified provenance relationships; not the paper’s invented path grammar.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-144-CODE.py` and `python3 MMM-MAIN-144-TEST.py`. Companion artifacts: [MMM-MAIN-144-CODE.py](MMM-MAIN-144-CODE.py), [MMM-MAIN-144-TEST.py](MMM-MAIN-144-TEST.py), [MMM-MAIN-144-RESULTS.json](MMM-MAIN-144-RESULTS.json), [MMM-MAIN-144-TESTS.txt](MMM-MAIN-144-TESTS.txt).
