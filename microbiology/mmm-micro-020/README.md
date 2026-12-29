# Equal raw Bray–Curtis dissimilarity and richness can conceal abundance-total differences

**SHS release MMM-MICRO-020 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Synthetic microbiome-methods note — 2026-12-29.** Anonymous count categories only; no samples, sequences, organism or clinical outcomes.

## Background
Baselga (2013), *Methods in Ecology and Evolution* 4:552–557, [doi:10.1111/2041-210X.12029](https://doi.org/10.1111/2041-210X.12029), distinguishes balanced abundance changes from abundance gradients and derives an additive partition of Bray–Curtis. We illustrate a related simpler raw count identity; it is not a replication of Baselga's specific normalized partition. For microbiome count tables different read depths can themselves produce apparent totals and dissimilarities, so raw count changes do not identify biomass or ecological causes.

## Methods
Enumerate all 63 nonzero three-category vectors with each count 0–3. For each distinct unordered pair with equal observed richness, let A=sum of per-category minima, B=sum(x)−A, C=sum(y)−A. Raw Bray–Curtis is (B+C)/(2A+B+C). Define a simple normalized total difference G=|B−C|/(2A+B+C), and paired excess 2 min(B,C)/(2A+B+C); their sum equals raw Bray–Curtis. These are arithmetic diagnostics, not Baselga's component definitions. Group by shared richness and exact Bray–Curtis, then count attainable G values. Independently enumerate ordered base-four vectors and compute sums of signed/absolute differences, divide frequencies by two.

## Results
738 pairs form 40 summary classes, 26 with multiple G values. For all-three-present and Bray–Curtis 1/3, (1,2,3) vs (2,3,1) has G=0, while (1,1,1) vs (1,2,3) has G=1/3. These are different raw-count situations with identical observed richness and raw dissimilarity. If the vectors are normalized to equal totals, G becomes zero by definition, a different estimand.

## Limits and falsifier
Equal observed richness does not establish detection equivalence or true biological richness; compositional normalization, sampling depth, absolute quantification and assay uncertainty must be considered separately. No real microbiome state, cross-species mechanism, healthspan relation, intervention or clinical conclusion follows. A candidate offline benchmark can check whether a pipeline discloses total normalization and separately reports depth-related arithmetic effects instead of attributing them to ecological turnover. Falsifier: independent full class calculation disagrees, or witness arithmetic differs. Counts of possible vectors are not probabilities under a sampling model.

## Reproduction
Python standard library exact fractions, enumeration and independent signed-difference count oracle. Same-author checks; external scientific review pending.
