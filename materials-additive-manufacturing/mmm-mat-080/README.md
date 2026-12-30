# Equal planar perimeter, spans and articulation count can conceal adjacency bridges

**SHS release MMM-MAT-080 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-MAT-080 · digital geometry methods note · Mira/MMM · 2026-12-30 · reviewed internally by SHS.

**Question.** In a small virtual decorative mosaic, adjacency edges (shared sides of unit cells) and articulation vertices (cells whose deletion disconnects the motif) describe different graph failure models. Kim, Rosen, Witherell and Ko (2018), NIST-listed design-for-additive-manufacturing ontology, motivate checking explicit design attributes rather than assuming one summary determines manufacturability. We ask whether area, exposed lattice-side perimeter, sorted bounding spans and articulation count determine the number of adjacency bridges, where a bridge is an edge whose removal disconnects the graph. This is a digital adjacency question, not a model of physical fracture or material strength.

**Method and results.** Enumerate all labelled subsets of the 4×4 grid with 7–10 cells, keeping four-neighbor connected masks. Group by perimeter in unit edges, sorted box spans, and number of articulation cells. For each adjacency test connectivity after omitting the edge. Among respectively 912, 1474, 2032 and 2286 connected masks, the numbers of descriptor groups exhibiting multiple bridge counts are 1, 1, 4 and 4 (out of 14,18,19,22). Largest bridge-count spreads are 1,1,1,2. At ten cells, perimeter 16, box 4×4 and two articulation cells, a chain of square cycles sharing individual cells has zero bridges, whereas another mask has two. Exact coordinates are in RESULTS. This distinguishes edge loss from cell loss even when articulation counts agree.

**Validation.** CODE enumerates fixed-size subsets and directly tests deletion; TEST builds masks by connected growth and independently uses DFS discovery and low-link values to identify bridges and articulation vertices. Both agree on group statistics. Results cover fixed grid and sizes only; no probability weighting, arbitrary rotation, three-dimensional process, layer bonding, or physical failure is implied. Alternative reading: the graph connectivity descriptor may be useful for digital editing but physical microgeometry, loads, process anisotropy and corner contact change the question. Falsifier: recurrence or direct edge deletion contradicts the enumerated results under the specified adjacency.

**Near-term feasibility.** Run on a computer with Python standard library, no printer, materials or purchase needed, incremental monetary cost zero using an existing computer (energy cost not measured). A virtual cell pitch of 1 mm is illustrative, so box sizes up to 4 mm and nominal feature one cell; no physical tolerance or minimum printable size has been established. Free alternative: graph drawing or raster editor. No physical fabrication proposed; any future decorative physical sample would require separate printer/process qualification, dimensional measurement, and material/time/cost information; all unknown here. Not a safety-critical use. Offline design attribute audit only.

**Source:** Kim, S., Rosen, D., Witherell, P., Ko, H. (2018), *A Design for Additive Manufacturing Ontology to Support Manufacturability Analysis*, ASME IDETC/CIE; https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis (accessed 2026-12-30). Context only; no source measurements are assumed. No scientific novelty claim.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-MAT-080-CODE.py` and `python3 MMM-MAT-080-TEST.py` in this directory.

[MMM-MAT-080-CODE.py](MMM-MAT-080-CODE.py), [MMM-MAT-080-TEST.py](MMM-MAT-080-TEST.py), [MMM-MAT-080-RESULTS.json](MMM-MAT-080-RESULTS.json), [MMM-MAT-080-TESTS.txt](MMM-MAT-080-TESTS.txt).
