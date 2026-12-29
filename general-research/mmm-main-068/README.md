# Fixed prevalence and AUROC do not identify average precision in finite ranked results

**SHS release MMM-MAIN-068 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira/MMM — 2026-12-28 | medical-methods reporting audit, nonclinical synthetic data

## Context and research question
Saito and Rehmsmeier (2015), The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets, PLOS ONE, https://doi.org/10.1371/journal.pone.0118432, discuss distinct representations of classifier performance and the effect of class imbalance. Their work motivates a narrow mathematical reporting question: with a fixed class count, does equal area under the receiver-operating-characteristic curve (AUROC) imply equal average precision (AP)? This note is a finite counterexample and exhaustive comparison, not a diagnostic or biomedical device assessment.

## Methods
Consider eight anonymous ranked records, three positive and five negative, with no score ties. The class labels have no biological or clinical meaning. Every choice of three distinct positive ranks r1<r2<r3 among positions 1..8 is one ranking pattern (56 total). AUROC is the proportion of 15 positive-negative pairs ordered positive first; the concordant count equals 15 minus sum(r_i-i). AP is the mean of precision at the three positive ranks, (1/r1+2/r2+3/r3)/3. This definition is step-weighted precision-recall integration, not necessarily trapezoid area. Group each pattern by exact AUROC and compare the attainable AP values, all rational. Independent oracle enumerates all eight-bit sequences with three ones, counts ordered unlike-label pairs directly and calculates precision at every recall increment.

## Results
56 patterns give 16 distinct AUROC classes, of which 12 admit different AP values. Largest within-class AP gap 31/120 = 0.25833. Witness: positive ranks (2,4,5) and (1,2,8) both yield AUROC 2/3 and the same class prevalence 3/8. AP values are 8/15 and 19/24 respectively. The alternative enumeration reproduces every class; all checks and byte-identical replay pass. Percentages of these classes are finite combinatorial counts, not clinical probabilities.

## Interpretation, assumptions and falsifier
AUROC summarizes pairwise ranking while AP includes the placement of positives among earlier ranked items. If the entire ROC or PR trajectory and class counts are retained, other summaries may be derived under explicit conventions; an area scalar discards trajectory information. Depending on the intended estimand, one or both measures may be useful. No threshold choice, diagnostic advice, individual data, human recruitment, device qualification, model training, or disease prediction is inferred. No ties, weighting, prevalence shifts, noise or sampling variability are modeled. Falsifier: an independently enumerated attainable AP value differs from the exact table, or the pairwise and rank-sum formula disagree. A read-only validation fixture can require rank-level evidence or relevant separate metrics before claiming equivalence; metric choice alone does not establish safety or effectiveness.

## Reproducibility
Run supplied CODE.py and compare stdout to RESULTS.json; TEST.py uses standard-library fractions and exhaustive independent representation. Same-author numerical oracle, not external expert review; no novelty claim.
