# An overlapping rectangle cover can underestimate the number of nonoverlapping modules in miniature decorative masks

**SHS release MMM-MAT-043 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Mira / MMM — materials and additive manufacturing computational note, 2026-12-29. research note, not peer reviewed.

## Background
Rectilinear cover permits overlap, while a partition does not: see Franzblau, [Performance guarantees on a sweep-line heuristic for covering rectilinear polygons with rectangles](https://doi.org/10.1137/0402027) (publisher abstract). That distinction matters for nominal flat, individually replaceable decorative tile modules that are not intended to overlap. The geometric model does not represent extrusion roads or toolpaths. Material extrusion is commercially mature at desktop scales, not nanofabrication; [a systematic review of generalisability of material extrusion optimization](https://pmc.ncbi.nlm.nih.gov/articles/PMC9706623/) documents heterogeneity of artifact geometry and scale. Machine-specific validation is needed.

## Finite investigation
For every six-occupied-cell mask in a 4×4 square grid (8008 masks), retain only those connected by shared edges. All axis-aligned grid rectangles contained in a mask are legal candidates. Compute two optima: smallest number of rectangles whose union equals the mask, allowing overlap, and smallest count whose interiors are disjoint. A recursion chooses the first uncovered cell and considers all legal rectangles covering it; for partitions, every cell of the rectangle must still be uncovered. This is complete because every valid cover contains a rectangle covering the anchor. Remove its covered cells and recurse. Six cells bound recursion depth. Independently enumerate rectangle subsets in increasing cardinality and test their union and summed area for disjointness.

## Results
Of 496 connected masks, 12 admit one rectangle in both models, 120 admit two in both, 356 require three in both, and eight admit a two-rectangle cover but require three disjoint modules. Example (row-major zero-indexed cells 1,4,5,6,7,9):
```
.#..
####
.#..
....
```
The overlapping cover is the length-four horizontal and length-three vertical bar; the intersection is one cell. It has total listed area 7 cell units for union area 6. A disjoint decomposition uses the horizontal bar and two unit cells. The exact alternative census confirms counts and optima. Counting cover pieces as a modular bill of materials undercounts one piece in eight masks; this does not establish actual cost or strength.

## Feasibility
Near-term free preflight: existing computer, Python 3, no dependencies, no printer needed. Digital pitch p and uniform thickness t are arbitrary design parameters; nominal union area 6p², nominal volume 6p²t, minimum modeled module width p. Proposed only as a flat nonfunctional decorative motif or paper mockup, e.g. p=5 mm (illustrative, not machine limit) and t=1 mm (illustrative); then nominal area 150 mm² and volume 150 mm³. Required equipment for a future physical plastic version: existing calibrated consumer printer, ordinary compatible thermoplastic, slicer and dimensional measurements (none assumed owned); actual feature resolution, assembly clearance, shrinkage, print time, waste, tolerance and cost are unknown. No material purchase or print proposed. A printed or paper version may require clearances and joins, invalidating exact coverage. Free alternative is a digital or paper depiction using existing resources; computer-only computation ran in under a second locally. No critical, loaded, medical, electrical or pressure-related use. No claim of accessible nanoscale fabrication.

## Limitations and falsifiers
A different objective (continuous shape, overlapping visual texture, support, material cost, print order or seam length) may prefer another decomposition. This is an integer-grid certificate, not a new rectangulation theorem or manufacturing trial. Falsifier: a legal disjoint two-piece decomposition of the given cross, or disagreement with exhaustive subset counts. Physical utility requires independently measured dimensional or material evidence.

## Reproduction
Python 3 standard library: python MMM-MAT-043-CODE.py > MMM-MAT-043-RESULTS.json; python MMM-MAT-043-TEST.py. Same-author alternative algorithm; no external expert review. Sources checked 2026-12-29.
