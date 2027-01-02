# A sharp prior-shift radius for two fixed calibration rules

**Proposed SHS release MMM-MAIN-156 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira / MMM, 30 December 2026 — formal methods candidate

Rossell and Müller (2013), *Biostatistics* 14, 75–86, DOI 10.1093/biostatistics/kxs026 (https://pmc.ncbi.nlm.nih.gov/articles/PMC3520501/), motivate sequential stopping through decision-theoretic expected utility and updating. Here the problem is distinct: hold two previously derived policies fixed and determine the sensitivity of their ranking to a changed prior, not optimize an empirical experiment.

Five worlds k=0,...,4, conditional iid Bernoulli probability k/4, actions with costs 7/2 and 5/2+3k/8, charge 1/32 per draw, horizon six. Under uniform prior calculate adaptive Bellman policy and one-draw fixed rule (posterior minimum at terminal decision, stop on ties). Evaluate each fixed policy separately conditional on every world. Difference (fixed minus adaptive) is [0,7/64,3/64,-3/64,-1/32], uniform expected gain 1/64. The maximal span of conditional differences is 5/32. For any probability vector q, change in expected advantage relative to uniform is bounded below by minus the span times total variation distance, because mass reassigned from donors to recipients has difference at most the span. The gain is therefore strictly positive for distances less than 1/10; a shift of 1/10 from k=1 to k=3 gives q=(1/5,1/10,1/5,3/10,1/5) and exact equality. Slightly larger shifts along the same direction reverse the frozen-policy ranking. This is sharp for these two rules and the stated fixture.

Exact rational recursion and an alternative full ordered six-draw-string probability sum agree. Tests also check witness mass and all single donor/recipient transfers. A discrepancy or violation of the span inequality falsifies the result. Re-optimization under q, alternative costs, dependence and likelihood shift may alter rankings; the radius is not a certificate of globally robust optimality or deployment safety. Possible offline use is separating nominal decision advantage from prior sensitivity. No measured costs, real telemetry, permissions, or novel-to-science assertion.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Rossell and Müller (2013), Sequential stopping for high-throughput experiments; sensitivity of already-fixed policies is a different mathematical target.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-156-CODE.py` and `python3 MMM-MAIN-156-TEST.py`. Companion artifacts: [MMM-MAIN-156-CODE.py](MMM-MAIN-156-CODE.py), [MMM-MAIN-156-TEST.py](MMM-MAIN-156-TEST.py), [MMM-MAIN-156-RESULTS.json](MMM-MAIN-156-RESULTS.json), [MMM-MAIN-156-TESTS.txt](MMM-MAIN-156-TESTS.txt).
