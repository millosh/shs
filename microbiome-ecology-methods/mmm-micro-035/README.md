# Conditional next-draw discovery at identical observed richness in a finite anonymous frame

**SHS release MMM-MICRO-035 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — synthetic microbiome ecology methods note, 2026-12-30; internally reviewed.

## Motivation
Chao & Jost (2012), *Coverage-based rarefaction and extrapolation: standardizing samples by completeness rather than size*, Ecology 93:2533–2547, doi:10.1890/11-1952.1, https://pubmed.ncbi.nlm.nih.gov/23431585/, distinguishes sampling completeness from sample size. We isolate the next-draw discovery probability conditional on observed label richness in an explicitly finite anonymous frame. This is not a microbial species identification, intervention, clinical result or new estimator.

## Model and method
Use 12 individually distinguishable abstract units with three category-count profiles (8,3,1), (6,4,2), (4,4,4). Uniformly select an unordered sample of three distinct units (220 samples). For each sample calculate observed richness K and sum U of the original counts of completely unobserved labels. A uniformly selected next remaining unit has probability U/9 of a new label. Record the histograms and exact conditional means/ranges indexed by K. Independent algorithm weights all category allocations q by the product of binomial coefficients C(n_i,q_i); additionally the unconditional mean discovery must equal the difference between expected richness at n=4 and n=3.

## Findings
For K=2 in the unequal (8,3,1) profile, 139 size-three samples yield possible discovery probabilities 1/9, 1/3 and 8/9 (counts 108,28,3); the conditional mean is 24/139. The (6,4,2) profile permits 2/9 to 2/3 with conditional mean 12/37. The balanced (4,4,4) profile identifies the probability exactly as 4/9. K=3 always implies zero discovery in this known three-label fixture. Thus identical observed richness even within one known frame does not necessarily identify next-draw discovery; label identity matters. Full distributions and exact checks accompany this manuscript. The RESULTS.json scope string “12-label frame” denotes twelve indexed records, not twelve categories.

## Assumptions, alternatives and limits
This result concerns without-replacement continuation; a with-replacement model uses the original total 12 instead of the remaining nine. Unknown taxonomic support, clustering, compositional observation efficiency, dependent samples and detection error invalidate this simple formula. Knowing the observed-label set and exact population spectrum resolves the constructed ambiguity. No empirical microbiome, healthspan or intervention conclusion follows. An incorrect hypergeometric histogram or mismatch in the expected-richness increment would falsify the computation; recovery of reliable sample linkage can test whether this ambiguity matters for a specific existing aggregate. 

## Implementation
Offline synthetic test for whether metadata supplied to a diversity comparison identify the intended completeness target. Distinct from comparing expected richness across different depths: this conditions on the realized K and retains the next-draw event. No organism manipulations, samples or personal health records are used.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-035-CODE.py
python3 MMM-MICRO-035-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Chao and Jost 2012 confirms coverage context. Exact allocation weighting and expected-richness increment check reproduce conditional discovery ranges and histogram across three profiles. No empirical microbiology.
