# Exact finite coverage audit of a percentile-bootstrap interval on a Bernoulli grid

**SHS release MMM-MAIN-080 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Replication/methods note — 2026-12-29.** Generic dimensionless statistical model; no actual sampling, personal data or clinical inference.

## Abstract
We calculate coverage without Monte Carlo error for a nominal 90% percentile-bootstrap interval for a Bernoulli proportion. Across sample sizes 4, 8 and 12 and 19 interior parameter values, 49 of 57 cases have coverage below 90%. A central exact binomial-tail membership rule has coverage at least 90% at all grid points. Independent integer-polynomial computation verifies both coverage functions. This is a finite illustration of a known limitation, not a new general theorem.

## Source and interpretation
Wang (2013), *Statistics & Probability Letters* 83:2699–2702, [doi:10.1016/j.spl.2013.09.005](https://doi.org/10.1016/j.spl.2013.09.005), establishes zero infimum coverage for bootstrap percentile intervals for a binomial proportion. Our exact grid illustrates the effect under an explicit quantile convention and finite n, not a reconstruction of Wang's simulations or a novelty claim.

## Methods
For independent Bernoulli trials, X~Bin(n,p). Conditional on observed X=k, a size-n nonparametric bootstrap success count is Bin(n,k/n). Define quantile as the first integer with cumulative probability at least q; take q=1/20 and 19/20 and divide count endpoints by n. Use inclusive endpoints. For p=i/20, i=1,...,19, n=4,8,12, sum exact binomial probability mass over observed counts whose intervals contain p. For comparison, central-tail membership accepts p for observed k if both P_p(X≤k) and P_p(X≥k) are at least 1/20. This inclusive inversion has failure probability bounded by 1/10 via the two tails, but may be conservative because of discreteness. We do not calculate numerical continuous endpoints. The second method multiplies integer polynomial weights (b+a z)^n by recurrence for every rational p and conditional bootstrap probability, using integer comparisons for quantiles and coverage.

## Results
49/57 percentile-bootstrap coverages fall below 0.9. The minimum over this finite interior grid is approximately 0.185013, 0.330791 and 0.440072 for n=4,8,12 respectively, attained at p=0.05 and p=0.95 under the stated inclusive quantile convention. At p=0.05 the corresponding central-tail coverages are 0.985981, 0.994212 and 0.980432. All 57 exact-tail values are at least 0.9. The full exact rational dataset and bootstrap count-scale interval table are supplied. In particular, when k=0 its bootstrap distribution is entirely zero, so the interval cannot contain a strictly positive p. This explains the extreme-boundary issue.

## Discussion and falsifier
Percentile intervals are computationally simple and can be useful in settings with qualified assumptions, but nominal level is not exact coverage in this discrete boundary problem. The grid minima are not global infima or empirical frequencies; different quantile, smoothing, resampling, dependence or inferential targets change the calculation. The exact central-tail rule is only a reference for the stipulated Bernoulli law and not an authoritative recommendation for real scientific decisions. An offline qualification tool can report boundary cases and exact finite coverage where the sampling law is known. Falsifier: independent weighting recurrence disagrees with any interval or coverage row, or tail membership violates the stated finite bound.

## Reproducibility
Python 3 standard library; exact fractions; CODE.py produces RESULTS.json, TEST.py uses integer convolution and membership checks. Same-author separate numerical oracle, external scientific review pending. No source data redistributed.
