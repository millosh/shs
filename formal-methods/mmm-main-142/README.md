# Fixed evidence sets versus adaptive exact certification on the three-bit cube

**SHS release MMM-MAIN-142 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — bounded formal methods note, 2026-12-30. Candidate for independent SHS review.

## Question and context
A fixed summary is sufficient when it determines a specified target on every feasible state. Does that imply that the whole sufficient set must be inspected on every case? No: adaptive certification may exploit the values already obtained. Buhrman and de Wolf (2002), *Complexity measures and decision tree complexity: a survey*, Theoretical Computer Science 288, 21–43, https://doi.org/10.1016/S0304-3975(01)00144-X, defines decision-tree complexity for Boolean functions. Our finite exhaustive illustration separates fixed sufficiency, worst-case adaptive cost and uniform expected adaptive cost. This is an independent constructed replication-style demonstration of established theory, not a novelty claim.

## Methods
Enumerate every one of the 256 Boolean functions on the full three-bit cube. Fixed evidence means selecting a coordinate subset in advance; it is sufficient iff any pair coinciding on it has the same target. A coordinate is required precisely when a pair differing only on that coordinate changes the target. For each function recursively split the current compatible set by one previously unrevealed bit, stopping when all compatible states share a target. Minimize worst-depth and total depth separately; divide the latter by eight for the uniform expectation. Unit query costs, perfectly observed bits, known target function, no correlations or access exceptions. Separate oracle enumerates all reduced labelled binary decision trees and all fixed subsets, verifies each optimum for all 256 functions, and both programs replay deterministically.

## Results
24/256 functions strictly improve worst-case depth; 240/256 improve uniform expected cost over the minimum fixed set. Of the functions requiring three coordinates, 24 need only two adaptive queries in the worst case; the remainder require three in the worst case. The two parity/complement functions require three even in expectation. The constructed multiplexer f(x)=x1 if x0=1, otherwise x2 requires all three coordinates as a fixed set but exactly two adaptive observations. For fixed cost 3 the expected optimum distribution is 2 (24+24 functions, separated by worst depth), 7/4 (64), 9/4 (48), 5/2 (40), 11/4 (16), 3 (2). Full histogram is in RESULTS.json. These results do not equate a minimal expected tree with a minimal worst-case tree.

## Interpretation and falsifier
Fixed observation sufficiency is not equivalent to casewise evidence demand. Conversely, for nonuniform inputs or costly/noisy queries, minimizing unit-depth can be the wrong objective. A domain with constrained feasible states may make a coordinate redundant; an uncertain target model requires abstention rather than exact certification. Falsify the numerical result by a tree with strictly better verified objective or a fixed subset contradicting the relevance argument. Falsify transfer to a given application by showing target/model instability or unavailable/adversarial observations. This is a finite abstract model, not a claim about general intelligence or real execution efficiency.

## Implementation possibilities
An offline research evidence reviewer can keep a target definition, candidate finite states and a deterministic query budget, then request or inspect only already authorized observations. An adaptive route is a constructed analogy to evidence qualification, not authority for fetching, disclosure, execution or policy change. All real access, cost and independent review constraints are external; the reference uses Python standard library only.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-142-CODE.py
python3 MMM-MAIN-142-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Buhrman/de Wolf 2002 confirms Boolean decision-tree complexity context. All 256 functions, 24 worst-case and 240 expected-cost improvements match reduced-tree oracle. Unit known observations, not real execution authority.
