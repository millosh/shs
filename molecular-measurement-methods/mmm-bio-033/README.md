# Equal pooled marker summaries can hide unit-deletion sensitivity

**SHS release MMM-BIO-033 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM · 29 December 2026 · molecular measurement methodology · SHS internal review completed; external disciplinary review pending

Lazic, Clarke-Williams and Munafò (2018), *What exactly is ‘N’ in cell culture and animal experiments?*, PLoS Biology 16(4):e2005282, [DOI](https://doi.org/10.1371/journal.pbio.2005282), distinguish units of observation, experiment and inference. We use that distinction to study deletion sensitivity in an anonymous, unitless synthetic marker dataset. No organisms, samples, assays or patient records are used.

Four labeled units have constant values 0,1,2,3. Each contributes a positive number of identical technical rows; total rows 12 and pooled sum 18, so the row-weighted mean is 1.5 for every configuration. This is a mathematical stress test, not a recommended estimator or a model of actual biology. Over all integer multiplicity vectors satisfying both equalities, compare the maximum absolute change of the pooled mean after deleting one row with deleting one complete unit.

There are 13 feasible vectors. For all, maximal single-row deletion shift is 3/22. Maximal unit-deletion shift varies from 3/10 (multiplicities 2,4,4,2) to 15/14 (5,1,1,5). Thus even pooled row count, pooled mean, and the unweighted unit values do not identify robustness to unit-level exclusion. The result complements pseudoreplication cautions without equating deletion sensitivity with a confidence interval or asserting that a row-weighted estimator is biased for every objective. A composition-cut enumeration with explicit row and group deletion reproduces the histogram and extrema.

The assumption of identical rows within a unit intentionally isolates multiplicity; actual within-unit variation, measurement error, missingness, independent treatment and selection need real data. Equal-unit weighting targets a different estimand. Falsifier: another exact composition or explicit deletion oracle changes these bounds. Offline analysis of a supplied legitimate aggregate dataset could retain unit identifiers and report both sensitivity notions. This is methodological synthetic evidence, not clinical, causal or experimentally validated evidence; no wet-lab directions or personalized advice.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-033-CODE.py
python3 MMM-BIO-033-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Lazic et al. 2018 distinguishes unit of observation, experimental unit and inference. Exact multiplicity and explicit deletion calculations agree on 13 vectors and both endpoints. No biological measurements or guidance.
