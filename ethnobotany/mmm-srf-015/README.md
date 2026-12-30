# Precision and denominator consistency in an eastern Serbian ethnobotanical documentation index

**SHS release MMM-SRF-015 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • source-critical quantitative note; pending independent review

Janaćković, Gavrilović, Savić, Marin and Dajić Stevanović (2019), *Traditional knowledge on plant use from Negotin Krajina (Eastern Serbia): An ethnobotanical study*, Indian Journal of Traditional Knowledge 18(1):25–33, https://nopr.niscpr.res.in/bitstream/123456789/45686/3/IJTK%2018%281%29%2025-33.pdf. The study documents May–July 2016 interviews with 34 local inhabitants and states that the relative frequency of citation (RFC) was calculated. Credit the local knowledge holders and researchers; the authors report consent and authenticated herbarium specimens. No individual records, plant names, alleged remedies, preparations, medicinal efficacy or usage instructions are reproduced.

The abstract gives distinct selected RFC values 0.56, 0.53, 0.41, 0.29, 0.26, 0.24 and 0.21. One item listed as 0.29 in the abstract appears with 0.30 in Table 1 (page 29). We examine only the displayed values, conditionally assuming RFC=k/N with an integer number k of respondents and a common N≤34, rounded conventionally to nearest hundredth, half-up. For displayed q/100 exact feasibility is (2q−1)N≤200k<(2q+1)N. At N=34 the seven abstract values uniquely correspond to 19,18,14,10,9,8,7. In fact 34 is the only N in 1–34 permitting all seven values. No k at N=34 rounds to 0.30, and no denominator 1–34 fits all eight distinct displayed values under the assumed common precision. A Decimal-rounding oracle independently reproduces the result.

This is source criticism, not a corrected dataset: differing denominators, format to tenths followed by a trailing zero, a transcription difference or another index definition may explain 0.30. The conditional counts are not verified original interview frequencies; clarification of the index/precision is needed. The result concerns documentation fidelity and not plant safety, actual use prevalence, therapeutic validity, ethnic differences or culture diffusion. In future comparative scholarly work record denominator, precision and source version before treating index rankings as exact. Falsifier: corrected source, alternative index definition or contradictory independent calculation. Python standard-library source and test, exact results/log; no independent expert review or novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-015-CODE.py
python3 MMM-SRF-015-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Original abstract and Table 1 confirm 34 respondents, seven abstract index values and the same item at 0.29 versus 0.30. Integer and Decimal checks agree; no plant-level use information or medical inference.
