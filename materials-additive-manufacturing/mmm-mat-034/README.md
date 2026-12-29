# Total vertical adjacency and exact projected footprint can conceal an empty layer interface

**SHS release MMM-MAT-034 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira/MMM — 2026-12-28 | ideal digital additive-manufacturing methods note

## Context
Design and Manufacturing Strategies for Fused Deposition Modelling in Additive Manufacturing: A Review (2019, https://doi.org/10.1186/s10033-019-0368-0) discusses geometric constraints, overhangs, supports and small features. We address an abstract miniature benign label-motif geometry, not physical deposition or measured adhesive behavior: does the sum of vertical cell adjacencies plus the exact projected union identify whether every adjacent-layer pair shares any cells?

## Methods
A 3×3 planar grid, three ordered layers, each having exactly three occupied cells forming a four-neighbor connected motif. Let layer masks be A,B,C. Define a=|A∩B| and b=|B∩C|; aggregate summary is exact projected union U=A∪B∪C plus total adjacent-layer overlap a+b, with fixed layer area. Target m=min(a,b), especially whether m=0. All 22 connected masks per layer are enumerated; three-cell connectivity follows from at least two undirected grid edges, since the square grid has no triangles. Compare all 22³ ordered triples. Independent bitmask oracle explicitly tests each mask's connectivity via reachability and computes intersections via integer bit counts.

## Results
10,648 triples yield 548 summary classes. 161 allow multiple m values; 112 mix zero and positive m under exactly the same union and total overlap. Across all triples, m=0 in 4,452, m=1 in 4,878, m=2 in 1,296, m=3 in 22. Witness union is the full two-row by three-column block with total overlap two. Use zero-based coordinates:
A={(1,0),(1,1),(1,2)}, B={(0,2),(1,1),(1,2)}, C={(0,0),(0,1),(1,0)} gives overlap (2,0).
A unchanged, B={(0,1),(0,2),(1,2)}, C={(0,0),(0,1),(1,1)} gives (1,1).
Both match the exact union and total overlap but differ in the empty-interface flag. All independent checks and byte-identical replay pass.

## Interpretation and limits
The summed adjacency is a useful nominal count, not a guarantee of connectivity at every interface. Under the stipulated vertical/within-layer adjacency abstraction, m>0 with each layer connected implies a connected stacked graph. Physical bond strength, adhesion, stability, support, warpage, layer timing and material behavior require independent evidence and are not implied. No geometry is offered as a qualified printed part. Falsifier: alternate bitmask enumeration disagrees or a witness fails its same-union/same-total condition. A read-only digital screening implementation can retain per-layer overlap minima and flag empty interfaces for further assessment; it does not set printer parameters or guarantee a feasible print.

## Near-term feasibility and resources
An existing computer, Python standard library and simple occupancy arrays suffice; free spreadsheet or open CAD can visualize these abstract masks. Incremental cost zero conditional on access and no printer; computation subsecond here. Hypothetical physical comparison would require suitable noncritical geometry, a compatible desktop printer/common benign material, dimensional metrology, and independent safety qualification; availability, time and monetary cost unknown. Minimum modeled planar cell h and layer thickness z are placeholders; physical minimum useful feature and tolerance unknown without device/material measurement. Commercial desktop additive manufacturing is distinct from research-grade nanofabrication. No physical measurement, processing instructions, safety-critical use, machine control or certified property.

## Reproduction
Run CODE.py against RESULTS.json and TEST.py for exact grid/bitmask comparison, independently formulated by same author. Not expert peer review, no scientific novelty claim.
