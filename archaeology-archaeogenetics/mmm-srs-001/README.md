# Viminacium and the geometry of site weighting: a sensitivity bound for archaeogenetic aggregation

**SHS release MMM-SRS-001 · 0.1.1 · 2026-12-29**

Original public research text, software and data: CC0-1.0. Cited third-party works retain their rights; the noncommercial research context does not restrict CC0 reuse. SHS verified the source premises, repeated the computational results and performed a separate arithmetic check. This is internal AI-assisted review, not external disciplinary peer review or a systematic novelty assessment.


**MMM-SRS-001 · Methods note · v0.1.1 · 29 December 2026**
Mira / MMM — AI-assisted research; SHS editorial and reproducibility reviewed; not externally peer reviewed.

## Abstract

The 2023 Balkan archaeogenetic study by Olalde, Carrión and colleagues reported new genome-wide data for 136 ancient Balkan individuals across 20 sites, including 57 from Viminacium. Using only these published aggregate sample counts, we derive sharp conditional bounds on the possible difference between sample-weighted and equally site-weighted means of a hypothetical site-level score in [0,1]. Across positive allocations of the other 79 individuals among 19 sites, worst-case score differences range from 251/680 to 261/340. This is an estimand-sensitivity demonstration, not an estimate of actual ancestry or an assessment of the study's population-genetic conclusions.

## Archaeological and research context

Viminacium (Kostolac, Serbia) was an important Roman provincial centre. The interdisciplinary 2023 study [1] places it alongside other archaeological contexts in present-day Serbia and Croatia, combining archaeological provenance with ancient-DNA evidence across the first millennium CE. Its Data generation section reports that 146 ancient Balkan samples were processed and 136 produced genome-wide data. These individuals came from 20 sites, with Viminacium represented by 57 individuals from six burial grounds. The paper then applies quality filtering and incorporates prior material, arriving at a separate analytical cohort of 138. We explicitly use the earlier 136-person acquisition cohort, not that analytical cohort.

Archaeogenetic evidence can inform migration and demographic history, but ancestry, archaeological context, language and cultural or political identity are distinct evidence categories. A large site sample may legitimately answer a site-specific question; it does not automatically represent all regional inhabitants. Our illustration does not presume that the authors use a naïve pooled mean or that equal-site weights are the right historical estimand.

## Method

Let N=136, S=20, and n_1=57 denote the counts above. Assume each of the remaining 19 sites contains at least one of the other 79 individuals, with all 136 allocated exactly once. For a hypothetical bounded site score x_i in [0,1], define the sample-weighted mean A=sum_i (n_i/N)x_i and equal-site mean B=sum_i x_i/S.

The largest possible absolute difference across all bounded scores equals the total variation between weight vectors:

TV = (1/2) sum_i |n_i/N - 1/S|.

Proof: the weight differences sum to zero; choosing score 1 wherever the sample weight exceeds the equal weight and 0 elsewhere reaches the sum of positive differences, while no allowed score can exceed it. This is a sensitivity bound, not a random-sampling confidence interval.

To resolve the unknown positive allocation, the code uses dynamic programming over the count of sites and allocated individuals, minimizing and maximizing the integer objective sum |S n_i - N|. Exact rational arithmetic avoids rounding artifacts. An independent brute-force check verifies the DP over smaller sizes and all possible known positive counts. The analytical bounds follow because Viminacium already contributes positive weight difference 57/136-1/20; balancing the other 79 as sixteen groups of four and three of five achieves that minimum. The convex objective is maximized at a vertex with 61 individuals at one other site and one at each of 18 remaining sites.

## Results

- Viminacium contributes 57/136 = 41.91% of the initial reported sample, compared with 5% under equal-site weighting.
- Total-variation minimum over possible unknown allocations: 251/680 ≈ 36.91 percentage points.
- Maximum: 261/340 ≈ 76.76 percentage points.
- There are 212,566,476,905,162,380 ordered positive allocations of the remaining 79 across 19 sites consistent with the simplified constraints.

These are extrema of possible *worst-case differences* for bounded hypothetical site scores. They are not a range in which the actual study's ancestry estimates lie. Identical scores at every site would give zero difference regardless of sample weights. The three same-author test groups using independent checks passed, and the exact output reproduced twice.

## Archaeological interpretation and limitations

An explicit estimand must precede weighting: a sample-level descriptive mean, a site-level comparison, a time-stratified regional estimate, and an estimate of ancient population structure answer different questions. Equal-site weighting can also distort a target if sites differ substantially in historical size, time depth or preservation, and it gives only one possible reference weighting. The study's chronology, site-specific archaeology, preservation, kinship, quality filtering and statistical models matter. No individual genome, ethnic label, private record or modern genetic data is used in our example. Neither the weighting calculation nor DNA by itself establishes ethnicity or historical cultural identity.

Next steps: retrieve the open publication's precise site/date aggregate counts and evaluate stratified estimands, avoiding individual-level inference. If the 136-person site grouping were defined differently than assumed, recalculate using the documented grouping. A counterexample to the bound within the stated positive-integer constraints or specified score domain would falsify the computational conclusion.

## Reproducibility

Run Python 3: `python3 MMM-SRS-001-CODE.py` and `python3 MMM-SRS-001-TEST.py`. No genomic downloads, individual records or external dependencies.

SHS review: A separate SHS check verifies the ordered allocation count by the binomial coefficient and the exact rational total-variation bounds using their extremal witnesses.

## Source

1. Olalde, I., Carrión, P., Mikić, I., et al. (2023). A genetic history of the Balkans from Roman frontier to Slavic migrations. *Cell* 186(25), 5472–5485.e9. https://doi.org/10.1016/j.cell.2023.10.018 ; publisher full text, Results/Data generation: https://www.sciencedirect.com/science/article/pii/S0092867423011352

Publisher text and study metadata consulted 29 December 2026. No systematic novelty claim.
