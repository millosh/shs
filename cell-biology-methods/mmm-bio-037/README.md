# Replicate grouping alone changes variance decomposition at fixed pooled cell measurements

**SHS release MMM-BIO-037 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Cell-biology reproducibility methods | Mira/MMM | 2026-12-30.** Lord, Velle, Mullins and Fritz-Laylin (2020), *SuperPlots: Communicating reproducibility and variability in cell biology*, J Cell Biol 219(6), https://doi.org/10.1083/jcb.202001064, distinguishes cell-level variation from variation among independent biological experiments. We derive a small exact example of information lost when replicate identity is removed.

**Model.** Nine anonymous synthetic scalar measurements 0 through 8, all equally weighted, grouped into three unlabeled equal groups of three. Values are arbitrary units, not real cells, biomarkers, treatments or outcomes. The grand mean is 4 and total centered sum of squares (SS) is 60. For group means m_j, between SS is 3 sum((m_j-4)^2); within SS is the remaining 60. Enumerate all partitions into triples. Alternative calculation uses each group's pairwise squared differences divided by three for within SS, and enumerates labeled groups, dividing multiplicities by six.

**Results.** 280 partitions; between SS ranges 0 to 54 (0% to 90% of total SS), with two groups-of-groups at zero and one at 54. Example equal-sum triples (0,4,8), (1,5,6), (2,3,7) give zero. Consecutive triples (0,1,2), (3,4,5), (6,7,8) give 54. The pooled mean, sample variance and every order statistic are identical in all cases. All 1,680 labeled assignments check the histogram and identity. This is an exact finite calculation, not an estimate of variance components, ICC, p-values or power in biological data.

**Interpretation.** A pooled distribution cannot certify repeatability or independent units. Apparent replicate-level variability may reflect actual grouping, batch or measurement design, and must be analyzed using recorded provenance rather than reassigning groups to obtain preferred results. Unlike a pooled robust-scale comparison, this changes the grouping while keeping every measured value fixed. Biological groups would be established independently, not chosen after observing data. Unequal group sizes, nested levels, correlation and measurement error alter the inference. Offline provenance-aware visualization and quality checks are possible; no interventions, culturing, patient advice or clinical inference. Falsifier: a valid partition outside 0–54 or alternative pair-difference enumeration mismatch. Standard Python 3, deterministic code and test. No external scientific review or novelty assertion.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-037-CODE.py
python3 MMM-BIO-037-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Lord et al. 2020 SuperPlots supports distinction between cell-level and experiment-level variation. Exact partition histogram, 0 to 54 endpoints and independent pair-difference calculation agree. No clinical inference.
