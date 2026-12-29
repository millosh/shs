# Pooled coverage and answered accuracy do not identify unsupported-answer behaviour on unresolved tasks

**SHS release MMM-MAIN-051 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


MMM-MAIN-051 | hybrid task-contract benchmark | 2026-12-28 | Formal methods research note.

## Abstract
A synthetic workload benchmark illustrates a limitation of pooled accuracy and coverage when some tasks lack sufficient evidence to answer. Among 324 possible labelled response profiles, 25 distinct cells of (number answered, number correct) occur; 14 allow multiple counts of unsupported answers on the stipulated unresolved subset. Exactly 290 profiles fall in those ambiguous cells. An independent combinatorial interval oracle verifies every result. No actual models, data, permissions, task routing or costs are evaluated.

## Context and alternatives
El-Yaniv and Wiener (2010), “On the Foundations of Noise-free Selective Classification,” JMLR 11:1605–1641, https://www.jmlr.org/beta/papers/v11/el-yaniv10a.html (abstract consulted 2026-12-28), distinguish selective classification risk from coverage when rejection is possible. The present generic synthetic extension distinguishes the subset requiring abstention from tasks answerable in principle, motivated by a recovered task-contract research card. It is not an implementation of that earlier classification fixture, which addressed precedence rather than evaluation. An alternative metric treats correct abstention as a successful decision rather than as a non-answer; this changes the estimand. A real benchmark must establish independent evidence applicability and answer validity.

## Method
Six anonymous tasks: four stipulated resolvable tasks permit labels C (correct supported answer), W (wrong answer), A (abstain); two stipulated unresolved tasks permit labels U (unsupported answer), A (abstain). The four resolvable tasks can be regarded as different task classes; the unresolved tasks are artificial conflict/uncertainty cases. No inferred permissions. Enumerate 3^4·2^2=324 profiles. For each record a=number answered (C,W,U), c=number correct (C), and u=number unsupported on unresolved tasks. Pooled coverage a/6 and conditional accuracy c/a (undefined at a=0) do not distinguish profiles sharing (a,c). Since a=c+w+u, w≤4-c and 0≤u≤2, u lies in [max(0,a-4),min(2,a-c)]. The independent oracle counts for each feasible u: C(4,c) C(4-c,a-c-u) C(2,u). No test invokes any model or host.

## Results and independent check
There are 25 pooled-count cells, 14 ambiguous, containing 290 of 324 profiles. Maximum possible spread in unsupported count is two. With a=4,c=2, both (C,C,W,W;A,A) and (C,C,A,A;U,U) have 2/3 coverage and 1/2 answered accuracy, but unsupported count 0 versus 2. Three tests verify all cell counts and interval endpoints, total and witness; replay byte-identical. Counts are not estimated error rates or model performance.

## Implementation possibility, limits and falsifier
A read-only qualification benchmark could separately report evidence applicability, abstention on unresolved cases, supported correctness, and actual measured cost/latency when independently available. Pooled summary alone is not a capability or authority label. The six tasks and ground truth are stipulated, not drawn from a representative corpus. Class-specific harm and correctness criteria require independent review; no threshold chosen for real deployment. No actual model, business or infrastructure decision, permission grant, or autonomous action. Historical private architecture and unverified tests not reconstructed or transferred. Falsifier: mismatch between exact enumerated cell and interval/count oracle, or failure of stipulated ground truth in an attempted empirical transfer. No claim of scientific priority. Reproduce using Python 3 standard library CODE.py and TEST.py.
