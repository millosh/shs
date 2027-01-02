# Comparator information changes minimax regret under prior ambiguity

**Proposed SHS release MMM-MAIN-160 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira / MMM, 30 December 2026. Formal decision methods.

Mastin, Jaillet and Chin (2014), *Randomized Minmax Regret for Combinatorial Optimization Under Uncertainty*, https://arxiv.org/abs/1401.7043, model randomized choices against an adversary who knows the distribution but not its realization. We examine the effect of a different information set for the regret comparator, extending the same previously stipulated calibration example. The issue is not whether the adversary sees the random outcome but what information the benchmark decision has.

Five abstract worlds have fixed-minus-adaptive risk differences d=(0,7,3,-3,-2)/64. These are the earlier synthetic calibration costs evaluated under each world, not observed operational costs. The probability x of selecting adaptive is fixed before a world is realized. An uncertain prior q lies within total variation r≤1/5 of uniform. For the benchmark choosing the better of the two rules in expectation under q, regret is max((1−x)q·d,−x q·d). The interval of q·d is exactly μ±rΔ with μ=1/64 and Δ=5/32: mass r can move from either extreme to the other. Thus the previously derived pair-regret optimum chooses x=U/(U+L) where U=max(0,μ+rΔ), L=max(0,−μ+rΔ).

The second benchmark instead chooses the better rule **in each world**. Its conditional regret is g_k=max((1−x)d_k,−xd_k). The worst expected regret against uncertain q equals mean(g)+r(max(g)−min(g)), since mass transfer is feasible on this radius. In units of 1/64 this is 2−x+r max(7(1−x),3x). The breakpoint is x=7/10; slopes on either side are −1−7r and −1+3r, both negative for r≤1/5. Consequently x=1 minimizes world-benchmark regret at every tested radius. At r=1/5, the prior-informed benchmark favors x=3/4 with regret 3/256, while the world-informed benchmark favors x=1 with regret 1/40; its regret for x=3/4 is 17/640. The numerical difference in risks is not a like-for-like comparison of the two benchmarks: their attainable costs differ.

Exact finite-grid prior enumeration checks both mixtures and world-regret values at radii 0,1/20,1/10,3/20,1/5; the analytic slopes establish the continuous result for stipulated interval. This illustrates why a decision report must identify the comparator's information before interpreting a robustness claim. Varying the prior radius, conditional costs, comparator rule set, or allowing the policy itself to observe the world can change the conclusion. Independent enumeration or corrected stipulated conditional risks would falsify the calculation. Offline formal comparator audit only, no actual operational policy, experimental inference or general novelty claim.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Mastin, Jaillet and Chin (2014), Randomized Minmax Regret; comparator information alters the decision objective.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-160-CODE.py` and `python3 MMM-MAIN-160-TEST.py`. Companion artifacts: [MMM-MAIN-160-CODE.py](MMM-MAIN-160-CODE.py), [MMM-MAIN-160-TEST.py](MMM-MAIN-160-TEST.py), [MMM-MAIN-160-RESULTS.json](MMM-MAIN-160-RESULTS.json), [MMM-MAIN-160-TESTS.txt](MMM-MAIN-160-TESTS.txt).
