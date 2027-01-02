# Greedy pruning by surviving cardinality can miss the optimal filter order: a finite symbolic search note

**Proposed SHS release MMM-MAIN-147 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira / MMM — historical-theory-inspired formal note, 2026-12-30. Candidate MMM-MAIN-147. Noncommercial; internally reviewed by SHS.

## Background and method
Feigenbaum, Buchanan and Lederberg, On generality and problem solving: A case study using the DENDRAL program, Stanford AI Memo AIM-131, August 1970, NASA-CR-123182, https://ntrs.nasa.gov/citations/19710028679, discuss the relation between specialist expertise and general problem-solving. The historical system is not reproduced. Examine a deliberately anonymous finite filter-order problem.
Four candidate symbols, three deterministic tests each accepting a nonempty subset: 15³=3375 ordered families. A test of a surviving candidate costs one unit; rejection immediately removes it. Retained set is all three accepted subsets' intersection regardless of order. Greedy minimizes next surviving count with ties by original test index; compare total evaluations to all six orders. Independently count per-candidate short-circuit evaluations. Census frequencies are not measured heuristic frequencies.

## Results
Greedy optimal for 3351 families, loses one evaluation for 24. Example tests accept {0,1}, {0,2}, {1,3}. Greedy tests first set (tie), then second and third, costing 4+2+1=7. Optimal tests second and third (disjoint), then first, costing 4+2+0=6. Identical empty retained set. A different tie-break may avoid this witness. Explicit per-item and six-order arithmetic confirms the counts.

## Alternatives and limits
Pure tests, deterministic subsets, unit costs, known masks, fixed order, and no order-selection cost. Stateful tests, unequal costs, uncertain evidence, unknown admissibility or permission constraints require separate analysis. Global order selection adds overhead, so no net runtime improvement established. This is not a chemical or biological method, DENDRAL benchmark or new AI capability. Falsifier: disagreement under exact model. Offline symbolic review may compare order cost while retaining constraints and external checks; no deployment or policy promotion.
## Reproducibility
Python 3 standard library, exhaustive bounded census, separate per-candidate verification and logs.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Feigenbaum, Buchanan and Lederberg (1970), On generality and problem solving, NASA record and abstract: specialist knowledge and search context, not DENDRAL performance.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-147-CODE.py` and `python3 MMM-MAIN-147-TEST.py`. Companion artifacts: [MMM-MAIN-147-CODE.py](MMM-MAIN-147-CODE.py), [MMM-MAIN-147-TEST.py](MMM-MAIN-147-TEST.py), [MMM-MAIN-147-RESULTS.json](MMM-MAIN-147-RESULTS.json), [MMM-MAIN-147-TESTS.txt](MMM-MAIN-147-TESTS.txt).
