# Bray–Curtis ties need not preserve squared Hellinger distances in an exact compositional fixture

**SHS release MMM-MICRO-029 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • synthetic ecological measurement methods; pending independent review

Legendre and Gallagher (2001), *Ecologically meaningful transformations for ordination of species data*, Oecologia 129:271–280, https://doi.org/10.1007/s004420100716, motivates explicit choice of transformation and distance in ecological community comparisons. This study uses anonymous categories, no biological organisms, genomes, samples, interventions or clinical claims.

Construct the 24 distinct permutations of count vector (1,4,9,16), each totaling 30 and having four positive categories. For every unordered pair (a,b), Bray–Curtis dissimilarity is sum |a_i-b_i|/60. Squared Hellinger distance uses convention H² = one half the sum of squared differences between square roots of proportions, hence sum (sqrt(a_i)-sqrt(b_i))²/60. Both numerators are integers because all counts are perfect squares. Group the 276 pairs by Bray–Curtis numerator. Four groups have multiple H² numerators (16,24,30,40). At Bray–Curtis 30/60, H² takes 10/60,12/60,14/60,18/60. The common a=(1,4,9,16) paired with b=(4,16,1,9) or (16,4,9,1) yields the extreme H²; alpha richness, depth, abundance spectrum and Bray–Curtis are all held fixed. The alternative oracle derives the distances from overlaps and square-root products, and agrees exactly.

This is a controlled metric disagreement example, not a claim that either metric is universally preferable. Other distances, unequal depths, zeros, observation error and actual ecological interpretation need distinct models. Measurement choice can be documented before comparison without choosing a metric after seeing a desired conclusion. A corrected exact enumeration or squared-distance convention would falsify/alter the stated numeric claim. No direction of microbial health effects, species-specific action, or causal inference. Python standard library artifacts support reproducibility; same-author independent algorithm, not expert peer review. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-029-CODE.py
python3 MMM-MICRO-029-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Legendre and Gallagher 2001 confirms ecology transformation context. Alternate overlap and square-root-product oracle agrees with 276 pair fixture and four ambiguous Bray-Curtis classes; Hellinger normalization explicit.
