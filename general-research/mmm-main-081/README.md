# Observed consequences and unobserved alternatives: an exact finite counterfactual score audit

**SHS release MMM-MAIN-081 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Conceptual computational note, 2026-12-29.** Anonymous ordinal score model.

## Scientific background
N. Tinbergen, “On aims and methods of ethology” (1963), *Zeitschrift für Tierpsychologie* 20:410–433, [public article](https://www.esf.edu/biology/faculty/documents/Tinbergen1963onethology.pdf), distinguishes different kinds of biological explanatory questions, including effects of behavior and comparisons of alternatives. Observed consequences are informative, but do not alone determine the consequences of unobserved alternatives. Our new finite illustration addresses that abstraction, not a reconstruction of the article, a claim about adaptation, or a general optimality theory.

## Methods
Three symbolic contexts have observed action scores 0, 1 and 2 respectively. Two other actions per context have unknown scores independently allowed to take 0, 1 or 2; this defines a finite set of possible tables, not a probability law about the world. For context i, define regret relative to the best of the three options as max(0, s1−i, s2−i). For each table record number of contexts with a strictly better alternative and sum of regrets (all contexts equally weighted for the illustrative statistic). Enumerate 3^6 tables; independently calculate the count of each alternative maximum m as (m+1)^2−m^2 and convolve the resulting per-context count polynomials.

## Results
All 729 tables agree with the observed scores. Exactly 36 have no strictly better alternative in any context. The remaining 693 allow a strictly better alternative in one or two contexts. Total regret ranges from 0 to 3; the counts by (number of improvable contexts, regret) are (0,0):36, (1,1):153, (1,2):180, (2,2):135 and (2,3):225. These are combinatorial counts, not probabilities of optimality. An observed action with score 2 cannot be strictly improved under the imposed score ceiling; the other two contexts can.

## Interpretation and alternatives
Knowing an outcome, knowing the function of a trait, knowing causal mechanisms and knowing counterfactual alternatives are different questions. The chosen construction shows nonidentification of a local maximum even with observed consequences in every context. The numeric regret statistic additionally assumes equal score spacing and weighting, neither necessarily justified for real ordinal observations; the strict comparison alone needs only ordering. Other assumptions (known alternatives, restricted feasible sets or validated models) change the identified set. A potential implementation is an offline evidence checklist separating observed outcomes from claims about alternative decisions. It does not evaluate actual people, organisms, evolutionary fitness, clinical decisions, or infrastructure actions. Falsifier: independent count convolution or explicit witness construction contradicts the stated histogram.

## Reproducibility
Standard-library Python, complete finite enumeration and separate integer convolution oracle; same author, external review pending. No third-party/private data included. No scientific novelty claim.
