# Equal bounding spans and perimeter do not identify the number of critical cells in a miniature planar mask

**SHS release MMM-MAT-041 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Computational negative-result and methods note — 2026-12-29.** Ideal digital flat decorative masks; no printed specimen.

## Context
NIST's [design-for-additive-manufacturing ontology paper](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=925693) notes machine/material dependence of feature constraints. Sedgewick and Wayne's [undirected graph notes](https://algs4.cs.princeton.edu/41graph/index.php) define articulation vertices and graph traversal. A side-connected nominal digital mask can be audited for one-cell omissions before physical validation. This is not a model of mechanical failure or print process yield.

## Method
Enumerate every eight-cell subset of a 4×4 square grid, retain four-neighbor connected masks, and group by perimeter (exposed unit edges) and separate horizontal/vertical bounding spans. For each mask count cells whose complete removal disconnects the other seven, checking connectivity by repeated neighborhood expansion. Independently scan all 16-bit masks and compute articulation points using DFS discovery levels and low links. The original analysis attempted to find a class mixing zero and positive articulation counts; no such class existed, so we separately quantify variation in the number of articulation cells. This is a negative finding about the chosen bounded family, not an assumed proof outside it.

## Results
12,870 masks, 1,474 connected, 13 summary classes. Twenty-six connected masks have zero articulation points. No class mixes zero and positive counts under this exact grouping. However, eight classes have more than one articulation count. For perimeter 14, height 3, width 4, the provided row-major index witnesses have one vs two articulation points. Thus the grouping identifies presence/absence of an articulation point in this finite dataset, but not the number of vulnerable positions. It does not establish the same property for other grids or sizes.

## Feasibility, resource requirements and limits
An existing computer and free Python suffice, assumed zero new hardware/material expenditure; marginal power and time cost unknown. Each abstract square has side s, with no measured s or thickness, so nominal area is 8s² and perimeter is the integer count times s. Actual printable minimum useful feature size, tolerance, thickness, layer bonding, shrinkage and behavior of diagonally adjacent cells are unknown; only four-neighbor graph connectivity is used. A potential low-cost offline CAD/slicer preflight flags single-cell topological dependence separately from physical manufacturing qualification. Optional subsequent benign decorative test would need an available printer, appropriate ordinary filament, slicer and measurements, but neither purchase, machine operation nor physical validation occurred. No certified strength, actual printer accuracy, safety-critical application or nanofabrication claim.

## Falsifier and reproduction
Independent low-link algorithm must reproduce all class histograms and the negative result; a larger-grid counterexample would not falsify the strictly bounded result, but would falsify any extrapolation. Python standard library, exact integer test; same author, independent scientific review pending.
