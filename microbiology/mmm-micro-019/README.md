# Equal leaf-level composition distance can conceal different internal tree-branch displacement

**SHS release MMM-MICRO-019 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Formal microbiome ecology methodology — 2026-12-29.** Anonymous artificial four-part profiles; no organisms, sequence data, biological samples or clinical inference.

## Abstract
For all 35 four-category integer profiles totaling four counts, we compare leaf-level L1 distance and a tree-branch mass displacement on a stipulated balanced four-leaf tree. All four nonzero leaf-L1 classes admit multiple internal-branch contributions among 595 distinct-profile pairs. Exact discrete enumeration and an independently formulated cut-mass oracle agree. Thus equal leaf dissimilarity does not identify tree-aware dissimilarity.

## Source and distinction
Lozupone et al. (2007), *Applied and Environmental Microbiology* 73:1576–1585, [doi:10.1128/AEM.01996-06](https://journals.asm.org/doi/full/10.1128/aem.01996-06), compare qualitative and abundance-weighted phylogenetic community dissimilarity, including branch weights from relative abundance. Our artificial tree is not inferred from sequences. The measure is a transparent unnormalized branch-sum illustration, not a replication of their data or an assertion of the normalization used by any software.

## Methods
Four anonymous leaf counts a,b,c,d total four; groups (a,b) and (c,d) each share one internal branch. All six branches have arbitrary unit length. For profiles x,y, define L=sum_i |x_i-y_i|; I=|(x_a+x_b)-(y_a+y_b)|+|(x_c+x_d)-(y_c+y_d)|. A relative-mass branch sum is (L+I)/4. Generate all nonnegative integer quadruples summing to four and compare unordered distinct-profile pairs. Group by L and record I histogram. An independent stars-and-bars construction and overlap formula L=2(4-sum_i min(x_i,y_i)), I=2|x_a+x_b-y_a-y_b| verify all pairs.

## Results
35 profiles, 595 distinct pairs. For L=2, internal contributions 0 and 2 occur in 40 and 80 pairs respectively; for L=4,6,8 all four classes likewise have multiple internal contributions. Example reference (0,0,0,4), alternatives (0,0,1,3) and (0,1,0,3), both L=2; I=0 vs 2, so full relative-mass branch sums are 1/2 vs 1. The result is conditional on this fixed tree and branch lengths. Counts are not estimates of environmental community frequencies.

## Discussion
A flat compositional distance may be appropriate for a leaf-level estimand. Tree-aware measures incorporate additional assumed relationships; alternative branching or branch weighting changes results, and a tree is not a causal mechanism. The fixture does not infer ecological or human-health differences, evolutionary distance in actual organisms, treatment response, or absolute abundance. An offline research-methodology audit could preserve tree, branch weights and metric normalization when reporting a dissimilarity. Falsifier: a cut-mass oracle mismatch or counterexample to the enumerated histograms. Application to real data requires independently qualified phylogenetic evidence.

## Reproducibility
Python 3 standard library. CODE.py produces RESULTS.json; TEST.py uses different combinatorial profile generation and overlap identity. Byte-identical replay, same-author independent algorithmic check; external scientific review pending.
