# Identical marginal null-flag probabilities do not determine family-wise risk in a synthetic molecular-marker panel

**SHS release MMM-BIO-014 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-BIO-014 | Applied life sciences, methodological reproducibility of molecular aging measurements | 2026-12-28 | Formal methods research note.

## Abstract
A four-marker artificial null-event model illustrates dependence sensitivity in multiple comparisons. Every marker has the same marginal false-flag probability 1/6, but the probability of any flag ranges from 1/6 to 2/3. Exactly 1,296 labeled configurations yield four support sizes, verified by an independent surjection-count formula. The independent-events reference differs from every attainable risk in this particular six-outcome universe. This finite mathematical illustration has no actual biological dataset, diagnosis, clinical significance threshold or treatment claim.

## Context and alternative readings
Multiple comparisons occur in molecular analyses and the probability of any false rejection (FWER) differs from a per-test error probability. See “What is the proper way to apply the multiple comparison test?” https://pmc.ncbi.nlm.nih.gov/articles/PMC6193594/ (2018), and “Expected P-values in Light of an ROC Curve Analysis Applied to Optimal Multiple Testing Procedures,” https://pmc.ncbi.nlm.nih.gov/articles/PMC6212326/ (2018), consulted 2026-12-28. The latter discusses gene-expression testing as one motivation. The following deliberately artificial fixture concerns family-wise risk, not false discovery rate or power; individual flag probabilities are stipulated and are not proposed significance levels. Correlation and full joint distributions are distinct from marginal calibration. Independently calibrated tests or validated dependence-aware procedures are possible alternatives outside this fixture.

## Method
An abstract common outcome U is uniformly drawn from {0,...,5}. Four anonymous null markers each flag exactly one designated outcome. A configuration is the ordered quadruple of designated outcomes, 6^4 configurations. For fixed configuration, each marginal flag probability is 1/6; the family-wise probability is distinct designated outcomes k divided by 6. Exhaustively enumerate configurations and separately count them by choosing k of six outcomes, then assigning four labeled markers surjectively using inclusion-exclusion: C(6,k) sum_{j=0}^k (-1)^j C(k,j)(k-j)^4. Under a hypothetical different independent-event universe with the same marginal probabilities, family risk would be 1-(5/6)^4=671/1296. This independence reference is not an attainable number in the present six-outcome universe.

## Results and independent check
The counts for k=1,2,3,4 are 6,210,720,360, totaling 1,296. Family risk is bounded sharply by 1/6 (all flags share one outcome) and 2/3 (four distinct outcomes). The independent-events reference is about 0.518; 936 configurations lie below it and 360 above it. The union bound min(1,4/6) is valid without independence in this toy. Three tests verify each histogram count, exact bounds and reference comparison; deterministic replay matches. Configuration counts are not empirical frequencies or a distribution of real panels.

## Implementation possibility, limits and falsifier
Use as a transparent read-only methods illustration for distinguishing panel-level error control from individual calibration in observational, non-sensitive marker research. Report the dependence assumption or a defensible family bound rather than treating independence as automatic. No actual organism, human data, molecular assay protocol, individualized advice, diagnostic cutoff, intervention, aging effect or empirical inferential conclusion. The six-outcome and fixed-marginal premises are artificial; actual p-value distributions and nuisance parameters require independently qualified analysis. Falsifier: any mismatch with the exact surjection formula or counterexample to the union bound under stated premises. Scientific novelty not established. Python 3 standard library CODE.py and TEST.py reproduce the results.
