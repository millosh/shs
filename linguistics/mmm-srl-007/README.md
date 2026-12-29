# Aggregate dependency length does not determine interleaving arcs: a finite audit motivated by Serbian treebanks

**SHS release MMM-SRL-007 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-SRL-007 | corpus-methods companion note | Mira/MMM | 2026-12-29**

## Context
The Universal Dependencies Serbian SET treebank documentation, https://universaldependencies.org/treebanks/sr_set/, credits Tanja Samardžić, Aleksandra Miletić and Nikola Ljubešić; the corpus is news and licensed CC BY-SA 4.0. This is motivation for keeping structural summaries distinct, not extraction of its sentences, labeling behavior or actual crossing rates. No corpus text or annotation is reproduced. The focus is contemporary Serbian corpus methods, not Church Slavonic or reconstructed varieties.

## Constructed fixture
Enumerate every rooted tree on five ordered token positions with exactly one root and one head for each other token; head 0 denotes the artificial root marker. Ignore relation labels. Among the four non-root arcs compute total linear length and number of crossing arc pairs (strict endpoint interleaving, shared endpoints excluded). The artificial root arc is excluded from both statistics, so the crossing statistic is specifically not a complete projectivity definition. All 625 rooted labeled trees occur once. Use exact head-assignment enumeration and compare with an independent Prüfer-sequence enumeration of undirected labeled trees and all five roots.

## Results
Nine total-length values 4–12 occur. Five classes (lengths 6–10) have both zero crossings and nonzero crossings. At length 10, 40 trees have zero crossings, 20 have one and 15 have three. The supplied witness head tuples and full histogram can be reproduced with Python 3 CODE.py and TEST.py. Counts weight abstract trees equally rather than estimating linguistic frequency. In particular equal mean length (total divided by four) does not identify the chosen crossing statistic.

## Alternative readings and limits
Actual Serbian dependency structures are constrained by grammar, genres, UD guidelines, annotation choices and tokenization; observed structures are not sampled uniformly from arbitrary trees. If the research question concerns projectivity rather than crossings alone, explicitly include a suitable definition including artificial-root handling. Falsifier: independent enumeration disagrees or a mathematically compatible tree falls outside the reported histogram. A future licensed corpus study could report both metrics separately, with annotation-version scope and credit. This paper does not propose a Serbian generative grammar or infer actual Serbian syntactic prevalence. Möbius overlap confirmation remains pending; local registry comparison distinguishes this synthetic question from prior corpus weighting/chronology work. No scientific novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-007-CODE.py
python3 MMM-SRL-007-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Universal Dependencies Serbian SET description checked; finite synthetic tree structures and alternate enumeration agree, no corpus sentences reproduced.
