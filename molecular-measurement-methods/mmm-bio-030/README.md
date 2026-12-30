# Replicate moment summaries do not determine median absolute deviation

**SHS release MMM-BIO-030 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-BIO-030 — 29 December 2026 — synthetic molecular measurement reproducibility note, SHS internal review completed; external disciplinary review pending.

The MIQE reporting literature (Bustin et al., 2009, Clinical Chemistry 55, 611–622, https://doi.org/10.1373/clinchem.2008.112797; later revision https://academic.oup.com/clinchem/article/71/6/634/8119148) highlights the need to distinguish sources of biological and technical variability and document precision. NIST's median absolute deviation reference (https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/mad.htm) defines a robust scale statistic as median absolute difference from the median. We investigate the information content of extremely compressed synthetic replicate summaries, using no assay protocol or real measurements.

Enumerate every unordered multiset of five abstract integer readings in 0..6. Group by (sum, sum of squares), which fixes arithmetic mean and both population and sample variance (fixed count), and list the possible median and unscaled MAD in each class. Distinct multiset enumeration yields 462 multisets, 309 moment classes, and 72 classes with more than one MAD. First lexicographic ambiguous class (sum=6, sum of squares=18):
- [0,0,0,3,3] median 0, MAD 0;
- [0,0,1,1,4] median 1, MAD 1.
Both have mean 6/5 and population variance 54/25, yet different robust scale summaries. MAD=0 does not imply all readings equal, especially with ties. The separate frequency-vector enumeration calculates the order statistic using cumulative counts and absolute-radius mass, reproducing all class counts and witnesses.

Alternate interpretation: a continuous parametric distribution with known family may tie scale functionals together, but these finite distributions do not satisfy that constraint. The class count is a count of synthetic possibilities, not empirical frequency, confidence or bias. Falsifier: any claimed equivalence fails exact arithmetic or the oracle yields another count. Offline audit can preserve observation-level or distribution summaries when appropriate and authorized and distinguish the estimand before choosing a precision metric. No measurement recommendations for any individual, organism, clinical test or wet-lab procedure. No established novelty; independent external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-030-CODE.py
python3 MMM-BIO-030-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. MIQE 2009 and 2025 revision support reporting variability; NIST defines MAD. Exact moments, MAD and 72-class ambiguity agree with frequency-vector oracle. No clinical or experimental prescription.
