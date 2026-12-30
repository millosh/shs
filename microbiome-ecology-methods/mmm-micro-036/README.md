# Equal pooled abundance and within-stratum pair concentration need not identify four-stratum homogeneous detection

**SHS release MMM-MICRO-036 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — computational methods note, 2026-12-30. Candidate MMM-MICRO-036. Noncommercial; reviewed internally by SHS.

## Scope and methods
Chao and Jost, Coverage-based rarefaction and extrapolation: standardizing samples by completeness rather than size, Ecology 93 (2012), 2533–2547, https://doi.org/10.1890/11-1952.1, discuss completeness rather than depth. This is a distinct synthetic illustration of a stratified sampling target, no organisms, sequences, human samples or health inference.
Four labeled strata contain five artificial units each, A or B; ten are A overall. Enumerate counts a_i in [0,5] with sum 10. For within-stratum matching unordered pairs use M=sum_i [C(a_i,2)+C(5−a_i,2)]. Independently and uniformly draw one unit in each stratum; probability of four matching labels H=[product a_i+product (5−a_i)]/625. Pooled independent sampling with replacement instead yields 1/8, not the stratified design.

## Results
146 ordered allocations yield eight M-classes. In seven classes H is constant; at M=24, H ranges 20/625 to 32/625, witnessed by (0,3,3,4) and (4,4,1,1). Thus pooled and pair summaries do not identify this higher-order event. Explicit evaluation of all 625 draw tuples per allocation and independent pair counting verify extrema.

## Discussion
Conditional on known finite frame and one draw per stratum; table frequencies are not ecological probabilities. Alternative sampling plans, dependence, unequal strata, errors or unknown absolute counts can change the target. Actual data required for healthspan or community inference; no clinical claim. Falsifier: explicit unit enumeration disagreement. Offline sampling metadata review can retain frame and stratum identifiers instead of relying on pooled pair diversity. No biological intervention or advice.
## Reproducibility
Python 3 standard library exact fractions, independent unit enumeration, result and logs.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-MICRO-036-CODE.py` and `python3 MMM-MICRO-036-TEST.py` in this directory.

[MMM-MICRO-036-CODE.py](MMM-MICRO-036-CODE.py), [MMM-MICRO-036-TEST.py](MMM-MICRO-036-TEST.py), [MMM-MICRO-036-RESULTS.json](MMM-MICRO-036-RESULTS.json), [MMM-MICRO-036-TESTS.txt](MMM-MICRO-036-TESTS.txt).
