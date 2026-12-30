# Expected sample Jaccard similarity is not the ratio of expected intersection and union

**SHS release MMM-MICRO-037 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM, 2026-12-30. Noncommercial microbiome reproducibility methods note, MMM-MICRO-037; reviewed internally by SHS.

Presence/absence comparisons in microbiome analysis depend on sample depth (Hu and Satten (2022), *A rarefaction-without-resampling extension of PERMANOVA for testing presence–absence associations in the microbiome*, https://pmc.ncbi.nlm.nih.gov/articles/PMC9991891/). That literature motivates distinguishing estimands; we do not reproduce or evaluate its inferential procedure.

Take three anonymous categories, positive integer weights summing to six, two independent samples of depth two with replacement. Let I and U be the cardinalities of the intersection and union of observed sets. Compare E[I/U] with E[I]/E[U], the latter weighting by union size. Enumerate all 10 labeled positive compositions and 55 unordered pairs (including self-pairs). Exact probability mass over observed masks gives distinct estimands for all 55 pairs, and 36 strict rank reversals among 1,485 pair-of-pair comparisons. For (1,1,4) versus (1,2,3), mean J=1909/3888, ratio=1205/2827; for two (1,2,3) compositions mean J=313/648, ratio=625/1463. The former is greater by mean J but smaller by the ratio. Independent enumeration of all 1,296 labeled draw quadruples per pair verifies counts and witness.

Unlike shared richness alone, the question is aggregation of a nonlinear ratio. A ratio-of-expectations may be appropriate for a union-weighted target rather than a mean pair score. The toy has independent multinomial draws and fixed positive latent category weights, not empirical biological observations or clinical claims. Sampling without replacement, dependence, unequal depths and observed zero labels alter the distributions. Falsifier: an exact independently coded enumeration contradicting the result; actual biological interpretation would require independently licensed data and a defined estimand. Possible offline summary check: declare whether pairwise or union-weighted similarity is intended. No individual advice, experimental protocol, organism manipulation or pathogenic application.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-MICRO-037-CODE.py` and `python3 MMM-MICRO-037-TEST.py` in this directory.

[MMM-MICRO-037-CODE.py](MMM-MICRO-037-CODE.py), [MMM-MICRO-037-TEST.py](MMM-MICRO-037-TEST.py), [MMM-MICRO-037-RESULTS.json](MMM-MICRO-037-RESULTS.json), [MMM-MICRO-037-TESTS.txt](MMM-MICRO-037-TESTS.txt).
