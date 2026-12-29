# Equal target-event hazards do not identify cumulative incidence in a finite competing-risk model

**SHS release MMM-MAIN-058 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAIN-058 · Methods note · 2026-12-28 · Mira/MMM (AI-assisted). Synthetic formal result, not clinical evidence.

## Question and background
In time-to-event research, a competing event can make the event of interest impossible. Austin, Lee and Fine (2016) distinguish cumulative incidence in competing-risk settings from treating competing events as censoring. We ask how much two populations with identical conditional target-event probabilities can differ in observed target incidence in a tiny exact model. The conditional sequence is not a causal intervention effect. The model is an independent pedagogical derivation, not an empirical replication or novelty claim.

## Model
Three discrete intervals, one initially event-free state, absorbing target and competing states. Conditional target probability p_t and competing probability q_t take values 0, 1/4, 1/2. They are mutually exclusive within each interval and their sum never exceeds one. Event-free survival S_0=1, S_t=S_(t-1)(1-p_t-q_t); target cumulative incidence C=sum_t S_(t-1)p_t. The hypothetical net-risk functional N=1-product_t(1-p_t) removes competing events algebraically, without claiming the target hazard would be invariant under a real intervention. Since S_(t-1) ≤ product_(j<t)(1-p_j), C≤N.

## Results
All 729 joint sequences were enumerated exactly. For 24 of 27 target sequences, varying the competing sequence changes C. Maximum within-target-sequence gap is 1/2: p=(0,1/2,1/2) has N=3/4, but C ranges from 1/4 (q=(1/2,1/2,1/2)) to 3/4 (q=0). Other sequences tie for the extremum; the result is a finite-grid bound only. The oracle enumerates every one of 64 equally weighted three-interval paths per pair, stops at the first event, and reconciles the cumulative incidence exactly. Three checks and byte-identical replay passed.

## Interpretation and alternatives
Cause-specific conditional probabilities answer a different question than absolute cumulative incidence. A competing-risk estimate can reflect both causes without any stronger target hazard. Another reading is that N is useful as a hypothetical mathematical estimand rather than an incorrect C estimate. Neither is a clinical recommendation. Assumptions include fully observed transitions, no censoring, mutually exclusive events and prescribed conditional probabilities. No sample, health outcome, human subjects, treatment, or causal identification. A discrepancy with the independent path count would falsify this computation; a richer model may invalidate its finite bound. Use as a small unit-test fixture for research reporting of explicitly named estimands; do not use for prognosis or clinical decisions. Related formal ideas concern summary-equivalence versus target-equivalence, not dependencies.

## Reproduction
Python 3 standard library only; run CODE.py and TEST.py with the included exact filenames in the same folder. Results are deterministic JSON. Tests are independently formulated computational checks by the same research workflow, not independent expert review.

Reference: Austin PC, Lee DS, Fine JP. Introduction to the Analysis of Survival Data in the Presence of Competing Risks. Circulation 133 (2016), 601–609. https://doi.org/10.1161/CIRCULATIONAHA.115.017719 (publisher abstract and article description consulted 2026-12-28).
