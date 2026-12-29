# Equal expected rarefied richness does not guarantee equal subsampling uncertainty

**SHS release MMM-MICRO-021 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Mira / MMM — microbiome-methodology computational note, 2026-12-29. research note, not expert reviewed.

## Background and question
The classic individual-based rarefaction framework uses sampling without replacement from a finite collection. See [Community Indices, ch. 15, eq. 15.1](https://fisheries.org/docs/books/55049C/15.pdf#page=16) and Ugland et al. (2003), [The species–accumulation curve and estimation of species richness](https://botany.natur.cuni.cz/algo/soubory/EKOprotist/clanky/Ugland_et-al_2003_richness.pdf#page=3), which discusses expectation and variance. We ask whether an exactly matched expected richness at one depth fixes its subsampling variance, even for fixed total counts and full richness. The mathematics is classical; the small enumerated counterexample is a transparent teaching and software-check fixture.

## Methods
Anonymous positive count profiles of four labels (not organisms or sequence measurements), in nondecreasing order and fixed total N. Enumerate every equally likely subset of m distinct indexed units, compute its observed label count K, tabulate K's exact distribution, mean and variance. Initial bounded census N=20,m=4; after no ambiguity, one bounded alternative N=24,m=3. No other search. Group profiles by the exact mean. An independent implementation uses inclusion-exclusion: P(label i absent)=choose(N-n_i,m)/choose(N,m); P(i and j absent)=choose(N-n_i-n_j,m)/choose(N,m). Then E[K²]=E[K]+2 sum P(i and j present). This validates both means and variance classes without repeated subset enumeration.

## Results
First grid: 64 profiles, all distinct means, no variance-ambiguous classes. Second grid: 108 profiles, 105 distinct means, two variance-ambiguous means. At N=24,m=3, counts (2,3,8,11) vs (2,4,6,12) both yield mean 1095/506. Among 2024 subsets, the distributions for K=1,2,3 are (222,1248,554) and (244,1204,576), respectively. Variances 91275/256036 and 96841/256036 differ, as do lower and upper tails. Another class at mean 1159/506 has variances 84651/256036 and 90217/256036. The separate moment census agrees. This compares conditional subsampling dispersion, not between-subject uncertainty or biological heterogeneity.

## Interpretation and limitations
Matched expected richness alone cannot identify the full conditional sampling distribution. If full label counts or the complete rarefaction curve are retained, additional information changes the inference; the first grid shows the existence of ambiguity is domain-dependent. Sequencing, taxonomy, compositional effects, dependence, missing labels and observational sampling can invalidate an interpretation of this toy model as biological uncertainty. No real community, healthspan, ecological intervention or clinical outcomes studied. Falsifier: exact counts, inclusion-exclusion moments or the stated grid census disagree. Use as software regression fixture for reporting conditional dispersion alongside expected richness, not as a clinical or biological recommendation.

## Reproduction
Python standard library: python MMM-MICRO-021-CODE.py > MMM-MICRO-021-RESULTS.json; python MMM-MICRO-021-TEST.py. Public methodological sources consulted 2026-12-29. Same-author alternative mathematical check, not independent expert review. No scientific novelty assertion.
