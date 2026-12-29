# Pooled compositional stability can conceal matched local turnover

**SHS release MMM-MICRO-010 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Synthetic microbiome-methods note · version 0.1.1 · no organism or human data

## Background
Legendre (2019), A temporal beta-diversity index to identify sites that have changed in exceptional ways in space–time surveys, Ecology and Evolution 9:3500–3514, DOI 10.1002/ece3.4984 (https://onlinelibrary.wiley.com/doi/10.1002/ece3.4984), defines site-resolved temporal composition change. For anonymous nonpathogenic community-ecology methodology, compare local matched change with change after pooling. This is a constructed example of aggregation, not empirical microbiome evidence or a novel ecological theorem.

## Methods and results
Two anonymous two-category normalized compositions at each of two times, equal site weights. First-category fractions in {0,1/4,1/2,3/4,1}, remaining fraction fills the complement. Enumerate 625 equally enumerated configurations, not frequencies. Total-variation distance between two normalized binary compositions is absolute change in the first fraction. Compare mean local matched distance M=(|Δa|+|Δb|)/2 with pooled P=|Δa+Δb|/2. Triangle inequality gives P<=M, strictly when changes have opposite nonzero signs. Of 625 configurations, 200 have strict gaps; 85 show zero pooled change, of which 60 have positive local change. Maximum gap is 1 (opposite full category swaps in the two sites). Independent count: each grid increment i has multiplicity 5−|i| for i=-4..4; strict count 2(1+2+3+4)^2, zero-pool count sum of squares of multiplicities.

## Interpretations, assumptions, falsifier
Pooling can be appropriate for a pooled estimand; it does not establish local stability. Unequal or time-varying weights, missing matched sites, sampling variability, and category definitions alter interpretation. The example is distinct from taxonomic coarsening or cross-stratum treatment contrast because it compares paired temporal change with pooled temporal change. A falsifier is an exact fixture violating P<=M or the stated cardinalities under the stipulated weights. No taxon, pathogen, biological target, sampling or intervention protocol, health claim, or clinical advice. A generic read-only composition-summary checker could record estimand, distinct site IDs and weighting assumptions before interpreting existing aggregate data; no collection or deployment requested. Three oracle groups with exact rational arithmetic accompany this note.
