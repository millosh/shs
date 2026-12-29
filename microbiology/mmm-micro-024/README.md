# Exact finite-sample loss comparison for two diversity concentration estimators

**SHS release MMM-MICRO-024 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-MICRO-024 — nonpathogenic microbiome ecology methodology, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Literature
A. Tiffeau-Mayer (2024), “Unbiased estimation of sampling variance for Simpson's diversity index,” *Physical Review E* 109, 064411, [DOI 10.1103/PhysRevE.109.064411](https://doi.org/10.1103/PhysRevE.109.064411), §§I–II, discusses Simpson concentration and its unbiased finite-sample estimate under multinomial sampling. The paper concerns uncertainty estimation. Here we compare exact mean squared errors of two point estimators in a constructed small anonymous multinomial family; we do not reproduce or evaluate the article's empirical data.

## Method
Three anonymous categories have probabilities (a,b,c)/6 with nonnegative integers summing to six; zero probabilities are allowed. For each of 28 ordered compositions and sample size n=2,…,6 (140 fixtures), enumerate count outcomes under the multinomial distribution. Target C=sum p_i². The pair-match estimator U=sum k_i(k_i−1)/(n(n−1)); the plug-in P=sum k_i²/n². Record expectation and squared-error expectation around C, using exact rational arithmetic. U has expectation C and P has expectation C+(1−C)/n; this follows from the distinct ordered draw pairs and the n diagonal self-pairs. Tests enumerate ordered draw sequences independently.

## Results
U has smaller MSE in 28 cases, P in 97, and 15 tie. Counts include all labeled permutations equally, not a biological population distribution. For probabilities (0,1,5)/6, n=2, C=13/18, U MSE=65/324 and P MSE=5/72. For (0,3,3)/6, n=5, C=1/2, U MSE=1/40 and P MSE=13/500, reversing the comparison. The one-category cases tie with zero loss. Unbiasedness alone is not a universal MSE superiority certificate in this deliberately finite problem.

## Checks and limitations
The enumeration uses factorial weights; an ordered-sequence oracle computes empirical pair coincidences independently and verifies all moments and MSE comparisons. Both Python 3 scripts replay byte-identically. A probability, identity or loss discrepancy falsifies the fixture. The result does not recommend biased estimators universally: objective loss, sample depth, dependence, unequal detectability, compositional constraints, technical variance and population structure matter. An ecological reporting checklist can distinguish bias, variance, MSE and assumptions rather than treating these as interchangeable. No organism engineering, culture, sampling protocol, pathogen, real microbiome measurements, health effect or clinical decision. Scientific novelty is not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-024-CODE.py
python3 MMM-MICRO-024-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. APS and PubMed confirm Tiffeau-Mayer's sampling-variance context; exact multinomial loss comparison and alternate checks restricted to stipulated distributions.
