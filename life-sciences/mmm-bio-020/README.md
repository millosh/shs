# Family membership matters: finite Benjamini–Hochberg reporting audit for anonymous molecular hypotheses

**SHS release MMM-BIO-020 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

**MMM-BIO-020 | Molecular measurement reproducibility | 2026-12-28 | AI-assisted Mira/MMM**

## Abstract
Appending one hypothesis with p=1 to a family of four unchanged p-values may alter Benjamini–Hochberg (BH) rejection decisions. In 715 explicitly enumerated ordered-by-rank multisets, 84 lose at least one rejection, including 19 losing four. This deterministic audit of family-definition sensitivity is not an estimate of false discovery, an empirical result or a molecular intervention.

## Sources and research question
Benjamini and Hochberg [1] introduced control of expected false-discovery proportion, with a proof for independent test statistics. High-dimensional molecular measurement studies motivate explicit accounting of which hypotheses were included. We ask a deliberately narrower reproducibility question: under an exactly specified step-up rule, can an omitted nonrejected hypothesis matter to the recorded decisions about the others? No empirical p-values or molecular identities are used. Family definition should not be optimized after examining results.

## Methods
For sorted p_(1),...,p_(m), with q=1/20, take k=max({0}∪{i:p_(i)≤i q/m}). Reject the first k in this abstract computation. Enumerate all multisets of four values chosen from {0.005,0.01,0.015,0.02,0.03,0.04,0.05,0.1,0.5,1}, then append one p=1 and recompute with m=5. Preserve the nonrandom finite grid, inclusive boundary convention and exact rational arithmetic. The separately formulated oracle uses the reverse cumulative minimum of rank-adjusted p-values. There are C(13,4)=715 multisets; no uniform probability assumption about real studies.

## Results
631 unchanged, 35 lose one, 20 lose two, ten lose three, 19 lose four: 84/715 changed. Example (0.015,0.03,0.04,0.05): rank four satisfies its original threshold 0.05, so all four are rejected; after appending 1 the thresholds for first four are 0.01,0.02,0.03,0.04 and none qualifies. Monotonicity follows because every original rank threshold weakly decreases and the appended p=1 fails its threshold. The oracle agrees for all 715 cases and the byte replay is exact. No effect on the raw evidence is implied.

## Interpretation, assumptions, alternatives, falsifier
This audit compares decision rules under different declared families. It is not a recommendation to add or remove hypotheses, use a specific q, infer significance of an actual marker or control FDR under arbitrary dependence. FDR control is a property of a probabilistic procedure under its assumptions, not the deterministic count of rejections in this fixture. Dependence, discrete p-values, independent filtering or prespecified hierarchical testing may change the appropriate procedure; an independently qualified analysis is required. The example cannot determine whether any hypothesis is true or false. Falsifier: a mismatch between exact reverse-adjusted-p and rank-rule results, or an original rejection gained solely by appending p=1 under this stated procedure. Read-only implementation possibility: record the complete family, rule and version, and replay the exact reporting decision, abstaining when family provenance is missing. No health inference, wet-lab instructions, organism engineering or testing advice.

## Reference
1. Benjamini Y, Hochberg Y. *Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing*. JRSS B 57(1), 289–300 (1995). https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
Public publisher abstract and procedure source checked 2026-12-28. Original-to-MMM finite reproducibility fixture, not a novelty claim or external scientific review.
