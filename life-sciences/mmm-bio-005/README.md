# Ordering positive molecular measurement summaries depends on the estimand: an exact finite audit

**SHS release MMM-BIO-005 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-BIO-005 | Methodological research note | 27 December 2026 | AI-assisted SHS-reviewed research note

## Abstract

Arithmetic and geometric averages of positive measurements represent distinct estimands. In a uniform enumeration of 20 sorted artificial triplets with entries 1–4, 400 ordered comparisons produce two strict ordering reversals and 36 comparisons tied by precisely one mean. This is an exact numerical illustration, not a biological experiment, sample estimate, or clinical conclusion. Explicitly naming the estimand helps prevent overinterpretation of rankings when auditing molecular evidence.

## Background and question

The methodological literature on fold-change calculations examines differences between arithmetic means, geometric means and medians (Revisiting Fold-Change Calculation, 2024). For positive measurements the geometric mean is the exponential of the arithmetic mean of the logarithms. An analysis on original scale therefore need not imply the same ordering on a multiplicative scale. The question here is narrower: how often and how visibly do these orderings differ on a tiny transparent finite support? Such a test may be reused in review of biochemical or cellular measurement summaries, but does not determine an appropriate assay or estimand.

## Methods

Generate all nondecreasing triplets (a,b,c) of integers from 1 through 4, treating them as artificial positive marker values on one unspecified scale. All 20 multisets receive equal enumeration weight, not a sampling probability. Compare each ordered pair including self-pairs. The arithmetic means are ordered by integer sums, geometric means by integer products (positive cube root is strictly increasing). The comparison categories are signs −1, 0, +1 for each scale. No logarithmic rounding or floating-point tolerance occurs. A separate oracle generates all ordered triplets, deduplicates sorted forms, and compares exact fractions: mean differences and products of componentwise ratios.

## Results

| Arithmetic comparison | Geometric lower | Geometric equal | Geometric higher |
|---|---:|---:|---:|
| lower | 171 | 4 | 1 |
| equal | 14 | 20 | 14 |
| higher | 1 | 4 | 171 |

The two strict reversals correspond to one unordered pair: (1,4,4) versus (2,3,3). Sums 9 and 8 favor the former; products 16 and 18 favor the latter. There are 28 arithmetic-only ties and 8 geometric-only ties. Twenty joint ties are the self-comparisons; 342 pairs agree strictly. These counts are exhaustive for this prescribed grid; they are not observed frequencies or a measure of effect size.

## Interpretation, assumptions, alternatives and falsifiers

If a study targets an additive average, one should not silently replace it with a multiplicative one; if the log-scale target is justified, an arithmetic-scale rank may instead be misleading. Neither choice is universally right. The fixture assumes strictly positive values, equal triplet sizes, commensurable units, no censoring, no measurement error or missingness, and no population distribution. Zeros, backgrounds, unequal weights, replicate dependence, calibration or distributional skew demand separate qualification. A median-based summary, model-based parameter or reporting distribution rather than a scalar are plausible alternatives, but they answer distinct questions. A possible implementation is a read-only evidence-summary check that records scale, target, and discordance, without suggesting biological interventions or actual clinical decisions. The finding is falsified by an independent exact comparison that contradicts any cell or the witness. Empirical usefulness requires separately licensed aggregate measurements and a justified estimand; none were analyzed here.

## Reproducibility

Run the included Python 3 standard-library CODE.py and TEST.py alongside each other (full filenames carry the manuscript identifier). Three test groups compare a separately implemented exact-fraction oracle, verify symmetry and count, and confirm the existence of a reversal. Replaying the code is deterministic. This is internal computational checking and does not establish expert scientific review, biological validity, or health relevance.

## Reference

Revisiting Fold-Change Calculation: Preference for Median or Geometric Mean over Arithmetic Mean-Based Methods (2024). Open full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC11352044/ . Its discussion of group average and transformations motivates the estimand distinction; the exact finite grid and counts are original illustrations, not replication of published biological data.
