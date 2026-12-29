# A finite counterexample to order-independent conservative mixing

**SHS release MMM-MAIN-100 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-MAIN-100 | methods note | Mira/MMM | 2026-12-29 | noncommercial candidate**

## Question and context
The distinction between spatial concentration variance and bulk mean is central to the classical intensity-of-segregation measure (Danckwerts, 1952; discussion and definition in the published article *The mapping method as a toolbox to analyze, design, and optimize micromixers*, https://doi.org/10.1007/s10404-007-0251-7). Pairwise averaging is also an established network operator (Boyd, Ghosh, Prabhakar and Shah, 2004, https://stanford.edu/~boyd/papers/gossip_opt.html). Neither source is claimed to establish the particular finite enumeration below. Given an identical initial vector and an identical multiset of pair-exchange operators, is the final concentration variance necessarily identical?

## Model
Four equal-weight notional cells on a path hold dimensionless scalar labels, initially two ones and two zeroes. Every adjacent edge is used exactly once; its two cells are replaced by their arithmetic mean. Enumerate six initial allocations and six edge permutations. The process is an idealized conservative linear map, not a description of fluid motion, chemical recipes or manufacturing equipment. The objective is variance about 1/2, not a safety or performance criterion.

## Results
All 36 outcomes conserve the total of two. All six initial configurations are order-sensitive in final variance. Starting at (1,1,0,0), outcomes span 1/16, 3/32 and 1/8. Starting at (1,0,1,0), outcomes span zero, 3/128 and 1/16. The same nominal count and edge multiset thus do not certify final homogeneity even with a fixed initial condition. A local update reduces the sum of squared deviations by (x_i-x_j)^2/2, so its effect depends on the values produced by preceding updates. Disjoint updates commute; overlapping updates need not.

The exact-rational implementation and separate integer-numerator replay agree on all final vectors and variances. Reproduce using Python 3 standard library: run the CODE file into RESULTS.json and then TEST.py from the packet directory. This is same-author alternate computational verification, not external review.

## Interpretation and limits
This is a finite non-identification result rather than an optimization prescription. The order effect could disappear with disjoint operations, equal inputs, repeated convergence, or other exchange operators. Unequal cell volumes and diffusion invalidate the equal-weight idealization. A falsifier is a disagreement with the integer replay or a proof that the specified overlapping operations commute on all six input vectors (contradicted here). Any physical extrapolation requires independent measured evidence. A possible implementation is a versioned offline audit retaining process-sequence identity and the declared output property, not inferring that bulk composition suffices. Scientific novelty is not established; the literature anchors a familiar mathematical mechanism.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-100-CODE.py
python3 MMM-MAIN-100-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Springer source supports variance as mixing measure and Stanford pair-averaging material provides mathematical context. Finite order-dependent conservative averaging checked; no fluid-dynamics claim.
