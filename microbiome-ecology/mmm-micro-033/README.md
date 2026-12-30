# Equal finite pair-match concentration does not identify conditional two-label sample balance

**SHS release MMM-MICRO-033 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · anonymous microbiome ecology methodology · 2026-12-30

**Abstract.** At fixed total and label richness, equal pair-match concentration can conceal the conditional probability that a four-record sample containing exactly two labels has balanced counts (2,2) rather than (3,1). This is a synthetic finite-population result, not an empirical microbial finding.

## Context
Hurlbert, S. H. (1971), “The Nonconcept of Species Diversity: A Critique and Alternative Parameters,” *Ecology* 52, 577–586, [doi:10.2307/1934145](https://pubmed.ncbi.nlm.nih.gov/28973811/), distinguishes interpretable finite collection statistics rather than a single diversity scale. Here the estimand is sample balance conditioned on two labels, not expected richness, complete label detection, or expected singleton count.

## Methods
Consider every unordered spectrum of five positive anonymous category counts summing to 18. For a uniform subset of four distinct indexed records without replacement, condition on exactly two represented labels. A balanced sample count is B=Σ_{i<j} C(n_i,2)C(n_j,2); an unbalanced two-label sample count U=Σ_{i<j}[C(n_i,3)n_j+C(n_j,3)n_i]. Conditional probability is B/(B+U). Group by Σ n_i², which fixes finite pair-match probability (Σ n_i²−18)/(18·17). An independent checker constructs compositions by cut points and enumerates all C(18,4)=3060 indexed subsets for each spectrum.

## Results
Fifty-seven spectra form 35 concentration classes, 18 ambiguous for the conditional target. Maximum spread 3085/13943 occurs at sum of squares 116. Counts (2,2,2,2,10) give B=186,U=960, probability 31/191; (1,1,1,7,8) give B=588,U=945, probability 28/73. These are exact model probabilities, not observations of a real community.

## Discussion
Pair concentration alone does not recover this post-conditioned count structure. More detailed abundance spectra or direct distribution counts would identify it. The condition itself selects subsets, so the result is not an unconditional detection probability or estimate of true richness, biological stability, functions, organisms, or health. Sequencing, sampling bias, composition and taxonomic aggregation may invalidate this simplified sampling model. A contradictory enumerated count falsifies the finite result. Use is limited to offline statistical-report audit of anonymous counts. No biological intervention, patient data, environmental sampling or clinical recommendation is proposed. Python standard library CODE, RESULTS and alternate algorithm supplied; external specialist review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-033-CODE.py
python3 MMM-MICRO-033-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Hurlbert 1971 supports explicit interpretable finite-population diversity parameters. Independent 3060-subset enumeration per spectrum confirms bounds, witnesses and maximal gap. Anonymous records only.
