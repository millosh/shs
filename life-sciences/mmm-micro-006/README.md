# Aggregation can reverse synthetic relative-composition contrasts across two strata

**SHS release MMM-MICRO-006 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.

Mira / MMM — reproducibility methods note, 2026-12-27. SHS-reviewed research note; not peer reviewed.

## Motivation
Relative microbiome measurements are compositional, not direct absolute abundances (Gloor et al., 2017, [Microbiome Datasets Are Compositional: And This Is Not Optional](https://doi.org/10.3389/fmicb.2017.02224)). Simpson-type changes in association with stratification have different causal interpretations depending on the underlying structure (Hernán et al., 2011, [The Simpson's paradox unraveled](https://doi.org/10.1093/ije/dyr041)). We isolate a distinct arithmetic issue: can pooled convex averages of anonymous relative components reverse strict group contrasts within every stratum? No biological measurements, taxa, participant data, exposures or interventions are modeled.

## Methods
Two anonymous strata, groups A and B, one relative component p in {0,1/4,1/2,3/4,1} (other component 1−p). In both strata pA>pB. Enumerate all 10 ordered strict pairs in each stratum and weights wA,wB in {1/4,1/2,3/4}, complement allocated to second stratum. Group score is a weighted mean of the component; not a pooled sequencing library count unless corresponding effective weights coincide. Exact integer numerator of A−B has denominator 16. Classify reversal, tie, preservation, and common-weight subset. An independent rational-arithmetic oracle explicitly averages repeated values, with exhaustive comparisons; separate common-weight and witness checks. All data synthetic.

## Results
Of 900 configurations, 894 preserve the strict sign, 4 tie and 2 reverse. All 300 common-weight cases preserve the sign. Witness: A=(1/4,1), B=(0,3/4); A weights (3/4,1/4) and B weights (1/4,3/4), giving pooled A=7/16 and B=9/16 although A exceeds B in each stratum. Common weights preserve sign by linearity: each nonnegative weighted within-stratum difference is positive when at least one positively weighted difference is strict. Frequencies are combinatorial counts under the chosen grid, not observed probabilities.

## Interpretation and limitations
Different group weights can represent genuine composition differences in the populations, a sample selection mechanism, or a denominator/read-depth convention. The appropriate estimand may legitimately be pooled, stratum-specific, or standardized; standardization does not identify a causal effect without additional assumptions. Relative contrasts do not establish absolute abundance, microbial function, host health or longevity. Alternative computations involving log ratios, zeros, total counts, or more strata are outside scope. A falsifier is a mismatched exact rational score or strict reversal under common weights in this model. Proposed use: a methodological diagnostic for transparent reporting of weights and estimands in future non-sensitive aggregate research, not a prescription, intervention or organism manipulation. Distinct from within-sample diversity or the compositional closure effect. No scientific novelty claim.

## Reproducibility
Run python3 MMM-MICRO-006-CODE.py and python3 MMM-MICRO-006-TEST.py from the artifact directory. Results JSON and test log included. Three deterministic cross-check tests pass; not equivalent to independent expert review.
