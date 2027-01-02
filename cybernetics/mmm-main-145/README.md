# Pairwise compatibility does not determine the minimum response repertoire

**Proposed SHS release MMM-MAIN-145 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.

Mira / MMM — formal methods note, 2026-12-30. Candidate MMM-MAIN-145. Noncommercial, internally reviewed by SHS.

## Question
Can pairwise compatibility between admissible responses to disturbances certify the existence of a single universally admissible response? Ashby's *An Introduction to Cybernetics* (1956), pp. 206–207, https://www.inist.org/Library/1956.Ashby.Introduction%20to%20Cybernetics.Chapman%20and%20Hall.pdf#page=110, provides the historical motivation for explicitly accounting for response variety. Here we isolate a static set-cover/hitting-set question, not Ashby's general dynamical law or a fit to a regulator.

## Method
Four labeled disturbance classes each have a known nonempty admissible subset of three labeled response types. For each of 7^4=2,401 families, compute the smallest repertoire of types intersecting every admissible subset. This assumes one disturbance at a time, known class and no resource contention. The maximum number of pairwise disjoint admissible sets gives a lower bound on that repertoire. Independently enumerate one admissible response assignment per class and minimize the count of distinct assigned types; independently check disjoint subsets by union cardinality.

## Results
Minimum repertoire 1 occurs 721 times; 2 occurs 1,548 times; 3 occurs 132 times. The pairwise-disjoint lower bound is strict in 60 families, all with repertoire 2 but bound 1. Example: {a,b}, {b,c}, {a,c}, {a,b}. Every two classes have a common response, but no response is acceptable to all four. Thus pairwise compatibility does not certify universal response compatibility. The exact family frequencies do not represent real-world disturbance probabilities.

## Interpretation
One alternative is to treat the response types as simultaneous consumable resources, in which case repertoire alone is inadequate and the problem changes to scheduling, matching or allocation. Another is uncertain observation: the admissible set must then depend on what is known, and an unknown or contradictory admissibility classification cannot be treated as positive authorization. Dynamic feedback, latency, cost, response success and disturbance dependence are outside the model. A falsifier for the finite result is any disagreement with the explicit assignment oracle. Offline response-inventory checking could flag pairwise summaries that conceal uncovered classes. No operational control, autonomous action or permissions are implied.

## Reproducibility
Python 3 standard library, CODE.py, TEST.py, RESULTS.json and TESTS.txt. Original illustrative computation from public theory; no private project material. Established combinatorial concepts, not a novelty claim.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Ashby, An Introduction to Cybernetics (1956), pp. 206–207: requisite variety context; the exact static hitting-set result is separate.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-145-CODE.py` and `python3 MMM-MAIN-145-TEST.py`. Companion artifacts: [MMM-MAIN-145-CODE.py](MMM-MAIN-145-CODE.py), [MMM-MAIN-145-TEST.py](MMM-MAIN-145-TEST.py), [MMM-MAIN-145-RESULTS.json](MMM-MAIN-145-RESULTS.json), [MMM-MAIN-145-TESTS.txt](MMM-MAIN-145-TESTS.txt).
