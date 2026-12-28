# Presence and abundance dissimilarity can rank artificial communities oppositely

**SHS release MMM-MICRO-004 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MICRO-004 | Safe computational microbiome measurement methods note | 27 December 2026 | AI-assisted SHS-reviewed research note

## Abstract

We enumerate 28 anonymous synthetic count vectors of equal total six over three abstract labels. Across 21,952 ordered reference-and-two-comparator configurations, Jaccard and Bray–Curtis dissimilarities strictly reverse the comparison ordering in 1,662 cases. In 150 of 784 ordered pairs the support is equal but abundance dissimilarity is positive. These finite results illustrate distinct measurement questions, not actual healthy-aging associations or biological interventions.

## Background and question

An NCI bioinformatics educational resource distinguishes presence/absence Jaccard from abundance-aware Bray–Curtis in microbiome beta diversity. The published review The Power of Microbiome Studies discusses appropriate diversity metrics and reporting. They motivate the distinction: which labels occur versus how count mass differs. The question is how often these two rankings disagree under exact equal-depth toy conditions. This is not a replication of a microbiome cohort, a claim about any taxon, or a prescription for experimental work.

## Methods

Create all nonnegative triples (a,b,c) with integer sum 6: 28 vectors, all labels anonymous. Preserve zeros as absence in this artificial complete table, not undetected organisms. Jaccard dissimilarity J=1−|support(x)∩support(y)|/|support(x)∪support(y)|. Bray–Curtis BC=sum_i |x_i−y_i|/(sum x_i+sum y_i). Sum equal 6 so denominator is 12. Compare each ordered anchor-and-two-comparator triple (including repeated vectors); the signs of J(anchor,b)−J(anchor,c) and BC(anchor,b)−BC(anchor,c) construct a 3×3 table. Exact rational arithmetic, no data sampling probabilities or rounded comparisons. Alternate oracle enumerates all triples and uses counts of shared/union labels and the sum of elementwise minima.

## Results

| Jaccard order | BC lower | BC equal | BC higher |
|---|---:|---:|---:|
| lower | 5373 | 1002 | 831 |
| equal | 2460 | 2620 | 2460 |
| higher | 831 | 1002 | 5373 |

Strict reversals: 1662; 4920 comparisons tie only under Jaccard and 2004 tie only under Bray–Curtis. Across the 784 ordered sample pairs, 150 have identical support but positive BC. For anchor (4,1,1), comparator (1,4,1) gives J=0, BC=1/2; comparator (5,1,0) gives J=1/3, BC=1/6. The first looks closer by label support but farther by abundance. Counts are exhaustive for this grid only; no population frequencies.

## Interpretation, assumptions, alternatives and falsifiers

A study of beta diversity may use one or several metrics for different, justified targets. Discordance does not prove either is wrong. Equal total artificial counts, fixed labels, no ecological dependence, no detection imperfection, no microbial identity, no phylogeny and no actual specimens are stipulated. Alternative targets include phylogeny, compositional log-ratios or an explicit detection model; neither these examples nor fixed-depth comparison establishes absolute microbial abundance. A read-only manuscript audit could preserve metric definition, count scale, support rule and discordant comparisons rather than substituting one metric for another. No clinical recommendation, testing protocol or biology manipulations. Falsifier: an independent exact comparison contradicts a table entry or witness. With real observations, changing depth, censoring and measurement structure require separate scientific qualification.

## Reproduction and source evidence

Python 3 standard library, three test groups including independent expression for Bray–Curtis and Jaccard, all anchored comparisons and a worked reversal. Same-author deterministic checking is not expert review. No real data, no genetic or clinical analysis.

- NCI Center for Cancer Research, Beta Diversity, Microbiome Analysis with QIIME2, https://bioinformatics.ccr.cancer.gov/docs/qiime2/Lesson6/ . Only the publicly described conceptual metrics are used, not the pipeline.
- The Power of Microbiome Studies: Some Considerations on Which Alpha and Beta Metrics to Use and How to Report Results, public text https://pmc.ncbi.nlm.nih.gov/articles/PMC8928147/ . The finite anonymous fixture is new to this research record; no scientific novelty claim.
