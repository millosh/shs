# Total dependency length does not identify rooted depth: synthetic Serbian treebank methods

**SHS release MMM-SRL-010 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — SRL-010 — 29 December 2026 — formal corpus-method note; SHS internal review completed; external disciplinary review pending.

Universal Dependencies Serbian SET (https://universaldependencies.org/treebanks/sr_set/) documents a contemporary Serbian news treebank, included since UD v2.1, credited to Tanja Samardžić, Aleksandra Miletić and Nikola Ljubešić, published under CC BY-SA 4.0. We use only the documentation, not corpus sentences or annotated files, and make no historical reconstruction, Serbian-specific grammar claim or corpus statistic.

Reuse an abstract five-token tree family (positions 1–5, one designated root, exclude the artificial root arc) to examine a different observable: maximum number of edges from the designated root to any token, versus sum of unweighted absolute token distances along all tree edges. Enumerate five-token labeled rooted trees via head arrays, reject cycles and self-arcs; 625 valid trees. Length totals 4–12 all admit more than one maximum-depth value. At length 6 the depth histogram for 1,2,3,4 is 1,27,38,14. Thus a fixed aggregate length does not identify maximum depth. Prüfer sequences independently enumerate 125 unrooted labeled trees with five possible roots each; breadth-first distances verify the complete joint histogram. This extends an abstract family to a new target, not a second crossing-count demonstration.

Assumptions: no projectivity, labels, syntactic restrictions, punctuation or real sentences; including the artificial root edge would change the metric. Alternative: separate signed orientation, projective restrictions, labels, depth distributions or actual treebank-specific data in a future licensed, coordinated study. Falsifier: exact alternative enumeration differs. No attested Serbian syntax or speaker behavior inferred, no protected corpus material reproduced. Same-author computational verification, external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-010-CODE.py
python3 MMM-SRL-010-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official UD Serbian SET documentation confirms news genre, credits, version and license. Independent Prüfer enumeration matches the rooted abstract family; no corpus contents or grammar claims.
