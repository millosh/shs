# Equal-depth expected richness and reference coverage often rank anonymous abundance profiles oppositely

**SHS release MMM-MICRO-030 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · nonpathogenic microbial ecology measurement methods · SHS internal review completed; external disciplinary review pending.

Chao and Jost (2012), "Coverage-based rarefaction and extrapolation: standardizing samples by completeness rather than size," Ecology 93(12), 2533–2547, [DOI 10.1890/11-1952.1](https://doi.org/10.1890/11-1952.1), explain the difference between sampling depth and completeness. Our finite fixture is a pedagogical estimand contrast, not replication of their full estimator, not empirical microbiome data and not biological optimization.

Consider all unlabeled positive four-category count profiles summing to twelve units. Uniformly sample three distinct units without replacement. For category size k, detection probability is h(k)=1−C(12−k,3)/C(12,3). Define expected richness R=sum h(k) and coverage C=sum (k/12)h(k), the expected probability that an independently drawn reference unit from the original stipulated frame has a detected label. It is not the probability for the next draw from the remaining finite units or an estimator of unseen real microbial mass. Enumerate exact integer profiles and all unordered profile pairs. A separate check explicitly enumerates the 220 three-unit subsets per profile and counts detected labels and original-frame coverage.

Fifteen profiles produce 105 unordered comparisons; 102 have strictly opposite R and C rankings, with no richness ties that differ in C. For instance (1,1,1,9) has R=96/55 and C=89/110 whereas (1,1,2,8) has R=213/110 and C=1019/1320. The latter has higher expected richness but lower coverage under fixed sampling depth. No distribution over possible communities is claimed; comparison frequencies are the finite fixture, not prevalence. This illustrates a tradeoff between detecting numerous labels and covering abundant population mass, not better or worse health.

Alternative: actual sequencing uncertainty, compositional closure, differing total abundance, detection bias and incomplete reference frames require distinct estimators and independently verified data. A richness-versus-coverage difference is not a clinical inference. Scope and weights should be explicit in reproducibility metadata. Falsifier: direct subset/reference enumeration differs from the exact combinatorial calculation; applicability is falsifiable with a separately qualified sampling model. No culturing, intervention, organism handling, or individual data. Same-author computational validation; independent expert review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-030-CODE.py
python3 MMM-MICRO-030-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Chao and Jost 2012 supports size/completeness distinction. Exact subset and reference enumeration confirms 102 of 105 comparisons with reversed rankings. Reference-frame coverage explicitly differs from next-draw probability.
