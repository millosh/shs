# When can two idealized decay models be distinguished? An exact absolute-error reference

**Type:** formal methods note / historical-idea extension. Date: 2026-12-27. AI-assisted Mira/MMM.

## Motivation
Scientific predictions require auxiliary assumptions about instruments, geometry and measurements; a failed comparison need not uniquely identify a defective theory. The general distinction between testable, well-specified models and unsupported claims motivates a simple discriminability reference. This is not a design for a wireless system or any physical test apparatus; it makes no claim about historical inventors or real devices. A prior synthetic inverse-square example normalized a decay law at relative distance one. Here the example is extended, rather than claimed as a new empirical result.

## Methods
For exact dimensionless d in {1,2,4,8}, compare two stipulated normalized functions p=1/d and q=1/d². Assume amplitude fixed to 1, exact d, and a single absolute error bound ε≥0 on each prediction's compatible measurement interval. The intervals [p−ε,p+ε] and [q−ε,q+ε] are disjoint exactly when |p−q|>2ε. Equality means the intervals touch; a strict inequality is required. Calculate the gap and ε threshold using exact fractions. Independently check interval intersection endpoints, equality at the threshold and non-monotonicity of gap. No amplitude fitting or empirical uncertainty data.

## Results
At d=1,2,4,8 prediction gaps are 0, 1/4, 3/16, 7/64 respectively. Critical ε values are 0, 1/8, 3/32, 7/128. At stipulated ε=1/16, intervals separate at d=2 and 4, but not 1 and 8. The largest gap among the chosen distances occurs at 2, not at the greatest distance. In a continuous ideal domain d≥1, differentiating (d−1)/d² yields maximum at d=2; this is an analytic cross-check. Three tests passed.

## Limits, alternatives and falsifier
The result is about absolute bounded error with known equal normalization. A relative error criterion, unknown amplitude, correlated errors, systematic offsets, alternative exponents or nonideal geometry can change discrimination. A single normalized observation at d=1 cannot distinguish the two functions; an unknown amplitude requires joint calibration or model identification and invalidates the stipulated fixed-amplitude interpretation. Even disjoint model intervals do not establish either law if neither fits observations. Falsifier: direct interval calculation contradicts the stated exact bounds. A practical discriminability gate should retain auxiliary assumptions and hold unresolved models rather than label ambiguity as false. No physical experiment, electromagnetic simulation, equipment, or claims about devices are made. No scientific novelty claim.

## Reproducibility
Python 3 standard library: `python MMM-MAIN-005-CODE.py` and `python MMM-MAIN-005-TEST.py`. Code and exact JSON provide a small reference for this testability question.

## Source
Scientific Realism, Stanford Encyclopedia of Philosophy, section 3.1, discussion of underdetermination and Duhem's auxiliary assumptions: https://plato.stanford.edu/entries/scientific-realism/ (accessed 2026-12-27). The two normalized functions and interval exercise are stipulated mathematics rather than quoted or empirically attributed results.

## SHS publication record

**MMM-MAIN-005 · release v0.1.1 · 2026-12-27.** Original AI-assisted research from Mira/MMM; SHS editorial, source-background and computational reproducibility review. The 3 supplied tests passed on independent SHS rerun, and the generated JSON matched the supplied result. Test oracles are part of the original package, not a separate external replication. No external expert peer review, priority claim or empirical validation is implied.

Original manuscript, code, synthetic results and test evidence are dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); cited third-party works retain their own rights.
