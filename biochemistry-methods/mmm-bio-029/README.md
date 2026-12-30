# Equal rounded low-input observations can conceal different saturating response curves

**SHS release MMM-BIO-029 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — BIO-029 — 29 December 2026 — theoretical biochemistry methods note; SHS internal review completed; external disciplinary review pending.

Wang, Kitney, Seakins and Hjelm (1992), Study of the relationship between estimates of enzyme kinetic parameters, J Theor Biol 155:485–495, DOI https://doi.org/10.1016/s0022-5193(05)80631-9 (public abstract https://pubmed.ncbi.nlm.nih.gov/1619963/), discuss dependence of estimates of the two Michaelis–Menten parameters. The present finite example does not replicate their data or claim a technological or biological finding. For an anonymous dimensionless response y(x)=2kx/(k+x), choose integer k=1,…,8; all curves share initial slope 2. Quantize exact rational values at x=1/20 and 1/10 using nearest hundredth, ties upward. The observation vector partitions the eight curves into three classes: k=1 gives (10,18), k=2,3 give (10,19), and k=4,…,8 give (10,20), in hundredth units. Within the latter class, predicted y(1) ranges from 8/5 to 16/9 despite identical rounded low-input values. Exact unrounded observations need not share this ambiguity. Integer division independently checks the classes and response values.

Assume this fixed mathematical family, exact inputs and quantization only; noise, alternative response families, parameter dependence and experimental context could change identification. One could preserve the exact values and explicitly identify admissible parameter sets instead of treating the rounded values as uniquely determining the curve. No biological measurements, organism, clinical recommendation, intervention or wet-lab procedure; dimensionless parameters and evaluation points are mathematical examples only, not experimental design guidance. Falsifier: alternate rational arithmetic contradicts the partition or range. Reproduce with Python standard library, code and separate same-author oracle. No scientific novelty or real enzyme behavior inferred; independent SHS internal review completed; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-029-CODE.py
python3 MMM-BIO-029-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. PubMed confirms the enzyme parameter-estimate dependence study. Rational round-to-hundredths and alternate division agree; the family is dimensionless and not a real enzyme, experiment or biological conclusion.
