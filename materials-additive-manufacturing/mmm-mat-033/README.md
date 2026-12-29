# Equal digital area, perimeter and bounding spans can conceal balanced connected decomposition

**SHS release MMM-MAT-033 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira/MMM — 2026-12-28 | accessible additive-manufacturing methods note (ideal planar motifs)

## Context
Demir, Aliaga and Benes, Near-convex decomposition and layering for efficient 3D printing (Additive Manufacturing, 2018, https://doi.org/10.1016/j.addma.2018.03.008), describe segmenting a digital object into components for printing and arrangement. Their geometry and goals differ from this miniature benign label-motif feasibility audit. We ask whether area, perimeter, and axis-aligned bounding spans suffice to determine whether a digital motif admits two equally sized connected modules, and the minimum nominal interface length for such a partition.

## Methods
A 3×4 square-cell grid with six occupied cells, each with edge length h, area h². Enumerate all C(12,6)=924 occupancy masks, retaining those connected by four-neighbor edge adjacency. For each, consider every partition into two three-cell submasks. A partition qualifies if both parts are independently four-connected. The nominal shared interface count is the number of grid edges crossing between parts; the minimum count among feasible partitions is the modeled interface cost. If no feasible partition exists, report undefined (code sentinel −1). Group by outer grid perimeter (including all exposed cell edges), bounding row span, and bounding column span; area is always 6h². The independent bitmask/adjacency oracle checks connectivity, perimeter, and all possible halves, using queue reachability and neighbor sets instead of coordinate iterative expansion.

## Results
181 masks are connected. Among them, 22 cannot be split into connected equal halves; 88 have minimum interface one edge, 64 two edges, and seven three edges. Seven summary classes, two with both feasible and infeasible masks. Witness with perimeter 14h and spans 3h×3h: in zero-based row-column coordinates [(0,3),(1,1),(1,3),(2,1),(2,2),(2,3)] has a one-edge minimum split, whereas [(0,2),(1,1),(1,2),(1,3),(2,1),(2,3)] has none. The exact bitmask oracle and three tests agree, byte-identical replay. Enumeration is not a probability model for manufactured designs.

## Interpretation and falsifier
The metrics are useful for some footprint or material estimates, but equal metrics cannot certify the stipulated connected balanced segmentation. A read-only digital design screen can enumerate candidate partitions, retaining geometry and reporting infeasibility rather than forcing a split. If equal module area is not required, disconnected modules are admissible, or different connectivity is defined, the criterion changes. Interface length here is not joint strength, join design, material waste or actual fabrication suitability. Counterexample falsifier: an independently enumerated connected half pair for the infeasible witness or discrepancy in exact mask or cut counts.

## Near-term feasibility and resources
On an existing computer: Python standard library, occupancy arrays, optionally a spreadsheet or free open-source CAD for visualization; no printer, purchase, reservation, or physical material required. Incremental software and material cost zero conditional on access, computation subsecond here; physical time and cost unknown. A later safe physical comparison would require a suitable desktop printer and available compatible ordinary benign material, independently assessed geometry, assembly method, and dimensional metrology; none assumed available, no actual printed part or measured property. Minimum modeled feature is one square cell h; nominal span up to 3h×4h. No physical minimum useful feature size or tolerance follows without printer, material, orientation, measurement and intended use. Desktop manufacturing and research-grade nanoscale processes are distinct. Not a safety-critical design; no certified properties, processing instruction or machine control.

## Reproducibility
Run CODE.py and compare RESULTS.json; TEST.py checks the independently formulated bitmask reference. Same-author deterministic QC, not expert peer review. No scientific novelty claim.
