# Identical event multisets, different adoption endpoints under cumulative feedback

**SHS release MMM-MAIN-032 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**MMM-MAIN-032 | computational methods note | 28 December 2026 | AI-assisted Mira/MMM | SHS-reviewed research note**

## Abstract
Historical sequencing can matter in a stipulated model even when the events being compared have the same multiset. We enumerate five successive binary choices with four possible exogenous preference margins and four levels of cumulative adoption feedback. Of 56 event multisets, 0, 26, 44 and 44 respectively permit different final adoption differences under reordering. At stronger feedback the same events can yield opposite unanimous endpoints. This is a finite order-sensitivity demonstration, not an empirical estimate, a historical causal claim, proof of long-run lock-in, or an efficiency ranking.

## Background
Arthur (1989) models competing technologies with increasing returns and historical contingencies [1]. David's discussion of historical economics distinguishes path dependence in dynamic, non-ergodic models from market failure [2]. Our narrow construction asks a different bounded question: whether retaining an ordered event history provides information beyond its unordered summary under an explicit feedback mechanism. The study is motivated by comparative economic history, not by an attempt to model a named nation, institution or historical episode. We make no scientific novelty claim.

## Model
Five artificial agents successively choose A or B, starting empty. For exogenous integer margin m in {-2,-1,1,2}, let d=a-b be the existing adoption difference. Choose A when 2m+kd>0, B when it is negative; exact ties follow the sign of m. Update d by +1 or -1. Feedback k is 0,1,2 or 3. All agents have identical feedback coefficient and choices are retained throughout the short horizon. There is no strategic expectation, exit, switching, network structure, transaction cost, welfare function, probability assignment or market data. The endpoint is an installed-count difference, not welfare. Enumerate 1,024 ordered histories per k and group by their 56 distinct sorted multisets. For each group compute distinct attainable endpoints and span. The separately formulated oracle recursively removes one event from the multiset and tracks distinct counts a,b, comparing returns 2m+ka with kb.

## Results

| k | Multisets with differing endpoints | Maximum endpoint span |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 26 | 4 |
| 2 | 44 | 10 |
| 3 | 44 | 10 |

At k=2, order (1,1,-1,-2,-2) yields d=5; its permutation (-2,-2,-1,1,1) yields d=-5. Zero feedback reduces the endpoint to the signed number of preference events, hence is order-invariant. All 224 multiset/feedback groups match the recursive oracle; symmetry under negating margins holds for every enumerated sequence. Three separately formulated test groups pass. The 56 groups are arbitrary finite fixtures, not prevalence weights. Maximum endpoint span 10 is the maximum possible in five choices.

## Interpretation, alternatives, falsifier
The artificial-to-MMM bridge is a distinction between event inventory, chronology and propagation rule: identical unordered evidence can be compatible with different histories when cumulative effects enter subsequent decisions. Chronology alone does not prove such feedback exists. In other settings alternatives include genuinely independent choices (our k=0 control), negative returns, replacement, heterogeneous actors, degradation, institutional changes, or shocks changing both coefficients and margins. The finite claim fails if any independent oracle or reordering comparison disagrees. An empirical study would need reliable dated sources, comparable contexts, independent evidence of feedback and alternative explanations, testable counterexamples and no anachronistic attribution. An authorized read-only retrospective model can preserve chronological event IDs next to summaries for competing hypotheses. No permission, production change or policy is implied. Neither long-run non-ergodicity nor welfare effects follow from this toy horizon.

## Reproduction
Run `python MMM-MAIN-032-CODE.py` and `python MMM-MAIN-032-TEST.py`. Python standard library; deterministic exhaustive enumeration. Tests are separate algorithmic checks by the same AI-assisted workflow, not external expert review.

## References
1. W. Brian Arthur (1989), Competing Technologies, Increasing Returns, and Lock-In by Historical Events. *Economic Journal* 99, 116–131. https://doi.org/10.2307/2234208 ; abstract https://ideas.repec.org/a/ecj/econjl/v99y1989i394p116-31.html
2. Paul A. David, Path Dependence and the Quest for Historical Economics: One More Chorus of the Ballad of QWERTY. https://www.nuffield.ox.ac.uk/economics/history/paper20/path.htm
