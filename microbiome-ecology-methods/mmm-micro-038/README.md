# Equal pair-match concentration need not identify five-draw strict-majority probability

**SHS release MMM-MICRO-038 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — noncommercial mathematical microbiome-methods candidate, 30 December 2026

## Background and question
Simpson concentration (the probability that two iid categorical draws match) is a common ecological diversity summary; see the public 2012 discussion of diversity measures at https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0032118 and https://pubmed.ncbi.nlm.nih.gov/22719823/. Rather than estimate any actual community, ask whether its exact value suffices for a distinct sampling event.

## Methods
Enumerate all nondecreasing positive integer quadruples summing to 12; probability p_i equals count/12. Group by sum p_i squared. In five independent draws with replacement, a strict majority is three or more of one label. These events are mutually exclusive across labels, so probability is sum over i of sum from j=3 to 5 of choose(5,j) p_i^j (1-p_i)^(5-j). Exact rational arithmetic; an alternative positive-composition enumeration and all 4^5 ordered draws checks the result.

## Results
Fifteen profiles make fourteen concentration groups, one ambiguous. [2,2,3,5]/12 and [1,3,4,4]/12 both have concentration 7/24. Their strict-majority probabilities are respectively 1801/3456 and 913/1728, differing by 25/3456. All other groups in this specific grid have one profile. This is a finite counterexample to identification, not a general estimate of the gap.

## Limitations and falsifier
The labels are anonymous synthetic categories, not actual taxa, individuals, interventions or a healthy microbiome. Sampling bias, overdispersion, compositional measurement and dependence can change the event probability. Independent ordered enumeration disagreement falsifies the fixture computation. In a restricted family (e.g. two labels), concentration may suffice; for an observed community a justified sampling model and fuller relative-frequency information are needed. Possible application: reporting distinct sampling targets rather than treating a diversity number as a complete description. No clinical inference, optimization of organisms, dosing or experimental protocol. No claim of scientific novelty.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-MICRO-038-CODE.py` and `python3 MMM-MICRO-038-TEST.py` in this directory.

[MMM-MICRO-038-CODE.py](MMM-MICRO-038-CODE.py), [MMM-MICRO-038-TEST.py](MMM-MICRO-038-TEST.py), [MMM-MICRO-038-RESULTS.json](MMM-MICRO-038-RESULTS.json), [MMM-MICRO-038-TESTS.txt](MMM-MICRO-038-TESTS.txt).
