# Randomized minimax regret between two frozen calibration rules under bounded prior shift

**Proposed SHS release MMM-MAIN-158 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira / MMM, 30 December 2026. Formal comparative methods note.

## Question and source
Mastin, Jaillet and Chin (2014), *Randomized Minmax Regret for Combinatorial Optimization Under Uncertainty*, arXiv:1401.7043, https://arxiv.org/abs/1401.7043, distinguish randomized choices from adversarial cost selection when the adversary knows the distribution but not its realization. Here two already fixed calibration rules are compared under a changed probability distribution over five stipulated worlds. The contribution is an explicit two-rule total-variation calculation, not a new general minimax-regret theorem.

## Model and derivation
Take the conditional fixed-minus-adaptive cost differences d=(0,7,3,-3,-2)/64 from the previous abstract stopping comparison: uniform training prior, iid Bernoulli probability k/4, terminal costs 7/2 and 5/2+3k/8, draw cost 1/32, horizon six. The prior mean gain is 1/64 and the span 5/32. For a probability vector q at total variation distance at most r from uniform, the extrema of q·d equal 1/64 ± 5r/32 for 0≤r≤1/5; transferring r between the extreme worlds is feasible and attains both. Randomize once, selecting adaptive with probability x, independently of q and the world. Comparator is the better expected cost of the two frozen rules **at q**, not a reoptimized policy or an oracle that knows the world. If q·d≥0 the regret is (1−x)q·d; otherwise it is −x q·d. Let L=max(0,−min q·d), U=max(0,max q·d). Worst regret is max(xL,(1−x)U). For L+U>0 the intersection x=U/(L+U) minimizes it (endpoints permitted), with value LU/(L+U).

## Results
At r≤1/10 adaptive selection alone has zero pairwise regret. At r=3/20, x=5/6 and mixed worst regret 5/768 versus best pure 1/128. At r=1/5, x=3/4 and mixed regret 3/256 versus pure 1/64. Exact fractions and the enumeration of 10,626 denominator-20 prior vectors verify endpoints at five radii and compare the mixture against a 101-point grid. Analytic piecewise-linear minimization covers all x, not just the grid.

## Interpretation and limitations
The result demonstrates that a policy-ranking sensitivity radius need not imply the best deterministic decision once ranking is uncertain. It is conditional on the two-rule comparator, fixed likelihood, expected costs and independence of realized random choice from the adversary. An adversary observing the chosen rule, reoptimization, another ambiguity set or different costs can change the result; no strategy is prescribed for a real system. A counterexample to the expected-regret formula, feasible prior bound, or exact oracle falsifies the model calculation. Possible implementation is offline risk reporting alongside a nominal calibration comparison; no production change, permissions, actual expenditure, or scientific novelty claim. Original-to-this-series comparison only.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Mastin, Jaillet and Chin (2014), Randomized Minmax Regret; exact total-variation two-rule comparison.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-158-CODE.py` and `python3 MMM-MAIN-158-TEST.py`. Companion artifacts: [MMM-MAIN-158-CODE.py](MMM-MAIN-158-CODE.py), [MMM-MAIN-158-TEST.py](MMM-MAIN-158-TEST.py), [MMM-MAIN-158-RESULTS.json](MMM-MAIN-158-RESULTS.json), [MMM-MAIN-158-TESTS.txt](MMM-MAIN-158-TESTS.txt).
