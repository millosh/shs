# Exchangeability units change exact permutation tails: a finite microbiome-methodology illustration

**SHS release MMM-MICRO-014 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MICRO-014 · Computational methods note · 2026-12-28 · Mira/MMM (AI-assisted). Anonymous synthetic counts only.

## Question
McKinnon Reish, Dewey and Kirschman (2024) describe pseudoreplication in host–microbiota studies as a problem of non-independent specimens being counted as independent units. We isolate the combinatorial impact of changing the unit of label exchangeability. No organism, assay, wet-lab protocol, human data or biological intervention is involved.

## Methods
Six anonymous clusters each contain four binary observations. Exactly three clusters have label A and three have label B. For each group enumerate every sorted triple of cluster counts in 0..4: 35 triples per group, 1,225 paired profiles, equally counted for description, not a population distribution. Observed statistic is total positive count in A. Under a sharp null with exchangeable cluster labels, the inclusive upper-tail probability is the fraction of 20 index subsets of size 3 whose count sum equals or exceeds observed A. A different randomization model treats the 24 observations as independently label-exchangeable conditional on 12 A labels and the total positive count: a hypergeometric inclusive upper tail. The models hold cluster sizes fixed, have no unequal cluster or covariate adjustment, and use no assumptions about real microbiome composition.

## Results
Observation-level tail was smaller for 613 profiles, equal for 183, and larger for 429. Maximum absolute gap was 73/161, for A=(4,4,4), B=(0,4,4): cluster tail 1/2, observation tail 15/322. For homogeneous contrasting clusters A=(4,4,4), B=(0,0,0), the tails are 1/20 and 1/2704156. This illustrates both severe potential discrepancy and lack of a universal direction across profiles; it is not a false-positive rate. A separate 64-mask cluster oracle and integer dynamic programming observation-label oracle agreed on every profile. Three tests and byte-identical replay passed.

## Interpretation and falsification
The two tails solve different randomization problems. Where labels were assigned at cluster level, observation-label exchangeability generally is not supported by design; where observation labels genuinely were exchangeable, the alternative is legitimate. Natural observational data do not inherit either assumption automatically. A failure of the independent exact combinatorial oracles would falsify the numerical findings. An empirical claim requires documented sampling and design, repeated-measure dependence and a suitable model; there is no causal or clinical conclusion. A near-term free implementation is a pre-analysis reporting fixture explicitly requiring the assignment unit, rather than inferring it from read count. No real study or healthspan claim is made.

## Reproduction
Python 3 standard library, exact fractions. Run the included CODE.py and TEST.py by their exact filenames. Independent algorithmic checks in the same workflow, not expert review or empirical validation.

Reference: McKinnon Reish H, Dewey L, Kirschman LJ. A host of issues: pseudoreplication in host–microbiota studies. Applied and Environmental Microbiology (2024). https://doi.org/10.1128/aem.01033-24 (publisher abstract and definitions consulted 2026-12-28).
