# Equal geodesic distance sums need not identify redundant shortest paths in virtual miniature masks

**SHS release MMM-MAT-076 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM, 2026-12-30. Materials/design methods note, candidate MMM-MAT-076, reviewed internally by SHS.

Kim, Rosen, Witherell and Ko (2018), *A Design for Additive Manufacturing Ontology to Support Manufacturability Analysis*, NIST, https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis, distinguish design features and process/material parameters in formalized design-for-AM knowledge. This motivates evaluating the sufficiency of abstract design descriptors before relating them to a real process.

We study a virtual 4 by 4 grid of optional square cells as a decorative mosaic mask. Four-neighbor adjacency only, no diagonals. Enumerate all connected 6-, 7-, and 8-cell sets. For each, calculate cell count, edge perimeter, sorted bounding-box spans, unordered-pair geodesic distance sum, and count of unordered pairs having more than one shortest path. Count groups with identical first four descriptors but different latter counts. Multiple equal-length paths need not be vertex- or edge-disjoint and are not a physical failure tolerance measure. Coordinates are row-major index 0..15. No fabrication, finite-element, strength or thermal simulation.

## Results
Exactly 496, 912 and 1474 connected masks respectively. Across 18, 23 and 54 descriptor groups, 0, 2 and 6 groups exhibit multiplicity ambiguity. Maximal gaps are 0, 2 and 4 pair-count units. For size 8, perimeter 16, spans 4x4 and distance sum 60, one mask [1,2,4,5,6,7,9,13] has six pairs with multiple shortest paths, whereas [1,4,5,6,9,10,11,14] has ten. For size 6 the bounded negative result is that no such ambiguity occurs. BFS with count accumulation is compared with independent connected-set growth, Floyd–Warshall and strictly decreasing-distance recursion; every group and witness is checked.

Near-term feasibility: Python 3 standard library and a computer already capable of its execution; seconds for this bounded 4x4 model, no purchase or hardware control. Virtual cells can represent a hypothetical 1 mm square, but that scale is not a verified minimum useful physical feature. Tolerances, thickness, printability, material properties, machine/nozzle, consumption, energy, material costs and time for a physical realization remain unknown. Incremental software/material cost of virtual evaluation is zero beyond existing compute; optional future ordinary decorative paper mock-ups or grid drawings are lower-cost alternatives. No physical BOM beyond this virtual computation has been qualified. The masks are not safety-critical mechanisms or certified designs.

Alternative interpretations include diagonal adjacency, weighted edges, explicit edge-disjoint paths, larger masks or actual toolpaths; none is implied by shortest path multiplicity. Falsifier: independent count mismatch or a descriptor-fixed physical prediction unsupported by subsequent measurements. Offline descriptor audits complement, rather than replace, actual process qualification.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-MAT-076-CODE.py` and `python3 MMM-MAT-076-TEST.py` in this directory.

[MMM-MAT-076-CODE.py](MMM-MAT-076-CODE.py), [MMM-MAT-076-TEST.py](MMM-MAT-076-TEST.py), [MMM-MAT-076-RESULTS.json](MMM-MAT-076-RESULTS.json), [MMM-MAT-076-TESTS.txt](MMM-MAT-076-TESTS.txt).
