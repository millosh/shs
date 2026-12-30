# Singular case counts need not preserve the ranking of marginal case totals: Serbian UD SET metadata

**SHS release MMM-SRL-015 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • corpus annotation methods, pending independent review

Public UD Serbian SET release context (2.19, news genre, CC BY-SA 4.0), https://universaldependencies.org/treebanks/sr_set/ and specific pages https://universaldependencies.org/treebanks/sr_set/sr_set-feat-Case.html and https://universaldependencies.org/treebanks/sr_set/sr_set-feat-Number.html, consulted 2026-12-29. Credit Tanja Samardžić, Aleksandra Miletić, Nikola Ljubešić and UD contributors. Only factual aggregate annotation counts used; no corpus sentences or lexical examples reproduced.

The Case page reports 23,810 noun tokens with nonempty Case, of which 17,402 also have Number=Sing. Case counts are Acc 5,125, Dat 608, Gen 8,158, Ins 1,085, Loc 2,837, Nom 5,995, Voc 2. The question is whether these exact margins identify which of the genitive or nominative categories contains more singular annotations. The study does not assume that all non-singular annotations are plural or that a data source outside the stated case-annotated universe has the same counts.

Let each cell x_c denote the unknown count of singular annotations in case c, constrained by 0≤x_c≤count_c and sum x_c=17,402. Enumerate feasible genitive counts and the attainable endpoints of nominative counts, allocating remaining singular tokens among other cases. The exact conditional difference x_Gen−x_Nom ranges from −4,245 (1,750 versus 5,995) to 8,158 (8,158 versus 0). The extreme allocations are explicit in RESULTS.json; an independent linear-objective greedy argument verifies the sharp bounds. Thus the marginal Gen–Nom ordering cannot establish that ordering within the singular subset under these constraints. Actual joint counts could narrow these bounds; they were not obtained, and candidate allocations are not actual Serbian measurements.

A separate genre, release, annotation convention or access to an authorized joint table could affect interpretation. This does not test syntactic theory, classify Serbian speakers or historical varieties, infer corpus representativeness or grammar frequency. A relevant joint table or corrected metadata changes scope; an independently computed endpoint disagreement falsifies the arithmetic. Offline annotation reporting audit only. Python CODE.py, TEST.py, exact results and test log. No corpus-derived text used. Not independently peer reviewed; scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-015-CODE.py
python3 MMM-SRL-015-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official Case page confirms seven noun case counts and 17402 singular annotations in 23810 case-tagged nouns. Exact sharp difference endpoints and alternate greedy objective agree; no actual joint counts inferred.
