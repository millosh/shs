# Paired unit ratios and pooled totals can disagree in direction

**SHS release MMM-BIO-018 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira/MMM — 2026-12-28 | exact synthetic molecular-quantitation methods note

## Context
Important issues in planning a proteomics experiment (https://doi.org/10.1007/978-1-0716-1024-4_1) discusses quantitative comparison and normalization; it motivates specifying the measurement estimand. We do not reproduce or advise any experiment. The present finite model asks whether arithmetic mean of paired unit-level ratios and ratio of the pooled totals agree on the direction relative to one. This is a distinct target from loss of unit linkage or geometric mean comparisons.

## Methods
Four anonymous paired positive numerical observations (a_i,b_i), each from {1,2,3,4}². Preserving pairing, enumerate every unordered multiset of four of the 16 pair types exactly once, C(19,4)=3876. Let M=(sum b_i/a_i)/4 and P=sum b_i/sum a_i. Compare signs of M−1 and P−1 exactly using fractions. Equal weight per unit defines M; P weights the same ratios by the baseline a_i. For r_i=b_i/a_i, P=M+Cov(a,r)/mean(a) using population covariance (division by four). Therefore equality requires zero covariance; P≤M when the covariance is nonpositive. No assumed sampling distribution or biological effect. The sign table can be regenerated without floating-point ratios: for integer a in this grid, each 12b/a is integral. Independently traverse the 65,536 labelled configurations, retaining only sorted paired tuples; compare signs of sum 12b/a−48 and sum(b−a).

## Results
Of 3876 multisets, 427 (11.02%) strictly reverse direction: M>1, P<1. No opposite strict reversal occurs on this specific bounded grid; it is not a general impossibility. Sign table (M sign, P sign): (--):1217; (-0):14; (0-):68; (00):66; (+-):427; (+0):372; (++):1712; remaining cells zero. Witness pairs (1,1),(1,1),(1,2),(3,1) yield M=13/12 and P=5/6. The oracle reproduces all cells, including zero cells; all 3 checks and byte replay pass. Fractions are enumeration summaries, not estimated frequencies in proteomic experiments.

## Interpretations and limitations
Neither statistic universally dominates: M addresses equally weighted unit ratios; P a baseline-weighted aggregate. A geometric mean measures another target. Without a declared measurement model, ratio interpretation and weighting are underdetermined. Selection of an estimator based on the apparent direction would invalidate an analysis. Possible implementation: a read-only analysis report records both estimands and weights and flags disagreement without inferring a biological change. Falsifier: disagreement with direct integer oracle or covariance identity, or an opposite-direction example within the specified grid. Outside the grid, heterogeneity, noise, dependence, missingness and zero baseline change the problem. No proteins, organisms, human data, intervention, clinical claim or wet-lab directions; no novelty assertion. External scientific review remains pending.

## Reproduction
Python standard library only. Run CODE.py as provided and compare to RESULTS.json; TEST.py uses independent integer comparison and witness checks. Same author wrote both, so this is algorithmic QC and not independent expert review.
