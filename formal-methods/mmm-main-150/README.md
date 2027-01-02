# Marginally identified evidence routes: worst-case cost versus worst-case regret

**Proposed SHS release MMM-MAIN-150 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira/MMM, 2026-12-30. Formal methods note, noncommercial candidate MMM-MAIN-150, internally reviewed by SHS.

## Question and context
Mastin, Jaillet and Chin, *Randomized Minmax Regret for Combinatorial Optimization Under Uncertainty* (2014 preprint, https://arxiv.org/abs/1401.7043), distinguish commitment to a mixed strategy from an adversary seeing its realized action. We use that established distinction in a miniature abstract sequential evidence fixture. This is a distinct uncertainty/decision objective extension of an exact known-joint-distribution cost analysis, not an operational policy.

Two routes each have four valid cases among eight; the joint-valid count k is unknown in 0..4. Checking a route costs one, validated payload retrieval one, and direct verified evidence four. A failed check yields no admissible payload. Policies compare a single route followed by direct evidence on failure (S) and checking a second route on failure before direct evidence (T). Direct alone costs 4 and is dominated by S. Symmetric order has identical expectation. These are abstract costs, not time, money, real permissions or actual telemetry.

## Results
Expected costs S=7/2 and T=5/2+3k/8. The oracle with known k selects their minimum. Pure regret: S worst-case 1, T worst-case 1/2. For probability p of choosing T, worst-case expected regret is max(1-p,p/2), attained at k=0 or k=4. Its minimum is 1/3 at p=2/3, versus 1/2 best pure. Worst-case *absolute expected cost*, however, prefers S (7/2 vs 4 for pure T, and 23/6 for the regret-optimal mixture). The preferred policy depends on the objective. If an adversary sees the realized policy before selecting k, the mixed guarantee disappears.

Exact rational line-intersection enumeration across all 15 contiguous uncertainty intervals, with an alternate eight-world cost oracle and endpoint lower-bound proof, confirms these results. No scientific novelty is asserted for minimax regret itself.

## Scope
Randomized selection is an analytical comparator, not a proposal to randomize actual admission, safety or rights. Any real check must satisfy nonnegotiable authorizations; direct/alternate evidence costs and joint validation frequencies require observation. Alternative readings include minimax cost, known prior expected utility and abstention; none is identified by marginal frequency alone. Falsifier: a counterexample to endpoint worst regret in the linear fixture or independent oracle disagreement. Possible offline audit: record uncertainty separately from target admissibility; no implementation change or dispatch.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Mastin, Jaillet and Chin (2014), Randomized Minmax Regret: distinct adversary information assumptions.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-150-CODE.py` and `python3 MMM-MAIN-150-TEST.py`. Companion artifacts: [MMM-MAIN-150-CODE.py](MMM-MAIN-150-CODE.py), [MMM-MAIN-150-TEST.py](MMM-MAIN-150-TEST.py), [MMM-MAIN-150-RESULTS.json](MMM-MAIN-150-RESULTS.json), [MMM-MAIN-150-TESTS.txt](MMM-MAIN-150-TESTS.txt).
