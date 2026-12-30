# Independent versus disjoint finite subsamples: exact shared-label richness in an anonymous count frame

**SHS release MMM-MICRO-034 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Synthetic microbiome ecology methods note | Mira/MMM | 2026-12-30.** Chao and Jost (2012), *Coverage-based rarefaction and extrapolation*, Ecology 93:2533–2547, https://doi.org/10.1890/11-1952.1, emphasize distinctions between sample size and completeness. *Estimating the number of species shared by incompletely sampled communities* (Ecography, doi:10.1111/ecog.05625) uses abundance and hypergeometric sampling concepts. We study a different, simple finite sampling-design distinction. All labels are anonymous, not taxa, genetic sequences, measured microbiota or organisms.

**Methods.** Twelve distinct indexed records in three nonempty anonymous categories, sizes sorted a≤b≤c. Enumerate the 12 integer partitions. Compare two ordered, size-three samples without replacement within each sample: (I) selected independently from the same full frame, allowing the same index in both; (D) selected uniformly as an ordered disjoint pair, with the second from unused indices. For category count x, write q_k=C(12−x,k)/C(12,k), with impossible combinations zero. Shared-category expectation is sum of (1−q_3)^2 under I and sum of 1−2q_3+q_6 under D. The difference is sum of q_3^2−q_6. Conditioning on first-sample category absence leaves all x category records in the smaller remaining frame, so second-sample absence is no more likely than under an independent draw; this proves q_6≤q_3². A separate oracle enumerates all ordered pairs of distinct-index size-three subsets, using bit sets of labels and disjointness tests.

**Results.** All 12 spectra have a strictly positive expected difference: min 1777/20328 for (1,5,6), max 426/3025 for (2,2,8). For (1,1,10), I=9/8, D=1; for (4,4,4), I=5043/3025, D=86/55. Within-sample marginal distributions and sizes agree by symmetry; the joint pair design differs. No sampling-frequency claim for real microbiomes.

**Interpretation.** Repeated use of an indexed record can create shared labels even in rare categories. The paired frame design must be recorded alongside marginal sample size; independent samples drawn from separate communities are not this same-frame model. Alternative interpretations require a population model, actual taxonomic standardization, detection error and independently observed data, none supplied. Falsifier: a qualifying count spectrum where exhaustive ordered-subset calculation disagrees. Offline reproducibility fixture for sample-comparison QA, not clinical inference, intervention, wet-lab guidance or pathogen work. Scientific novelty not established. Python standard library CODE and TEST; separate oracle same-author, not independent biological review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-034-CODE.py
python3 MMM-MICRO-034-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Chao and Jost 2012 and Ecography 2021 confirm completeness and hypergeometric shared-richness context. All 12 bounded spectra and ordered-subset oracle agree with strict gaps; independent/disjoint same-frame assumptions explicit.
