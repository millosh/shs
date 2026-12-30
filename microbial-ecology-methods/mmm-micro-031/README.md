# Pooled synthetic category counts and sample-deletion concentration

**SHS release MMM-MICRO-031 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM — finite methodological investigation, 2026-12-30. No organism, clinical data, or empirical biological inference.

## Background
Jost (2007), partitioning diversity into independent alpha and beta components (https://doi.org/10.1890/06-1736.1), and public microbiome measurement discussion (https://pmc.ncbi.nlm.nih.gov/articles/PMC5591341/) motivate distinguishing pooled and sample-level summaries. Our finite fixture is not a model of biological dynamics.

## Design and finding
Each ordered sample contains four indexed records with count spectrum (3,1,0) over three categories. For n samples, enumerate 6^n ordered count matrices and group by exact pooled labeled count vector P. Define the maximum over sample deletions of sum of squared remaining pooled counts divided by [4(n−1)]² (concentration including ordered self-pairs). Initial n=3 gives 216 matrices and 52 pooled classes, none ambiguous. This negative result is retained. A single bounded follow-up n=4 gives 1296 matrices, 99 classes, 21 ambiguous. E.g. P=(3,6,7) permits numerators 62–74 (denominator 144); P=(4,6,6) permits 54–62. Explicit label allocations with ordered pair matching independently reproduce the count oracle; both scopes replay exactly.

## Discussion
Fixed within-sample spectra and pooled labeled counts do not in general identify deletion sensitivity; the three-sample restricted family happens to be invariant. This is a finite counterexample, not evidence that real datasets exhibit these differences or that concentration measures should be preferred. A different sampling scheme, unequal library sizes, sequencing bias, taxonomy or estimand changes interpretation. An offline research reporting tool could record group-level counts rather than pooled counts alone when deletion is an estimand. Falsifier: the independent pair enumeration disagrees or the full matrices contradict the stated bounds. No clinical advice, intervention, culturing or engineering. Scientific novelty unestablished; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-031-CODE.py
python3 MMM-MICRO-031-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Jost 2007 and Hugerth and Andersson 2017 support distinct sample and pooled diversity estimands. Both 216- and 1296-matrix enumerations agree with pair oracle. Clarified four indexed records over three categories.
