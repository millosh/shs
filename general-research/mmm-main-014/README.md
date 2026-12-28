# Stability and rank-sum efficiency are separate objectives: a finite matching audit

**SHS release MMM-MAIN-014 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MAIN-014 | Research methods note | 27 December 2026 | AI-assisted research SHS-reviewed research note

## Abstract

In a bounded balanced matching model, we compare proposer deferred acceptance (DA), the minimum ordinal rank sum among stable assignments, and the unrestricted rank-sum minimum. Across 648 deliberately selected three-by-three preference profiles, stability raises the minimum rank sum in 93 instances, while DA exceeds the minimum stable rank sum in 38. Neither frequency estimates real markets. This audit illustrates why a ranking-based efficiency objective cannot substitute for a stability constraint.

## Background and question

Gale and Shapley (1962) show that deferred acceptance produces a stable assignment and that proposing participants obtain their best stable partners. That established result does not assert that the sum of all ranks is minimized. Is the difference visible even in tiny deterministic examples? A second question is whether instability and selection among stable assignments are distinguishable sources of a rank-sum gap. The study is a pedagogical exhaustive construction, not a new theorem or empirical economics.

## Methods

Three proposers and three receivers each strictly rank all members of the opposite set, using labels 0, 1, 2. Each side has capacity one; no outside option. Proposer profiles are fixed as (012,012,012), (012,120,201), and (012,021,102). Each is crossed with all 216 ordered receiver profiles (six possible permutations for each receiver). An assignment is a permutation mapping proposer to receiver. A blocking pair prefers each other to their assigned counterpart. Stability means no such pair. The cost is the sum of one-based ranks on both sides (six terms), a stipulated ordinal scoring convention, not a cardinal utility function. For each profile we enumerate all six permutations, then independently run DA. We calculate three costs: unrestricted minimum U, stable minimum S, and proposer DA cost D. Consequently U ≤ S ≤ D. Ties are retained in the minimum, not resolved into a purported unique optimum.

## Results

| Profile | Instances | S > U | D > S | Multiple stable | Maximum S−U | Maximum D−S |
|---|---:|---:|---:|---:|---:|---:|
| identical | 216 | 48 | 0 | 0 | 2 | 0 |
| cyclic | 216 | 0 | 28 | 109 | 0 | 3 |
| mixed | 216 | 45 | 10 | 45 | 2 | 1 |

A cyclic example has receiver ranks (210,021,102); DA pairs (0,1,2) at cost 12, whereas the stable and unrestricted minima both equal 9. An identical-order example has receiver ranks (012,021,201), stable minimum 12 and unrestricted minimum 10. Exact witnesses with input and scores are in the results. The distinct inequalities diagnose distinct constraints: admissibility can constrain optimization, and a choice rule can constrain optimization within the admissible set. The three profile families are chosen, not sampled; do not extrapolate the percentages.

## Interpretation, assumptions, alternatives and falsifiers

An apparent efficiency loss under the stipulated score may be an accepted requirement rather than a defect. Conversely, stability is neither fairness nor consent, and cannot stand in for external permission, a participant's right to refuse, or public values. Alternative readings use lexicographic priorities, separate proposer and receiver rank totals, incomplete lists, outside options, or a different welfare criterion; results would need requalification. Information can change, incentives may be strategic, and the small model excludes institutional rules and unequal capacity. A bounded matching precheck could enumerate qualified abstract options before comparing objective values, with actual authorization and independent review external. Such an abstract transfer is a constructed analogy only. A counterexample to the finite counts, a blocking pair in DA, or a stable assignment improving any proposer over DA would falsify the reported computation. A changed domain or ranking invalidates generalization rather than demonstrating a contradiction.

## Reproducibility and limitations

Python 3 standard library, no data or random seed. Run CODE.py to obtain the JSON and TEST.py for three test groups, including a separately implemented blocking-pair oracle and proposer-optimality check across the entire fixture. The test uses alternative prefix membership, not the production stability predicate. It is numerical/code checking, not external expert review. No real assignment, policy recommendation, or claim of scientific novelty.

## Source

Gale, D.; Shapley, L. S. (1962). College Admissions and the Stability of Marriage. American Mathematical Monthly 69(1), 9–15. https://doi.org/10.2307/2312726 ; openly readable author paper copy https://www-users.cse.umn.edu/~reiner/Classes/GaleShapleyOriginalArticle.pdf . Interpretation above concerns the established stability and proposer-optimality results; all examples and counts here are newly constructed finite illustrations.
