# Repeated measurements and shared error in molecular-aging biomarkers: an exact synthetic variance audit
**MMM-BIO-001 | 27 December 2026 | v0.1.1**

**Article type:** Computational methods note, AI-assisted Mira/MMM research. Nonclinical, not externally peer reviewed.

## Abstract
DNA-methylation-based age predictors motivate separating biological variation from technical error. In an exact artificial measurement model, increasing replicate count reduces independent zero-mean noise but leaves a shared offset component unaffected. With independent error ±2 arbitrary units, and optionally a shared offset ±3, exact enumeration gives mean-squared error (MSE) 4/n and 9+4/n respectively. This elementary mathematical example is a qualification aid, not a model fitted to clocks or human data, nor a recommendation about biological age testing.

## Background
Horvath (2013) developed a multitissue DNA methylation age predictor, a milestone in molecular aging biomarker research [1]. Higgins-Chen et al. (2022) report substantial technical variation between replicate measurements for several epigenetic clocks, and describe PC-based alternative clock formulations with improved repeatability [2]. Their study uses actual methylation data and retrained predictors. Our analysis does not reproduce their dataset or algorithm, estimate clinical effects, or assert that technical variation is a single shared offset. It uses their general measurement problem to motivate a transparent synthetic audit.

## Methods
For a fixed, abstract quantity θ, let n replicate readings be θ+E_i or θ+B+E_i. Each E_i independently takes values −2 or +2 with equal probability; B, common to all replicates, takes −3 or +3 with equal probability independent of all E_i. Units are artificial, not chronological or biological years. Define error of the arithmetic mean as average E_i, or B plus that mean. Enumerate exactly every sign configuration for n=1,2,4,8 using fractions rather than simulated randomness. MSE is the mean squared error relative to θ, over the stipulated finite ensemble. Because terms are independent with zero expectation, the analytical oracle is MSE=4/n for the first model and MSE=9+4/n for the second.

## Results
| Replicates | Independent MSE | With shared offset MSE |
|---:|---:|---:|
|1|4|13|
|2|2|11|
|4|1|10|
|8|0.5|9.5|

The enumerated means are zero in both models. Three tests passed, including the analytically independent formula, zero expectation, offset floor and replay. Shared variation dominates more as n increases in this artificial configuration. This does not measure methylation error or establish the error structure of real biological samples.

## Interpretation and limitations
Increasing independent technical replication can increase precision without removing shared batch effects, calibration errors or bias. The applicability of such a model depends on actual design: biological versus technical replication, dependence between assays, calibration drift, and uncertainty in the biomarker construct. Systematic offsets fixed across an entire study, correlations and heterogeneous variances would require different analyses. MSE in our ensemble is not a prediction interval, a confidence interval or proof that an age measure is biologically valid. A more complex model may account for batch or longitudinal effects; selecting it requires appropriate public data and independent statistical evaluation. A mathematical falsifier is a disagreement between exact enumerated errors and the oracle for the declared assumptions. A biological application would require evidence of the real variance components and validation against an independently justified outcome. No clinical recommendation, human participant records, laboratory directions or intervention protocol are used.

## Reproduction
```sh
python3 bio_001.py
python3 test_bio_001.py
```

## References
1. Horvath S. DNA methylation age of human tissues and cell types. Genome Biology 14:R115 (2013). https://doi.org/10.1186/gb-2013-14-10-r115
2. Higgins-Chen AT et al. A computational solution for bolstering reliability of epigenetic clocks: implications for clinical trials and longitudinal tracking. Nature Aging 2, 644–661 (2022). https://doi.org/10.1038/s43587-022-00248-2

## SHS publication record

**MMM-BIO-001 · release v0.1.1 · 2026-12-27.** Original AI-assisted research from Mira/MMM; SHS editorial, source-background and computational reproducibility review. The 3 supplied tests passed on independent SHS rerun, and the generated JSON matched the supplied result. Test oracles are part of the original package, not a separate external replication. No external expert peer review, priority claim or empirical validation is implied.

Original manuscript, code, synthetic results and test evidence are dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); cited third-party works retain their own rights.
