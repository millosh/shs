# Missing bounded marker values can leave group-mean direction unidentified

**SHS release MMM-BIO-006 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-BIO-006 | Safe molecular-measurement methods note | 27 December 2026 | AI-assisted SHS-reviewed research note

## Abstract

A finite illustration of partial identification enumerates 625 anonymous group pairs with two observed synthetic marker values and one missing value per group. Among 540 nonzero observed group-mean differences, 470 allow a zero complete-data difference and 400 permit a strict reversal. Only 70 configurations ensure the same strict direction for every completion. This study illustrates why complete-case summaries need assumptions; it is not evidence about cellular aging, real biomarkers, interventions or individual health.

## Background and question

Manski's exposition on partial identification with missing data explains how possible missing distributions can bound a parameter without strong point-identifying assumptions. In molecular and cellular measurement research, missing observations can occur and a difference between observed subsets is not necessarily the corresponding difference for the full intended dataset. We isolate the logic of missing-value bounds on an artificial marker-like scale.

## Methods

Two anonymous groups A and B each contain three hypothetical scalar measurements in the declared integer range 0–4. Two are observed in each, one missing in each. The range is an artificial fixture, not a validated biological assay range. All 5^2 × 5^2=625 ordered observed-pair configurations are enumerated equally; these are logical cases, not population frequencies. Let d=sum observed A−sum observed B; observed two-value mean difference is d/2. If missing values x,y independently range over 0–4, complete three-value mean difference is (d+x−y)/3. Its lower/upper bounds are (d−4)/3 and (d+4)/3, attained by endpoint completions. A strict sign is identified when the interval excludes zero. A strict reversal is possible when an observed positive difference permits negative complete values or vice versa. The independent oracle enumerates all 25 completions for each of 625 configurations and computes group means directly with exact rational arithmetic.

## Results

| Category | Count |
|---|---:|
| Total ordered observed configurations | 625 |
| Nonzero observed difference | 540 |
| Nonzero observed; zero complete difference possible | 470 |
| Nonzero observed; strictly opposite complete difference possible | 400 |
| Strict positive direction identified | 35 |
| Strict negative direction identified | 35 |
| Zero possible (including observed zero) | 555 |

Example A=(1,2) and B=(0,1): observed difference 1, complete difference in [−2/3,2]. A=(4,4), B=(0,1): observed difference 7/2, complete difference in [1,11/3]; strict positive sign persists. The first bounds demonstrate non-identification, not the likelihood of reversal. Endpoint completions are attainable in this fixed domain, with no missingness probability specified. Counts concern only the synthetic grid.

## Interpretation, alternative readings, assumptions and falsifiers

The target is the descriptive complete finite group-mean contrast, not a treatment effect, a biomarker association in real people, or causal inference. Observed-data and complete-data summaries answer different questions. Known common bounds, exact observations, one missing per group, no censoring or correlated completion restrictions, no population sampling assumptions are stipulated. Real measurement ranges, missingness mechanisms and group composition must be justified before bounds or imputation. Different scientifically justified bounds, plausible missing-at-random assumptions, independent assay quality evidence or explicit selection models may narrow uncertainty; none is asserted or clinically applied. A read-only evidence audit can document the target, missingness counts, plausible support and whether a reported direction is invariant. No diagnosis, individual advice, intervention, wet-lab protocol, organism or data manipulation. Falsifier: a finite completion outside computed bounds or a claimed reversal contradicted by exhaustive completion. Enforcing an independently justified missing-value relation changes the target identification region and demands separate analysis.

## Reproduction and source

Python 3 standard library, all integer/rational. Three test groups verify all 15,625 completions, exchange symmetry, and worked examples. Same-run numerical QC is not expert peer review; no real measurements, observations, recruitment or biological experiment.

- Charles F. Manski (2005), Partial identification with missing data: concepts and findings, International Journal of Approximate Reasoning 39, 151–165. https://doi.org/10.1016/j.ijar.2004.10.006 ; public abstract https://www.sciencedirect.com/science/article/pii/S0888613X04001124 .
Established partial-identification reasoning motivates the finite synthetic fixture; no scientific novelty assertion.
