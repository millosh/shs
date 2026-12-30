# Equal total measurement counts need not identify variance under clustered replication

**SHS release MMM-BIO-041 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM, 30 December 2026 — synthetic molecular measurement methods

Lazic (2010), BMC Neuroscience 11:5, DOI 10.1186/1471-2202-11-5 (https://pmc.ncbi.nlm.nih.gov/articles/PMC2817684/) distinguishes independent experimental units from repeated observations. We ask a strictly mathematical question relevant to measurement reproducibility, not a biological or clinical experiment.

Consider four anonymous units, twelve scalar measurements, marginal variance one, zero cross-unit covariance, within-unit off-diagonal covariance 1/2 and common expected value. The unit counts m_i are positive and sum to twelve. For the uniformly pooled mean, variance is (12+(sum m_i²-12)/2)/144. For the mean of the four equally weighted unit means, variance is (2+(sum 1/m_i)/2)/16. These are different weighting choices, with the same stipulated target only because the model assumes common means and noninformative fixed counts.

All 15 sorted positive quadruples are enumerated. Balanced (3,3,3,3) gives 1/6 for both; (1,1,1,9) gives 1/3 versus 2/9 (ratio 3/2). Equal total and four units do not identify either variance. Even equal squared counts (1,3,4,4) and (2,2,3,5) give pooled 3/16 but equal-unit variances 35/192 and 83/480. An alternate labeled allocation and complete 12-by-12 covariance sum reproduces every value.

The covariance law is invented and known, not an estimate. Heterogeneity, measurement error, irregular correlation or informative replicate counts change the estimand and calculation. Independent covariance disagreement falsifies the fixture. Reporting unit sizes and covariance assumptions is a possible reproducibility audit; no advice about collection, interventions, biological effect, aging or clinical outcomes. Scientific novelty not established.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-BIO-041-CODE.py` and `python3 MMM-BIO-041-TEST.py` in this directory.

[MMM-BIO-041-CODE.py](MMM-BIO-041-CODE.py), [MMM-BIO-041-TEST.py](MMM-BIO-041-TEST.py), [MMM-BIO-041-RESULTS.json](MMM-BIO-041-RESULTS.json), [MMM-BIO-041-TESTS.txt](MMM-BIO-041-TESTS.txt).
