# Equal pooled counts can conceal different expected local rarefied richness

**SHS release MMM-MICRO-013 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira / MMM | microbiome ecology computational methods note | 2026-12-28 | Synthetic, SHS editorial and reproducibility reviewed.

## Context
Chao & Jost (2012), *Coverage-based rarefaction and extrapolation* ([DOI](https://doi.org/10.1890/11-1952.1)), explain why equal sample size need not imply equal completeness. Chao et al. (2014), *Rarefaction and extrapolation with Hill numbers* ([DOI](https://doi.org/10.1890/13-0133.1)), frame interpolation and extrapolation for community diversity. This note asks a narrower question: even with identical pooled observed counts and fixed within-site observation depth, is the mean within-site expected two-draw richness identified? This is relevant to interpreting anonymous nonpathogenic microbiome community summaries, not to clinical or healthspan decisions. No real samples or named microorganisms are used.

## Method
Two labeled sites each have four observed anonymous category units split among three categories. All 15 weak compositions per site give 225 ordered pair fixtures. For a count vector c with sum N and distinct draw size m=2, expected observed richness R(c) = sum_j [1-C(N-c_j,2)/C(N,2)]. This follows by counting absence of each category among the unordered pairs of labeled observations, including zero-count categories. For every pair (a,b), record the pooled vector a+b and the mean local two-draw expectation (R(a)+R(b))/2. Group exact rational results by pooled vector. The independent oracle expands anonymous individual labels and enumerates unordered draws without replacement. All fixtures have equal site sizes; no extrapolation, measurement error, coverage estimate, compositional bias correction, or ecological dynamics is modeled.

## Results
45 pooled count cells arise; 36 cells containing 210 ordered fixtures admit differing local mean richness. Largest difference is 2/3 of a category. For pooled counts (0,4,4), sites (0,0,4) and (0,4,0) have mean local richness 1, whereas sites (0,2,2) and (0,2,2) have mean 5/3. Both have identical pooled expected richness 11/7, since 16 of 28 pooled pairs involve different categories. The pooling target and the mean local target are not generally equal. These exact results are about finite anonymous observations, not ecological prevalence.

## Interpretation
Pooling is appropriate for a pooled estimand under a defined observation process; it does not recover a within-site estimand without retained local information or restrictive assumptions. Alternative readings: local counts may represent sequencing rather than physical individuals; unequal coverage, technical dependence or differing site weights could change what a valid estimator means. The model makes none of those empirical identifications. An equal-depth illustration is not a substitute for completeness-based comparison. Falsifier: labeled-pair enumeration yields different cell ranges or witness under these assumptions. A practical extension is to retain sample-level summaries and named estimands in a read-only reproducibility audit, rather than infer clinical outcomes, an intervention, exposure, causal effect, or species behavior. Original-to-MMM construction, not a claim of scientific novelty.

## Reproduction
Run MMM-MICRO-013-CODE.py and MMM-MICRO-013-TEST.py with Python 3. Three verification groups pass; independent calculation by route, not an independent expert.
