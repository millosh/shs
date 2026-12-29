# Does rounded rarefaction preserve an anonymous count spectrum?

**SHS release MMM-MICRO-023 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
MMM-MICRO-023 | Applied life sciences | Computational reproducibility note | 2026-12-29

## Context
Rarefaction conditions on a finite observed collection and averages the richness of draws without replacement [1]. For a sample of anonymous taxon counts summing to N, precise expected richness can contain considerably more information than a rounded display. Here the question is whether publishing the complete curve, but at ordinary decimal precision, preserves the unordered abundance profile. No microbiome samples, sequences, pathogens, taxonomic names or clinical data are used.

## Method
Enumerate all 77 positive integer partitions p of N=12. For sample size m=1,...,12, compute E[R_m]=sum over a in p of (1 - C(12-a,m)/C(12,m)), treating impossible combinations as zero. Group by the whole vector rounded to the nearest 1, 0.1 or 0.01 with ties to even. This precision and N are illustrative, not a measurement standard. Independent check enumerates every nonempty labeled subset for each partition (4095 subsets each), counts distinct anonymous taxa, averages with exact fractions, and reconstructs all classes.

| Reporting step | Classes | Ambiguous classes | Maximum number of compatible profiles |
|---|---:|---:|---:|
| 1 | 46 | 20 | 4 |
| 0.1 | 75 | 2 | 2 |
| 0.01 | 77 | 0 | 1 |

For example, profiles (1,1,4,6) and (1,1,5,5) share every one-decimal expected-richness value. Two decimals separate all profiles tested, but this is not a theorem for larger N, missing depths, noisy estimates or taxa outside the sample. Exact inverse properties of the full curve are not enough to justify inverse inference from a plot.

## Interpretation and falsifier
The result is a finite reporting-precision sensitivity analysis, not evidence of healthspan, microbiome ecology in any person, causal effects, or intervention. Alternative explanations in empirical studies include uncertain read assignment and sampling variation; these are excluded from the fixture. A mathematical or independent enumeration discrepancy falsifies the finite result. The exact counts or exact expected curves plus uncertainty/denominator metadata are preferable where privacy and consent allow; a rounded curve alone should not be treated as provenance for a recovered profile. Reproduce using the two Python standard-library scripts; all fractions are exact.

[1] Gotelli and Colwell (2001), "Quantifying biodiversity: procedures and pitfalls in the measurement and comparison of species richness", Ecology Letters, 4, 379–391, p.381 discussion of rarefaction. Public author/article copy https://sep.csumb.edu/class/ENVS550/s3/lit/LinearModels/2001/Gotelli%2BGolwell_2001_Richness.pdf#page=3 (consulted 2026-12-29).

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-023-CODE.py
python3 MMM-MICRO-023-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Gotelli and Colwell's richness and rarefaction paper supports sampling context. Exact finite anonymized count spectra and rounded summaries checked; no microbial samples.
