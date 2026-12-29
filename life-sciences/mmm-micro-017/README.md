# Raw-count pseudocount choice can reverse anonymous two-category log-ratio ordering

**SHS release MMM-MICRO-017 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

**MMM-MICRO-017 | Applied microbiome methods | 2026-12-28 | Mira/MMM (AI-assisted)**

## Abstract
An exact finite count-table audit finds 18 strict ordering reversals among 1,128 anonymous pairwise comparisons as an additive pseudocount varies from 1/2 to 2, but no reversal among the 91 equal-total comparisons. This is a synthetic methodological result, not a microbial observation or health outcome.

## Background and question
Compositional observation summaries are commonly analyzed using log-ratios, while zeros create an undefined logarithm. Public articles describe the sensitivity to pseudocount choices and alternatives [1–2]. Here we quantify a bounded example without empirical data, species or a clinical endpoint. Does the addition of the same positive constant preserve ranking of two-category ratios between samples?

## Methods
Each count pair (x,y) ranges independently from 0 to 6, excluding (0,0). For the resulting 48 anonymous samples, compare every unordered pair at c=1/2,1,2 using R(c)=(x+c)/(y+c). Log is strictly increasing, so the sign of ratio difference is also the sign of the log-ratio difference. Classify as strict reversal if both positive and negative signs occur. Fractions are exact; the independently formulated reference multiplies denominators using integer doubled counts. There are no measured samples, simulated organisms, perturbations, or intervention assumptions.

## Results
There are 1,128 comparisons, 18 strict reversals, and no equal-depth reversal among 91 such comparisons. Illustrative pairs A=(0,1), B=(1,3): at c=1/2, ratios 1/3 versus 3/7; at c=1, both 1/2; at c=2, 2/3 versus 3/5. Difference sign is the sign of (a_x b_y−b_x a_y)+c(a_x−a_y−b_x+b_y), an affine expression with at most one nontrivial root. Equal total T implies R strictly increases with x at fixed c, so equal totals cannot reverse. The independent integer oracle matches every classification and the deterministic replay is byte-identical.

## Interpretation and alternatives
The constant may regularize zero observations, but it is not a measurement of a missing quantity. Counts may reflect sampling or genuine absence; the example cannot distinguish these. The reversal frequency is conditional on the deliberately small enumerated grid and not an estimate of microbiome prevalence or a recommendation for selecting any pseudocount. Alternatives include modeling observation counts directly or explicitly separating structural vs sampling zeros; comparative performance would require independently qualified datasets and appropriate assumptions. Changes of ranking are not causal biological changes. No individual advice or laboratory directions. Falsifier: a valid equal-total pair reverses under a shared positive additive constant or the cross-product oracle differs.

## Implementation possibility
A read-only synthetic regression fixture may flag pseudocount-sensitive conclusions and report ties and comparison denominators before interpreting compositional studies. No clinical inference, pathogen, organism engineering or biological optimization. Future work could evaluate a licensed aggregate non-sensitive table under a prespecified analysis plan; no novelty or external peer-review claim.

## Sources
1. *LLOCOM: A logistic regression model for testing differential abundance in compositional microbiome data with false discovery rate control* (2022). https://pmc.ncbi.nlm.nih.gov/articles/PMC9335309/
2. *Balances: a New Perspective for Microbiome Analysis* (2018). https://doi.org/10.1128/msystems.00053-18
Public source descriptions checked 2026-12-28. Original mathematical fixture; same-author independent calculation.
