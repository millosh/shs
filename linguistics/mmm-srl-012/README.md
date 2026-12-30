# Equal adjacent category counts do not identify three-position diversity

**SHS release MMM-SRL-012 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-SRL-012 — 29 December 2026 — synthetic corpus methods note, SHS internal review completed; external disciplinary review pending.

Universal Dependencies Serbian SET (https://universaldependencies.org/treebanks/sr_set/, accessed 29 Dec 2026) documents a contemporary Serbian news treebank, credited to Tanja Samardžić, Aleksandra Miletić and Nikola Ljubešić, with CC BY-SA 4.0 licensing. Its category and tokenization documentation motivates reporting order-sensitive features when comparing annotated sequences. No corpus content is downloaded, copied or analyzed. The A and B symbols are anonymous classes and do not represent actual Serbian words, cases, dialects, syntax, historical attestations or a grammar.

Fix length eight with four A and four B. For each of 70 distinct sequences preserve initial/final symbols and full adjacent-pair counts AA, AB, BA, BB. Compare distinct contiguous triples per sequence. Grouping yields 14 summary classes, six with unequal triple richness. First ambiguous summary: endpoints A,A and adjacent counts (1,2,2,2). AABBABBA has four distinct triples, AABABBBA has six. Both start/end A and have four of each anonymous symbol. A binary-mask enumeration independently counts adjacent and triple patterns using integer bit codes, confirming counts and witnesses.

This differs from marginal paired agreement or dependency crossings: here all adjacent-pair counts and boundaries agree while longer-order diversity differs. Alternative: a constrained first-order Markov model can provide a conditional prediction of expected triples; it does not fix the realized sequence without further conditions. Actual tokenization, genre and morphosyntactic constraints may exclude witnesses. Falsifier: alternative enumeration differs or a stipulated constraint removes the counterexamples. Offline corpus-statistic qualification only, with future licensed data, annotation provenance, genre and historical varieties distinguished. No claim about Serbian linguistic facts beyond source documentation; external linguistic review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-012-CODE.py
python3 MMM-SRL-012-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official UD Serbian SET overview confirms news corpus, contributors and license. All 70 abstract binary sequences and six ambiguous classes reproduced, including 4/6 triple witness. No actual corpus usage asserted.
