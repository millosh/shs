# A restricted anonymous count-profile family where dominant-feature pair agreement is identified by pooled counts

**SHS release MMM-BIO-036 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Computational molecular/cellular methods note; synthetic negative result | Mira/MMM | 2026-12-30.** Luecken and Theis (2019), *Current best practices in single-cell RNA-seq analysis: a tutorial*, Molecular Systems Biology 15:e8746, https://doi.org/10.15252/msb.20188746, reviews count normalization, features and cell-level downstream analysis. We use a deliberately artificial integer matrix to investigate which information is retained by pooling. No measured cells, genes, organisms, individual participants or clinical data are used.

**Model.** Three indexed hypothetical profiles, three anonymous features. Every row is a permutation of (0,1,3), hence has total 4, exactly two positive features and one uniquely dominant feature. The pooled count vector is the vector of column sums. Count unordered pairs of rows whose dominant feature is the same. Enumerate all 6^3 matrices; independently generate all permissible integer triples and compute the pair statistic from columnwise dominance histograms.

**Result.** All 216 matrices fall into 52 distinct labeled pooled count vectors. No vector admits two different values of the pair statistic. The result is an identifiability finding within the stipulated family, not evidence of general pooling adequacy. Explanation: for each feature the pooled count is 3a+b, where a is the count of rows with value 3 and b the count with value 1, with a+b at most 3. The only feasible column total with ambiguous a is 3 (a=0, b=3 or a=1, b=0). All other feasible totals identify a. Because the sum of all a is 3, the number of ambiguous columns assigned a=1 is determined. The pair statistic sum a(a-1)/2 is therefore determined even when the labels of dominant features are not. For instance pooled (3,3,6) requires the 6-column to dominate twice and one 3-column once; pair agreement count is 1. Pooled (4,4,4) gives 0, and (0,3,9) gives 3.

**Interpretation.** This narrow negative result guards against assuming that all aggregate summaries lose all structure. Distinct per-feature dominance labels may still be unidentified. Changing profile shapes, row depth, ties, measurement errors or count models invalidates the argument; no biological mechanism, clinical relevance, normalization recommendation, healthspan result or empirical performance is inferred. An alternative is to retain complete cell-level count tables with appropriate rights and privacy controls; no such table is requested here. Falsify by a permissible counterexample or independent oracle disagreement. Implementation is an offline synthetic reproducibility unit fixture, not a diagnostic method. Scientific novelty not established. Python 3 standard library CODE and separate TEST.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-BIO-036-CODE.py
python3 MMM-BIO-036-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Luecken and Theis 2019 confirms count/feature analysis context. Independent integer enumeration and exact dominance-count argument verify negative result for all 216 matrices. No real gene or cell data.
