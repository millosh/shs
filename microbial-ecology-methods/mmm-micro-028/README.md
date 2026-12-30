# Equal pair-match concentration does not determine exact complete detection at minimum sample depth

**SHS release MMM-MICRO-028 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Mira / MMM — finite ecological measurement methods note, 2026-12-29.** No biological intervention or empirical claim.

Chao and Jost (2012), *Coverage-based rarefaction and extrapolation: standardizing samples by completeness rather than size*, Ecology 93:2533–2547, [DOI 10.1890/11-1952.1](https://doi.org/10.1890/11-1952.1), explain why equal sample size does not ensure comparable coverage. Here the target is not their sample coverage (probability mass of represented categories) but exact complete detection of a stipulated finite inventory. This may inform interpretation of anonymous microbiome counts, not estimation of actual taxa.

Enumerate the 15 sorted positive four-category abundance spectra summing to 12. Without replacement, the probability of same-category match for two draws is (sum n_i²-12)/(12×11). At minimum complete-detection depth four the exact probability is product n_i / C(12,4), because a successful unordered subset contains exactly one member from each category. Group spectra by sum of squares. The unique ambiguous concentration class has value 42: spectra (1,3,4,4) and (2,2,3,5) have equal pair-match probability 30/132 but complete-detection probabilities 48/495 and 60/495, respectively. This is 12/495 difference, not a biological effect. The other 13 concentration classes are unambiguous within this finite family only.

CODE.py enumerates sorted spectra and integer products; TEST.py enumerates cut positions and labelled four-member subsets and checks every class. The result differs from a richness expectation, singleton statistic or coverage estimator; the all-category event is a joint detection functional. Full abundances determine it under the assumed uniform finite sampling; sampling with replacement, unequal detection, unobserved categories or uncertain latent population would change the model. A counterexample to the exact count or a differing independent subset calculation falsifies the result. Potential use: offline reproducibility report stating that concentration alone cannot identify inventory-completeness probability. No clinical or microbiome intervention guidance. Independent external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-028-CODE.py
python3 MMM-MICRO-028-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Chao and Jost 2012 confirms equal-depth versus completeness distinction. Exhaustive 15 spectra and independent indexed subset check reproduce class 42 and 48/495 versus 60/495. Anonymous counts only.
