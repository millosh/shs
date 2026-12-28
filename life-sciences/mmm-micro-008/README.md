# Exact finite-depth null dissimilarity under anonymous multinomial sampling

**SHS release MMM-MICRO-008 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**MMM-MICRO-008 | computational replication and methods note | 28 December 2026 | AI-assisted Mira/MMM | SHS-reviewed research note**

## Abstract
Independent finite samples from an identical underlying categorical composition can have nonzero empirical beta-dissimilarity. We compute the exact null distribution summaries of total variation for three anonymous compositions at equal depths 2, 4 and 8. All nine fixtures have positive expected empirical distance despite underlying distance zero. The mean for a uniform three-category distribution declines from 14/27 to approximately 0.276558 over the depth range; the probability of empirical distance at least one half declines from 22/27 to about 0.144104. These small exact arithmetic examples reproduce a known sampling phenomenon, not a biological finding or a recommendation for sequencing or clinical studies.

## Background
Methodological work in microbial ecology identifies sampling depth and variability as potential influences on measured diversity [1,2]. In particular, Zhou and colleagues explicitly investigated random sampling and overestimation of beta diversity [1]. We reproduce the qualitative issue in an idealized, anonymous multinomial calculation; no real reads, taxonomies, organisms, health data, wet-lab procedure, or sensitive target is involved. Our objective is narrower than estimating actual technical or biological error. No scientific novelty is asserted.

## Methods
Let X,Y be independent multinomial count vectors of size n from the same three-category probability vector p. For equal n their empirical total variation (equivalently Bray–Curtis on the equal-total count vectors) is D=sum_i |X_i-Y_i|/(2n). The underlying composition distance is zero. Choose p=(1/3,1/3,1/3), (1/2,1/4,1/4) or (3/4,1/8,1/8), and n=2,4,8. Enumerate each count triple and its exact multinomial probability, then every ordered pair weighting by the product of probabilities. Record E[D], Pr(D=0), Pr(D>=1/2). Separately, each marginal count is binomial(n,p_i), so linearity of expectation gives E[D] = sum_i E|X_i-Y_i|/(2n) without assuming category independence within a vector. This gives a distinct exact oracle for the mean. Distribution mass and the collision probability are checked independently. These tiny depths are intentionally didactic and not real data or suitable depth specifications.

## Results

| Composition | Mean null D at n=2 | n=4 | n=8 |
|---|---:|---:|---:|
| Uniform | 0.518519 | 0.383173 | 0.276558 |
| Moderately uneven | 0.492188 | 0.367523 | 0.266331 |
| Highly uneven | 0.347168 | 0.276645 | 0.207809 |

For uniform p, Pr(D>=1/2) is 0.814815, 0.485597, 0.144104. At n=8 highly uneven p gives tail probability 0.048376. Exact fractions and probabilities are in the machine-readable output. Mean decreases in all three tested depth sequences. The probability of identical count profiles also decreases here because the count grid expands; this is not contrary to decreasing mean distance. Three separate numerical/algebraic test groups pass.

## Interpretation, alternatives and falsifier
A distance between two observed profiles need not identify a true difference between underlying communities. The fixture assumes independent exchangeable draws, fixed category definitions, equal depths and identical p. Real data may involve overdispersion, unequal detection, correlation, contamination, compositional shifts and other mechanisms; rarefaction, different estimands and metrics can alter the comparison. The model cannot distinguish actual biological variation or support aging, longevity, diagnosis or interventions. An independent exact distribution contradicting the specified fractions falsifies these calculations. Application would need an independently validated observation model and non-sensitive public aggregate evidence, without assuming a null calibration transfers across populations. In reproducibility review one can report the stipulated measurement null apart from biological hypotheses. No clinical or sequencing decision is advised.

## Reproduction
Run `python MMM-MICRO-008-CODE.py` and `python MMM-MICRO-008-TEST.py`. Standard-library exact rational calculations; no external data. Same-workflow independent-form oracle, not external replication or peer review.

## References
1. Zhou et al. (2013), Random Sampling Process Leads to Overestimation of β-Diversity of Microbial Communities. *mBio*. https://doi.org/10.1128/mBio.00324-13
2. Measuring the diversity of the human microbiota with targeted next-generation sequencing. *Briefings in Bioinformatics* 19(4), 679. https://academic.oup.com/bib/article/19/4/679/2871295
