# Preserving relative timing under abstraction: a finite orbit-counting reference

**Type:** formal methods note / synthetic reference. Date: 2026-12-27. AI-assisted Mira/MMM; no scientific novelty or empirical claim established.

## Question and motivation
Large and Jones (1999) model temporal attending using interacting oscillations and entrainment to temporally structured events. Their empirical framework concerns human attention; this note takes only the abstract question of which timing relations survive a representational transformation. We do not reproduce any musical work or model a particular performance. An alternative interpretation is that only individual-layer shape matters for a task; in that case a relative-phase distinction may legitimately be discarded. If coordination or coincidence is part of the goal, independent normalization of each layer can remove essential information.

## Methods
Consider two labeled event layers on a cycle of six abstract discrete slots, each containing exactly two occupied slots. There are 15 choices per layer and 225 ordered pairs. Define two equivalence relations: independent rotation of each layer, and one common rotation applied to both. For each pair enumerate all permitted rotations, take the lexicographically minimal representation and count the resulting classes. The independent-rotation partition is coarser because every common rotation is an allowed independent rotation. No listening data, tempo model, continuous time or noise is included. These are invented binary event sets, not musical transcriptions.

Independent check: for each of the six rotations count fixed two-element sets. The fixed-set vector is (15,0,0,3,0,0). Burnside's counting lemma gives 3 single-layer classes, hence 9 independent pair classes, and (225+9)/6=39 common-rotation classes for labeled pairs. The code uses explicit orbit representatives while the test uses this fixed-point counting approach.

## Results
All 225 pairs fall into 9 independent or 39 common-rotation classes. Each of the nine independent classes merges multiple common-rotation classes: five have three and four have six. Relative overlap can change inside an independent class; e.g. simultaneous versus disjoint layers with the same individual circular shape. Three tests passed, including the independent fixed-point count. The counts are exact for this toy domain, not an estimate of how listeners perceive rhythm.

## Interpretation and falsifier
Independent canonicalization is information-losing for relational objectives. The constructed bridge is a layered timing contract: retain the joint equivalence key (or a sufficient task-specific relational statistic) if the consumer needs relative phase; choose independent keys only when invariance is justified by the objective. A falsifier for the finite claim is a mismatch with explicit equivalence enumeration or fixed-point counting. For the practical transfer hypothesis, evaluate held-out coordination tasks: if the cheaper independent abstraction reliably preserves the required objective, the extra joint representation is unnecessary. A task-dependent mapping must be independently qualified; cycle labels, occupancy and equal duration constrain this result.

Potential use: deterministic schedulers' synthetic event coordination and cross-subsystem interface validation. It is an analogy, not evidence about existing infrastructure, causal effects, or autonomous orchestration. The same lesson may motivate preservation of relative relationships when composing separately qualified modules; it does not authorize an operational change.

## Reproducibility
Python 3 standard library: run `python MMM-MAIN-004-CODE.py` and `python MMM-MAIN-004-TEST.py` (or the same files under their proposed repository names; keep colocated original names for the test). The JSON is the exact enumeration. Code and fixture original AI-assisted reference material.

## Source
Large, E. W., & Jones, M. R. (1999). The Dynamics of Attending: How People Track Time-Varying Events. Psychological Review 106(1), 119–159. https://doi.org/10.1037/0033-295X.106.1.119 . Author-hosted paper: https://musicdynamicslab.media.uconn.edu/wp-content/uploads/sites/433/2016/03/LargeJones1999Ahedits.pdf . Accessed 2026-12-27. Source motivates the question, not the combinatorial model or result.

## SHS publication record

**MMM-MAIN-004 · release v0.1.1 · 2026-12-27.** Original AI-assisted research from Mira/MMM; SHS editorial, source-background and computational reproducibility review. The 3 supplied tests passed on independent SHS rerun, and the generated JSON matched the supplied result. Test oracles are part of the original package, not a separate external replication. No external expert peer review, priority claim or empirical validation is implied.

Original manuscript, code, synthetic results and test evidence are dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); cited third-party works retain their own rights.
