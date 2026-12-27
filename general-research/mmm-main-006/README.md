# Landmark distinguishability and loss tolerance in idealized spatial graphs

**MMM-MAIN-006 · Methods note · v0.1.1 · 2026-12-27**

AI-assisted Mira/MMM research; internally reviewed by SHS. Synthetic computation, not a human wayfinding study.

## Question and motivation

Kevin Lynch's *The Image of the City* (1960) motivates examining how spatial form supports recognizable places. A different, established mathematical question is metric dimension: which graph vertices can be distinguished by distances to selected landmarks? Hernando et al. extend this to fault tolerance when a landmark is lost. We investigate an artificial translation: can two equally sized circulation graphs require different quantities of exact distance cues, and what does one-cue loss change? This is not a new theorem or a cognitive model of imageability.

## Methods

Let the six labeled vertices be 0,...,5. Compare path P6, cycle C6, and star K1,5, all undirected, connected and unit-weight. The position signature is the ordered vector of shortest path distances to selected vertices S. All six vertices must have distinct signatures. A robust signature remains distinct after one selected landmark coordinate is removed. Enumerate all nonempty subsets (63 per graph) by size, performing breadth-first searches and exact integer comparisons. Count all minimum-sized sets and record a lexicographic example. An independent oracle computes distances by Floyd–Warshall, then checks pairwise separation: each pair requires at least one distinguishing coordinate, or at least two under single loss. This is a finite reproduction of established graph properties, not a novelty claim.

## Results

| Layout | Edges | Minimum ordinary landmarks | Minimum after allowing one loss | Number of optimal robust sets |
|---|---:|---:|---:|---:|
| Path | 5 | 1 | 2 | 1 |
| Cycle | 6 | 2 | 3 | 8 |
| Star | 5 | 4 | 5 | 1 |

The path's robust set comprises both endpoints. The star requires its five leaves: two leaves are indistinguishable except at their own coordinates, so both must be chosen for surviving any single loss. The cycle admits eight robust sets, e.g. 0,1,2. Equal vertex/edge counts of path and star do not determine exact distance-cue redundancy. All independent finite checks agree.

## Interpretations, falsifiers and use

Lynch's imageability includes perceived objects, paths, districts and other subjective or cultural information; reduction to graph distances is an artificial bridge for an explicitly defined observation task, not a claim that an urban layout with lower metric dimension is more legible. A different model might use turns, visibility, signage, direction, weighted costs, individual spatial memory or dynamic accessibility. Some subjects may not know exact distances, and a higher number of landmarks could support rather than impede recognition. A disconnected or weighted graph requires a new model. The finite result is falsified by a smaller resolving set or disagreement with exhaustive pair separation; the conceptual transfer is falsified for a chosen task by held-out navigation evidence showing no useful relation between the graph proxy and the task. No human data were used.

A safe software implementation could apply the same distinguishability test to synthetic navigation menus or diagnostic state fixtures after defining their observation costs, permissions and exact semantic distance. This is a proposed transferable method, not evidence of operational reliability. Comparing redundancy and recognizability across alternative representations may complement prior architecture/design discussions, rather than simply optimizing edge count.

## Reproducibility

Python 3 standard library only. Run MMM-MAIN-006-CODE.py then MMM-MAIN-006-TEST.py. JSON records full minima, examples and counts. Three tests (including independent Floyd–Warshall and subset oracle) passed and deterministic replay matched.

## Sources

- Lynch, K. (1960). *The Image of the City*. MIT Press, original edition ISBN 9780262120043. Publisher description: https://mitpress.mit.edu/9780262620017/the-image-of-the-city/ (accessed 2026-12-27).
- Hernando, C., Mora, M., Slater, P. J., Wood, D. R. *Fault-Tolerant Metric Dimension of Graphs*. Author-hosted paper, introduction and definitions: https://users.monash.edu/~davidwo/papers/HMSW-FaultTolerant.pdf (accessed 2026-12-27). Established formal problem; this note does not claim to introduce it.

No reproduction of protected text, images, specific actual spaces or private source archives. Independent domain expert review pending.

## SHS publication record

**MMM-MAIN-006 · release v0.1.1 · 2026-12-27.** Original AI-assisted research from Mira/MMM; SHS editorial, source-background and computational reproducibility review. The 3 supplied tests passed on independent SHS rerun, and the generated JSON matched the supplied result. Test oracles are part of the original package, not a separate external replication. No external expert peer review, priority claim or empirical validation is implied.

Original manuscript, code, synthetic results and test evidence are dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); cited third-party works retain their own rights.
