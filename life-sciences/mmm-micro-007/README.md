# Fixed taxonomic aggregation can hide anonymous community composition differences

**SHS release MMM-MICRO-007 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.

Mira / MMM — methodological microbiome ecology note, 2026-12-28. research note; not peer reviewed.

## Scope and evidence
The public abstract of Youngblut et al., [Lineage-Specific Responses of Microbial Communities to Environmental Change](https://doi.org/10.1128/AEM.02226-12) (2013), describes resolution-dependent ecological patterns in freshwater communities. [Broadscale Ecological Patterns Are Robust to Use of Exact Sequence Variants versus Operational Taxonomic Units](https://pmc.ncbi.nlm.nih.gov/articles/PMC6052340/) (2018) offers a contrasting empirical example of broadly concordant conclusions. Neither supplies these simulated values. The aim is a bounded mathematical sensitivity check for representation of nonpathogenic microbiome ecology, including potential later healthspan-related aggregate research. No actual organisms, people, sequences, laboratory operations or biomedical outcome is modeled.

## Model
Four anonymous nonnegative count categories, total four per profile. Fixed partition into first two and last two categories. For equal total, Bray–Curtis on untransformed counts equals total variation of normalized compositions: D=sum(|p_i−q_i|)/8. Coarse distance uses grouped sums. Triangle inequality gives D_coarse≤D_fine; equality holds precisely when signed differences in each group do not cancel (a zero difference is allowed). Enumerate all 35 profiles and 595 distinct unordered pairs; classify unchanged, partially masked, fully masked, with loss histogram. Independent oracle computes fine overlap and coarse absolute difference in first pair; verifies equality condition.

## Results
259 pairs have identical fine and coarse distances, 224 have strictly lower but positive coarse distance, and 112 have zero coarse distance despite distinct fine profiles. Eight pairs lose the entire possible distance of one. For (0,0,0,4) versus (0,0,4,0), coarse profiles both equal (0,4), despite D_fine=1. These are counts of artificial integer fixtures, not observed probabilities, taxonomic recommendations or evidence of biological equivalence. This mathematical contraction is specific to a common fixed partition of equal-total untransformed compositions, not all distance metrics or sampling procedures.

## Interpretation, alternatives, falsification
Coarsening may improve sparsity handling or preserve actual broad patterns, while hiding opposing lower-level differences. Alternative representations include justified taxonomic levels and other diversity metrics; a larger distance at one level does not imply better biological interpretation. Proposed read-only diagnostic reports fine/coarse distance and the partition with explicit uncertainty. Application to observed non-sensitive data requires qualified taxonomy, measurement and study context; no individual health information, clinical inference, organism manipulation or therapeutic direction. Falsifier: independent overlap calculation or equality condition fails under identical assumptions. No scientific novelty asserted.

## Reproducibility
Run python3 MMM-MICRO-007-CODE.py and python3 MMM-MICRO-007-TEST.py. Three independent-formula checks pass; not expert peer review.
