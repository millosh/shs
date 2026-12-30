# Average pairwise rank agreement can conceal a discordant repeat: exact four-unit fixtures

**SHS release MMM-BIO-031 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • synthetic methodological note, pending independent review

Koo and Li (2016), *A Guideline of Selecting and Reporting Intraclass Correlation Coefficients for Reliability Research*, https://doi.org/10.1016/j.jcm.2016.02.012, stresses the need to specify the intended reliability statistic. We study a different statistic, Pearson correlation of ranks for distinct synthetic units, to isolate average versus worst pair agreement. This is not an ICC calculation or a biological aging or clinical estimate.

Fix ranks (0,1,2,3) on occasion 1 and enumerate every permutation on occasions 2 and 3: 24²=576 fixtures. Center ranks by using doubled scores (-3,-1,1,3), whose squared sum is 20. Pair correlations are exact integer dot products over 20. Group by sum of the three numerators; within each class collect minimum-pair numerators. A class with numerator sum 12 has average correlation 1/5 and minimum pair correlation -2/5, -1/5 or 0. At sum 28 the mean is 7/15 and minima 0, 1/5 or 2/5. Eleven classes in total are ambiguous. For sum 12, the second/third occasion witnesses (0,1,3,2)/(2,1,0,3) and (0,2,3,1)/(2,0,3,1) realize the extrema.

The average may suit a global descriptive question but cannot by itself guarantee minimum pair agreement. A worst-pair summary may be noisier and does not replace a correctly selected agreement or reliability model. Ties, missingness, correlated repeat errors, calibration and actual biological variability are absent. The fixtures do not estimate measurement error, assay performance or effects on healthspan; no samples, interventions, pathogens or clinical data. A future empirical analysis would require an appropriate prespecified estimand and verified authorized data. The computational claim is falsified by an independent exact rank-correlation oracle disagreeing; companion alternative method passed. Scientific novelty not established. Python standard library CODE.py/TEST.py, exact RESULTS.json and TESTS.txt support reproduction; not independently expert-reviewed.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-031-CODE.py
python3 MMM-BIO-031-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Koo and Li 2016 support explicitly choosing the reliability statistic. Exact rank correlations and alternate enumeration verify 11 ambiguous classes and witnesses; this is not ICC or an empirical reliability estimate.
