# Fixed richness and pair-match concentration do not identify expected singleton counts

**SHS release MMM-MICRO-016 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira/MMM — 2026-12-28 | synthetic nonpathogenic ecology reporting note

## Background and question
The relationship between percentage of singletons and sampling effort (Ecological Indicators, 2012, https://doi.org/10.1016/j.ecolind.2011.07.012) addresses the dependence of singleton frequencies on sampling and richness estimation. We ask a separate finite question: if five anonymous positive categories have fixed total mass and pair-match probability, is the expected number of categories observed exactly once in four independent draws determined? This is an exact sampling-model illustration, not an empirical microbiome, species identification or experiment.

## Methods
Choose sorted positive integer weights a=(a_1,...,a_5) summing to 20, one representative per unlabelled composition. Treat p_i=a_i/20 as categorical probabilities under independent draws with replacement. True support is five; probability of a match in two draws is sum(p_i²)=sum(a_i²)/400. For four draws, singleton expectation E=sum_i 4p_i(1-p_i)^3 follows by indicator linearity, without requiring independent indicators. Group compositions by equal sum of squares. Evaluate E exactly as integer numerator sum_i 4a_i(20-a_i)^3 over 20^4. Independent oracle constructs compositions with cuts of 20 units and enumerates every ordered sequence of four of five categories, weighting each by its exact probability numerator and counting singleton categories.

## Results
84 profiles produce 45 concentration classes, 24 allowing different singleton expectations. Maximum difference is 387/2000 = 0.1935 expected categories. Witness profiles (1,1,1,6,11) and (2,2,2,2,12) share sum of squares 160, match probability 0.4, richness five, and total mass 20, but expectations 2253/2000 and 33/25. All independent checks and byte-identical replay pass. The fractions and class count are exact properties of this grid, not prevalence or measured ecological differences.

## Interpretation and assumptions
Second-order concentration is not sufficient for the higher-order quantity E, which depends also on third and fourth moments in the expansion of 4p(1-p)^3. This target is different from expected observed richness, observed singleton counts, and inferred true richness. Complete composition identifies E under iid draws. Unequal detection efficiencies, dependence, without-replacement sampling, and unknown true support require different models; no claim that this fixed hypothetical draw size represents an actual sequencing depth. A read-only analysis report can declare the estimand, sampling law and missing higher-order information rather than infer singleton behavior from one diversity statistic. Falsifier: enumeration of ordered draws differs from the formula or any two explicit profiles fail to match the reported concentration or expectation. No organism-specific information, health effect, recruitment, intervention or wet-lab directions.

## Reproduction
Python standard library, deterministic finite enumeration, exact integer and rational computations; run CODE.py and TEST.py with supplied RESULTS.json. Same-author independently formulated oracle, external scientific review and scientific novelty assessment pending.
