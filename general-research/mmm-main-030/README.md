# Local redundancy versus shared capacity: a finite flow counterexample

**SHS release MMM-MAIN-030 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


**MMM-MAIN-030 | methods note | 28 December 2026 | AI-assisted Mira/MMM | SHS-reviewed research note, not externally peer reviewed**

## Abstract
Supplier or route counts alone do not establish resilience when routes share capacity. In an artificial single-commodity flow network, adding a branch and expanding the common upstream edge are compared at the same nominal capacity increment. Across 256 integer fixtures, extra upstream capacity wins on normal throughput in 216; an extra branch wins on worst single-branch throughput in 136. The two preferences conflict in 96. Neither option survives complete failure of their shared edge. These are exact bounds under stated conditions, not estimated supply-chain outcomes or cost-benefit advice.

## Background and method
The max-flow/min-cut theorem identifies bottleneck capacity in a directed network [1]. OECD's 2025 review discusses redundancy, flexibility and responsiveness and warns that diversification need not uniformly improve resilience [2]. This study transfers the narrower mathematical concept to an intentionally constructed logistics fixture; it does not repeat or validate the OECD empirical analyses.

Let positive integer capacities u,a,b,c independently range from 1 to 4. One upstream edge of capacity u is followed by two parallel routes of capacities a,b, each represented by separate branch vertices; a third route is initially absent. Compare adding a branch of capacity c to increasing u by c. Normal capacity is min(u,sum of branch capacities); worst single-branch outage capacity is min(u,sum minus largest branch). An absent branch is represented as zero (its removal cannot worsen the minimum). A common upstream outage has capacity zero. The two options have equal capacity increment, not necessarily equal monetary, spatial, organizational or environmental cost. No inventory, restoration time, transport distance, demand, failure probabilities or multicommodity constraints are modeled. The adversarial minimum is not expected throughput.

## Results
Run the standard-library code over all 4^4=256 fixtures. The separate test uses enumeration of all 16 directed cuts, with independently disabled upstream or branch edges. It agrees for every profile of each of three designs. Three test groups passed.

| Objective | Added route wins | Upstream increase wins | Tie |
|---|---:|---:|---:|
| Normal | 16 | 216 | 24 |
| Worst branch outage | 136 | 56 | 64 |

Added branches leave normal capacity unchanged in 240 fixtures and leave branch-outage capacity unchanged in 120. Example u=2,a=1,b=2,c=1: baseline (2,1,0), added route (2,2,0), upstream increase (3,1,0). Values list normal, worst branch outage and shared outage. In 96 cases the route wins the branch objective but upstream increment wins normal throughput. Complete shared outage leaves every design at zero.

## Interpretation, alternatives, falsifier
The new-to-MMM constructed bridge is to report independent failure domains, bottleneck capacity and objective-specific throughput rather than route count alone. A genuinely independent upstream path, storage, time-dependent rerouting or alternative inputs could change the result. No causal association between a named supplier and a disruption is claimed. A distinct capacity graph or independent cut result contradicting the stated formulas falsifies the corresponding model claim; real application requires independently measured capacities, shared dependencies and scope plus case-specific economic and recovery evidence. This is not a claim of scientific originality or of real-world optimality. A noncommercial read-only diagnostic may compare candidate flow diagrams without modifying any networks or admitting permissions.

## Reproduction
Run `python MMM-MAIN-030-CODE.py` and `python MMM-MAIN-030-TEST.py` from the artifact directory. All values are dimensionless synthetic units, no external dependencies or data. Separate algorithmic check in the test is not external expert review.

## References
1. MIT OpenCourseWare, 18.310, Principles of Discrete Applied Mathematics, Network Flows. https://ocw.mit.edu/courses/18-310-principles-of-discrete-applied-mathematics-fall-2013/3235079dd74eb61e56f41ea2bb595d64_MIT18_310F13_Ch9.pdf
2. OECD, *OECD Supply Chain Resilience Review* (2025), §1.6. https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/06/oecd-supply-chain-resilience-review_9930d256/94e3a8ea-en.pdf
