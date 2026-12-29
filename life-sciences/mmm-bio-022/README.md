# Two-step return probabilities do not identify stationary circulation in a finite stochastic-state model

**SHS release MMM-BIO-022 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Computational methods note, 2026-12-29.** Anonymous synthetic states, not actual molecular measurements.

## Background and interpretation
Stochastic models of biomolecular systems distinguish stationarity from detailed balance: a stationary distribution can coexist with nonzero net pairwise probability currents. See Thomas Ouldridge, *Principles of Biomolecular Systems*, chapter 4, [public course notes](https://www.imperial.ac.uk/media/imperial-college/research-centres-and-groups/principles-of-biomolecular-systems/ouldridge_notes_2018_2019.pdf), and [Entropy 21(9), 884](https://www.mdpi.com/1099-4300/21/9/884). We ask whether a full labeled vector of two-step return probabilities distinguishes reversibility in one explicitly restricted finite family. This is an illustrative identifiability result, not a claim of novelty or a replication of biological measurements.

## Methods
Let P=M/4, for a nonnegative integer 4×4 matrix M with all row and column sums 4 and all diagonal entries 2. The uniform distribution π=1/4 is stationary (not necessarily unique). Group by the labeled vector diag(M²), whose entries divided by 16 equal two-step return probabilities. Define C=sum over i<j of |Mij−Mji|; C/16 is the sum of absolute unordered stationary probability current magnitudes per step. C=0 exactly when detailed balance holds for this π. Enumerate all rows with off-diagonal sum 2 and retain column-balanced matrices. Independent verification uses sequential column-capacity recursion and full class histograms.

## Results
42 matrices form 10 classes. Exactly one class contains multiple C values, and it mixes reversible and nonreversible matrices: diag(M²)=(6,6,6,6), with 3 matrices of C=0 and 12 of C=4. The results file supplies a pair of matrices sharing these returns and stationary distribution, with currents 0 and 1/4. Both witness matrices have connected directed transition graphs; their self-transitions ensure aperiodicity. Different current values are not sampling noise.

## Alternatives, limits and falsifier
The imposed integer grid, fixed diagonals, doubly stochastic assumption and discrete time substantially constrain the result. Full transition observations would distinguish the matrices; additional lagged summaries may help but are not evaluated. C is a probability-current statistic, not physical energy, entropy production, reaction flux or an aging biomarker. The model is not a mechanism for any specific organism, cell, protein, disease, treatment or healthspan outcome. A potential research use is a synthetic benchmark for inference methods which distinguish equilibrium-compatible and nonequilibrium-compatible observations. Falsifier: independently generated matrices or class histograms differ, or the two witnesses do not satisfy the observations. No wet-lab, intervention or actionable medical inference.

## Reproducibility
Python 3 standard library scripts, integer arithmetic and exact class counts; same-author independent enumeration oracle, external scientific review pending. No source data distributed.
