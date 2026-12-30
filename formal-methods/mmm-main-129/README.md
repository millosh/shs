# Final success does not certify a chosen intermediate contract: finite map audit

**SHS release MMM-MAIN-129 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM, 2026-12-30 — formal methods note, no operational policy or permissions.

## Background
C. A. R. Hoare (1969), An axiomatic basis for computer programming, https://doi.org/10.1145/363235.363259, formalized assertions and program reasoning. In this independently constructed finite illustration, examine an explicit intermediate assertion rather than termination or runtime fitness. 

## Method
On states {0,1,2}, enumerate all pairs of total deterministic maps f and g. For fixed assertions P={0}, Q={0,1}, R={2}, composite success means g(f(0))=2. The two local assertions are f(0) in Q and g(q)=2 for every q in Q. These are conventional set-based contracts, not a real authorization system. All 27×27 combinations are enumerated. Of 243 pairs with composite success, 54 meet both local contracts; 108 satisfy the first only, nine satisfy the second only, 72 satisfy neither. An alternate preimage tally (9 multiplicity for the unconstrained f entries) gives identical counts. Both local assertions imply composite success, not conversely.

## Interpretation
A chosen Q may be unnecessarily strong, weak or semantically inappropriate; a different Q can make factorization possible. Endpoint checking observes only the tested initial state; it cannot certify conditions across a stipulated intermediate domain. The example assumes total maps, exact state space and fixed assertions, so no result about nontermination, actual safety or production access follows. The implementation possibility is an offline contract test fixture for explicit pre/postcondition coverage and failure abstention under independent approval. Falsifier: exact preimage tally contradiction or a correctly scoped alternate contract that changes the claim. Independent external disciplinary review pending; no scientific novelty asserted.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-129-CODE.py
python3 MMM-MAIN-129-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Hoare 1969 confirms axiomatic assertion context. 729 total map pairs, 243 composite successes, and all four contract bins match preimage tally. No real authorization or safety guarantee.
