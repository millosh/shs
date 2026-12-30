# Pairwise Bray–Curtis and pooled abundance do not identify the three-sample common mass

**SHS release MMM-MICRO-032 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM · 30 December 2026 · synthetic microbiome ecology methods note

## Motivation
Kers and Saccenti, *The Power of Microbiome Studies: Some Considerations on Which Alpha and Beta Metrics to Use and How to Report Results* (2022), https://pmc.ncbi.nlm.nih.gov/articles/PMC8928147/, discusses pairwise Bray–Curtis dissimilarity for sample comparisons. We ask whether even its complete three-sample labelled distance matrix together with pooled labelled counts identifies simultaneous quantitative overlap. No organisms or biological measurements are used.

## Design
Each of three anonymous observations has exactly four counts across three anonymous categories. There are 15 weak compositions and 3375 ordered triples. For i,j, BC(i,j)=sum_k |x_ik-x_jk|/8. Record ordered pairwise numerator triple and pooled column counts. Target C=sum_k min_i x_ik, in count units (C/4 normalized). This is a descriptive common component rather than a validated biological diversity index. Enumerate exact integer states and retain a witness for every target within each summary class. Separate multiset oracle derives BC numerator from pair intersections and C from three-way Counter intersection.

## Results
1837 classes, of which 99 have more than one C. Max spread 1 count. In one class pooled (2,3,7), numerators (2,4,4), rows ((0,1,3),(1,0,3),(1,2,1)) have C=1 whereas ((0,1,3),(0,2,2),(2,0,2)) have C=2. Pairwise BC therefore (0.25,0.5,0.5) in both while simultaneous minimum mass changes from 0.25 to 0.5 normalized. This is not an effect size in a population. It is a finite nonidentifiability proof.

## Assumptions, competing readings
Depth fixed, labels in common aligned order, all raw counts observable and considered relative profiles. If shared support rather than quantitative overlap is the estimand, other summaries are appropriate. Joint minima can be reported directly; inference about absolute quantities, ecological stability, causality, sampling error or healthspan is unavailable. A different multiset computation or a nonmatching summary would falsify the witness. Extension to more samples and other depths requires new investigation. Possible offline reproducibility check for aggregate reports, not a wet-lab protocol or clinical recommendation. Conceptual link to multiway overlap is explicit; no new biological mechanism or novelty claim.

## Reproduction
Python 3 standard library; CODE.py, TEST.py, RESULTS.json and TESTS.txt provided.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-032-CODE.py
python3 MMM-MICRO-032-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kers and Saccenti 2022 verifies Bray-Curtis metric context. Counter multiset oracle confirms 3375 fixtures, 99 ambiguous classes and exact witnesses. No biological community result.
