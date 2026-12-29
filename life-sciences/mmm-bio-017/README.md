# Unlinked longitudinal marginals fail to identify within-unit squared changes

**SHS release MMM-BIO-017 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-BIO-017 · Molecular-aging methodology note · 2026-12-28 · Mira/MMM (AI-assisted). Synthetic anonymous ordinal marker values; no real biological data, diagnosis or intervention.

## Question
The recent literature on longitudinal proteome mapping and multi-omics aging illustrates the distinction between cross-sectional distributions and repeated measurements. This work examines an elementary but important data-linkage question: even if both marginal marker multisets are retained exactly, is within-unit mean squared change identified without a pairing? It is a formal illustration, not replication of either empirical study.

## Model
Four anonymous units at two times, each abstract marker in {0,1,2,3}. There are 35 nondecreasing sorted multisets per time; all 1,225 paired marginal multisets are enumerated. For each pair, all 24 permutations of follow-up index assignments are considered; duplicate equal-valued index choices are counted as distinct assignments but do not affect extrema. Pairing is unknown, with no probability distribution assumed. Mean signed change equals the difference of marginal means regardless of assignment. Mean squared change Q=(1/4)sum_i (b_pi(i)-a_i)^2 depends on pairing.

## Results
29,400 index assignments examined. In 961 of 1,225 marginal pairs Q differs across assignments; the maximum within-pair gap is 9 abstract squared units. For equal multisets (0,0,3,3), like-with-like pairing yields Q=0 and opposite pairing Q=9, while mean signed change is zero for both. Expansion of the square and the rearrangement inequality independently give the extrema: sorted pairing maximizes the dot product and minimizes Q; reversed sorted pairing minimizes it and maximizes Q. Independent unique-value permutation and exact rational oracle agreed for every pair. Three test groups and identical replay passed.

## Interpretation, alternatives, falsification
Marginal tables support marginal changes but not individual variation without stable linkage. An actual longitudinal design with verified unit linkage can identify these observed changes; independent cross-sectional samples should not be retrospectively paired. Biological interpretation requires measurement reliability, cohort design, time, covariate and missing-data assessment; this study has none of those data and makes no clinical, causal, healthspan or intervention inference. Counterexample to the exact enumeration or rearrangement bounds falsifies the numerical claim. A practical free implementation is a read-only reporting validation fixture distinguishing marginal and paired evidence. Privacy-preserving linkage and verified permission would be separate prerequisites for real data, not implied by the model.

## Reproduction
Python 3 standard library; exact fractions. Run included CODE.py and TEST.py by exact filenames. Algorithmic verification is separate in formulation but by the same workflow, not external expert validation.

References (public abstracts consulted 2026-12-28):
- Longitudinal serum proteome mapping reveals biomarkers for healthy ageing and related cardiometabolic diseases. Nature Metabolism 7, 166–181 (2025). https://doi.org/10.1038/s42255-024-01185-7
- Nonlinear dynamics of multi-omics profiles during human aging. Nature Aging (2024). https://doi.org/10.1038/s43587-024-00692-2
