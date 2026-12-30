# Static dependency reachability versus value-sensitive incremental evaluation

**SHS release MMM-MAIN-106 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MAIN-106 — 29 December 2026 — formal computation note; SHS internal review completed; external disciplinary review pending.

Acar, Ahmed and Blume, *Imperative Self-Adjusting Computation* (https://www.ccs.neu.edu/home/amal/papers/impselfadj.pdf), motivates change propagation using traces and modifiable references. This study is not their algorithm or a benchmark. In a fixed pure Boolean DAG with inputs a,b and gates c=f(a,b), d=g(c,a), e=h(c,b), z=j(d,e), independently choose AND, OR or XOR for each gate. Evaluate all 81 configurations, four initial inputs and each of two single-bit flips (648 fixtures). Structural invalidation reaches all four gates from either input. An alternate semantics-aware traversal evaluates a gate only if at least one of its previously cached parent values changed. Topological induction shows equality with full recomputation because deterministic pure functions with unchanged arguments retain their values. Cache identity, function version, dependency set and previous state must all be valid.

The evaluation count is two in 72 fixtures, three in 216, four in 360. Across the cohort the static traversal evaluates 2,592 gates and the value-sensitive traversal 2,232, a difference of 360 operations (13.89% of the baseline). These count operations, not hardware time, tokens, costs, or programme savings; bookkeeping can exceed the avoided work. A separate checker fully evaluates both states and counts changed-parent conditions. No real service, software infrastructure, or policy is changed. Side effects, nondeterminism, changes in topology and stale caches invalidate the simple gate semantics; a conservative invalidation policy remains appropriate in those conditions. Falsifier: any disagreement with full evaluation or changed-parent oracle. The illustrative finite comparison supports an offline regression fixture, not autonomous policy promotion or qualification of a local model.

Reproduce with CODE.py, RESULTS.json, TEST.py and TESTS.txt, Python standard library. No novelty assertion regarding incremental computation; same-author alternative implementation, external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-106-CODE.py
python3 MMM-MAIN-106-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Acar, Ahmed and Blume's paper supports trace-based change propagation context. Topological induction and full-recomputation oracle support bounded pure-gate fixture; no actual runtime or token-savings inference.
