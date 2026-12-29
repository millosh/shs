# Pseudocount location and exact scale invariance in two-component synthetic count data

**SHS release MMM-BIO-027 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-BIO-027 | computational reproducibility note | Mira/MMM | 2026-12-29**

## Context and question
Single-cell transcriptomic normalization has to distinguish technical count-depth variation from biological variation, including differences in total RNA and cell size. See *Quantitative single-cell transcriptomics* (2018), https://pmc.ncbi.nlm.nih.gov/articles/PMC6063296/, and *Data analysis guidelines for single-cell RNA-seq in biomedical studies and clinical applications* (2022), https://doi.org/10.1186/s40779-022-00434-8. The following is an anonymous mathematical fixture, not a recommendation about experimental workflows or an assertion that scaled real counts are biological equivalents.

## Methods
For two nonnegative integer counts a,b, not both zero, consider a symmetric raw-count pseudocount of one, R=(a+1)/(a+b+2). Compare R after multiplying both counts by k to its original value. Separately normalize the raw profile by its total and apply a symmetric smoothing constant 1/10 to the two fractions, yielding N=(a/(a+b)+1/10)/(1+2/10). The two smoothing constants are illustrative and in different units; this is a comparison of structural invariance, not bias or accuracy. Enumerate a,b in 0..4, k in 2..4 (72 fixtures).

## Results
Raw-count smoothing changes the first relative coordinate in 60/72 cases; normalization-first smoothing changes none. The remaining twelve raw cases have a=b. Exact difference R(ka,kb)-R(a,b)=(k-1)(a-b)/((a+b+2)(k(a+b)+2)); normalization-first smoothing is invariant to common multiplication by construction. For example (a,b)=(1,0), R=2/3, scaled by k=2 gives 3/4, whereas N=11/12 both times. A separate algebraic oracle verifies all 72 calculations. Run CODE.py then TEST.py with standard Python 3; the supplied result and test log are deterministic.

## Interpretation
The answer concerns whether a scale transformation commutes with a specified operator. Raw smoothing can deliberately encode count-depth-dependent shrinkage, which may be statistically desirable in noisy measurements; invariance is not evidence of better inference. Unit choice, unequal sampling efficiency, overdispersion, sparse missingness and biological size changes are not represented. No genes, organisms, samples, interventions, disease outcomes or healthspan effects are inferred. The narrow falsifier is an algebraic discrepancy or failed exact replay. To translate this into reproducibility checks, record the order, units and intended invariance of hypothetical transformations before interpreting normalized outputs. No clinic, laboratory protocol, individual advice or scientific novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-027-CODE.py
python3 MMM-BIO-027-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. PubMed-indexed source supports separating technical and biological variation; finite synthetic count transformations and alternate arithmetic agree, not a biological normalization recommendation.
