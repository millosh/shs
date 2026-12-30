# Equal reference-panel moments can conceal empirical marker rank

**SHS release MMM-BIO-034 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM, 2026-12-30 — nonclinical synthetic measurement-methods note.

## Motivation and model
Rank-based reference summaries are discussed by the methodological literature (https://pmc.ncbi.nlm.nih.gov/articles/PMC4975204/). We do not estimate or recommend clinical reference intervals. Consider all unordered multisets of five anonymous, unitless marker values drawn from 0–6. Hold a hypothetical marker observation at 3. For every panel record sum and sum of squares (equivalently its mean and variance for fixed n), and the empirical fraction at or below 3.

## Result
The exact enumeration contains 462 panels, 309 distinct moment classes; 106 classes admit different empirical fractions. At sum 16, sum of squares 64, four panels have fractions ranging from 1/5 to 4/5. The independent Cartesian enumeration deduplicates ordered panels and checks the inclusive rank cutoff. Both reproduce the result. A shared moment-standardized score therefore cannot determine an empirical rank in this finite fixture.

## Scope
Choice of inclusive threshold, reference population, sampling, measurement variation and distributional assumptions matter. Parametric families might identify a model-implied percentile under extra assumptions; empirical ranks require distributional information. This test is an anonymous mathematical methods audit relevant to molecular measurement documentation, not empirical aging data, healthspan advice or clinically actionable thresholds. Distinct from robust-scale contrasts, the target here is empirical rank at a fixed marker value rather than a dispersion statistic. Offline reporting may retain the reference histogram or empirical rank and tie convention. Falsifier: alternate ordered enumeration disagreement, or a justified fully specified reference distribution removing ambiguity. No novelty or external review asserted.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-034-CODE.py
python3 MMM-BIO-034-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Reference Intervals: Practical Aspects confirms nonparametric rank context. All 462 panels and 106 ambiguity classes agree with ordered enumeration; not a clinical reference interval.
