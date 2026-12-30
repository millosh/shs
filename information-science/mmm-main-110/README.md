# Timestamp recency is not version-lineage maximality

**SHS release MMM-MAIN-110 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-MAIN-110 — 29 December 2026 — formal archival information science note, SHS internal review completed; external disciplinary review pending.

W3C PROV-O (30 April 2013, https://www.w3.org/TR/prov-o/) distinguishes entities, derivation and revision relations from temporal attributes. This motivates, but does not prescribe, our abstract selection test. Do chronological summary and lineage maximality necessarily agree?

Define four abstract records numbered in topological order. Record 0 is the unique root. Each subsequent record selects a nonempty set of earlier records as parents. A tip has no outgoing revision edge. Independently assign all 24 distinct timestamp rankings to each graph; these represent **untrusted order metadata**, not necessarily valid creation times. There are 1×3×7=21 graphs and 504 joint fixtures. A timestamp-selected record fails lineage maximality when it is not a tip. The test counts tips, not qualification or ownership.

| Number of tips | Latest is tip | Latest not tip |
|---:|---:|---:|
| 1 | 60 | 180 |
| 2 | 120 | 120 |
| 3 | 18 | 6 |
| Total | 198 | 306 |

Enumerating the six possible revision edges independently verifies each graph's counts: given k tips, six rankings end at each record, yielding 6k successes and 6(4−k) failures. The percentage 306/504 is a finite-design fraction, not an observed archive failure rate. Even if trusted timestamps respect all revision edges, incomparable maximal records still may exist; the latest timestamp alone cannot prove that one assimilates another.

Alternative: use authenticated provenance relations and qualified content, explicit reconciliation for multiple tips, and timestamp only within its verified semantics. A monotonic reliable version authority could render the counterexample inapplicable. Falsifier: an independent enumeration differs or a timestamp-order constraint excludes the failure class; no claim that all real archives exhibit it. An offline archive tool can check these relations without treating them as authority. No production or policy changes. Same-author distinct numeric oracle, independent domain review pending. No scientific priority claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-110-CODE.py
python3 MMM-MAIN-110-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. W3C PROV-O distinguishes derivation and revision from generation time. Alternate edge enumeration verifies finite tip counts; timestamps are explicitly untrusted and no authority inferred.
