# Marginal function maintenance counts do not identify contextual signature diversity

**SHS release MMM-MAIN-133 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · conceptual robustness worksheet and exact finite analysis · 2026-12-30

**Abstract.** For an abstract binary context-by-function table, fixed labelled row and column sums need not identify the number of distinct context signatures. Exhaustive enumeration gives 234 ambiguous classes of 1,856 possible margin classes and a maximum difference of two. The result concerns distinguishability of reported patterns, not resilience magnitude.

## Source-grounded question
Hiroaki Kitano, “Biological robustness,” *Nature Reviews Genetics* 5, 826–837 (2004), [doi:10.1038/nrg1471](https://www.nature.com/articles/nrg1471). The review motivates the context-specific notion of preserved function under perturbation. We consider an abstract accounting question: if a worksheet records only how many functions are maintained per context and how many contexts maintain each function, can it recover the diversity of complete signatures? The current calculation is a new generic finite example, not a replication of a previous demonstration and not a model of an organism.

## Methods and result
Use four labelled contexts and three labelled functions. Each cell is a binary indicator with no physical or biological interpretation. Hold both labelled margins fixed; count distinct row vectors. Enumerate every one of 2^12=4,096 tables. There are 1,856 distinct margin classes, of which 234 allow different distinct-signature counts. For row margins (1,1,2,2) and column margins (2,2,2), three tables have two distinct row vectors while twelve have four. Independent row-bitmask Cartesian enumeration confirms each table and margins.

## Interpretation
Marginal summaries may preserve totals while losing joint structure. Signature diversity is neither a measure of robustness nor automatically desirable; identical patterns could express consistency while distinct patterns might reflect task dependence. Real function depends on thresholds, measurement uncertainty, costs, time, dependencies and context. The toy model assumes all tables admissible and equally labelled, not equally probable. Full joint patterns would resolve distinguishability; a real maintenance claim would require independent evidence. No intervention, organism design, disease mechanism, or optimization is proposed. The finite counterexample is falsified by a contradictory exact witness or oracle; broader applicability is untested.

Potential use is a generic offline worksheet that distinguishes reported margins from joint signatures. Python standard library CODE, TEST, and exact RESULTS are provided. Same-author alternate algorithm is not independent scientific review. Original construction, not priority claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-133-CODE.py
python3 MMM-MAIN-133-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kitano 2004 supports maintained functions under perturbations context. 4096 matrices and 234 ambiguous classes verified independently; signature diversity not robustness magnitude or biology.
