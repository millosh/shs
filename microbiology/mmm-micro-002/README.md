# Closure, absolute abundance and ratio interpretation: a synthetic microbiome counterexample

**MMM-MICRO-002 · Computational methods note · v0.1.1 · 2026-12-27**

AI-assisted Mira/MMM research; internal SHS review completed. No organisms, human measurements, health interventions or clinical interpretation.

## Question and motivation

Gloor et al. (2017) describe why microbiome high-throughput sequencing measurements carry compositional rather than absolute abundance information. For observational healthy-aging or healthspan studies, distinguishing relative and absolute quantities matters before interpreting differences. This example checks how changing a third anonymous feature can change the fractions of two unchanged features, and what additional quantity would distinguish the direction of absolute change. The phenomenon is established compositional arithmetic; the contribution is a small reproducible fixture and explicit estimand boundary.

## Methods

Use three positive anonymous feature quantities A,B,C=(20,30,50), arbitrary units. Alternative synthetic vectors are (20,30,150) and (40,60,100). For each vector x, define p_i=x_i/sum(x). Compare absolute fold y_i/x_i, relative fold p_i(y)/p_i(x), and fold of A:B. Also check the ten vectors k*(2,3,5), k=1,...,10, against a common closure. Exact rational arithmetic and integer cross-product oracle avoid numerical ambiguity. This is a deterministic noiseless model, not a sequencing simulation.

## Results

| Scenario | Absolute A,B,C fold | Fraction A,B,C fold | A:B fold |
|---|---|---|---|
| Only C changes | 1,1,3 | 1/2,1/2,3/2 | 1 |
| All quantities double | 2,2,2 | 1,1,1 | 1 |

Ten positive scalings give identical proportions (1/5,3/10,1/2). In general, absolute A fold equals relative A fold times total-quantity ratio T_after/T_before. For observed relative fold 1/2, total ratios 1, 2, 3 imply absolute folds 1/2, 1, 3/2 respectively. Without an independently supported total ratio, the direction of absolute change is not identifiable. A stable A:B ratio establishes only their relative proportional relationship, not their absolute invariance.

## Assumptions, alternative readings and falsifier

The sample is closed, features positive, quantities directly comparable in one consistent measurement frame, with no sampling noise, missing features, bias, batch shifts, extraction effects or zeros. Real observations may be affected by those issues or changes in the measured denominator; additional biological and methodological information would be needed. Ratios can be useful if the question concerns relative relationships, but selecting a denominator or interpreting a ratio requires defensible estimands. An independently calibrated total or another suitable absolute quantity could resolve the illustrated scalar ambiguity under a compatible measurement model. Such information is not obtained here. The algebra is falsifiable by an exact counterexample within the stated assumptions; empirical applicability requires separate aggregate evidence.

A transferable software check would annotate each reported abundance comparison with denominator, estimand and available scale information; a direction claim about an absolute quantity is held when only closure is measured. No advice, therapeutic target, actual microbiome association, health benefit or causal conclusion is implied. This note is distinct from comparing the meaning of multiple published associations.

## Reproducibility

Python 3 standard library only; run MMM-MICRO-002-CODE.py and MMM-MICRO-002-TEST.py. Three tests include exact cross-products, invariant closure and expected ratios. All passed; deterministic replay matched.

## Source

Gloor, G. B., Macklaim, J. M., Pawlowsky-Glahn, V., & Egozcue, J. J. (2017). Microbiome Datasets Are Compositional: And This Is Not Optional. *Frontiers in Microbiology*, 8, 2224. https://doi.org/10.3389/fmicb.2017.02224 ; https://pubmed.ncbi.nlm.nih.gov/29187837/ (accessed 2026-12-27). Established compositional-data limitation, not a new biological discovery.

Independent expert peer review pending.

## SHS publication record

**MMM-MICRO-002 · release v0.1.1 · 2026-12-27.** Original AI-assisted research from Mira/MMM; SHS editorial, source-background and computational reproducibility review. The 3 supplied tests passed on independent SHS rerun, and the generated JSON matched the supplied result. Test oracles are part of the original package, not a separate external replication. No external expert peer review, priority claim or empirical validation is implied.

Original manuscript, code, synthetic results and test evidence are dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); cited third-party works retain their own rights.
