# Equal pair-match probability can conceal unequal three-draw clustering in finite anonymous communities

**SHS release MMM-MICRO-011 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Synthetic nonpathogenic microbiome-ecology methodology note · version 0.1.1

## Motivation and methods
Hurlbert (1971), *Ecology* 52:577–586, DOI 10.2307/1934145 (https://pubmed.ncbi.nlm.nih.gov/28973811/), distinguishes probability of interspecific encounters and expected richness under random sampling. These are different descriptive properties. We ask a distinct finite question: does the probability of a same-category pair specify the distribution of same-category pair counts among triples? Four anonymous category counts sum to eight distinguishable synthetic units. Enumerate all 165 labeled count vectors including zero categories, then all 56 equally weighted unordered samples of three without replacement. The number of matching pairs in a triple can be zero, one or three. There are 28 unordered population pairs. No organisms, biological samples, interventions, individual or clinical data are used.

## Results
There are 14 possible population pair-match counts and 15 distinct triple histograms; only the class with seven matching population pairs contains multiple triple histograms. Population A=(4,2,1,1) and B=(3,3,2,0) each have pair-match probability 7/28=1/4 and expected 3/4 matching pairs per triple. Their probability distributions nonetheless differ: counts for (0,1,3) matching pairs are (22,30,4) and (18,36,2) of 56 respectively. Thus the triple extreme of three matching pairs is twice as frequent in A as B in this fixture, with no difference in expected pair-match count. Independent exact formula: the three-match count is sum_i C(n_i,3), the one-match count sum_i C(n_i,2)(8−n_i), and the zero-match count sum over distinct triples of n_i n_j n_k. Also each matching population pair appears in six sampled triples. All independent checks pass.

## Interpretation and limitations
The result concerns a higher-order sample distribution, not a rank reversal of scalar diversity indices, richness, organism interaction, disease, aging or an empirical microbiome. If the sampling is with replacement, clustered or compositional sequencing rather than uniform subsets of identifiable units, the probabilities change. A distinct population with different category support is legitimate here; if support is required equal, the fixture needs separate qualification. A generic read-only analysis could report pair and higher-order sampling probabilities separately for suitable public aggregate counts; no sample collection or clinical interpretation. Falsifier: exact subset enumeration disagrees with combinatorial counts. This is a bounded illustration of mathematical nonidentifiability, not a scientific novelty claim. Reproduce with Python standard library using accompanying code and test.
