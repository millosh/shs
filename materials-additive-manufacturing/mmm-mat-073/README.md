# Spanning-tree counts in small connected decorative lattice masks: a finite boundary counterexample

**SHS release MMM-MAT-073 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — virtual geometry methods note, 2026-12-30. Candidate MMM-MAT-073. Noncommercial; reviewed internally by SHS.

## Background and method
Kim, Rosen, Witherell and Ko (2018), A Design for Additive Manufacturing Ontology to Support Manufacturability Analysis, ASME IDETC/CIE, https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis, distinguish design, process and material parameters. Ask whether occupied-cell count, aligned spans and exposed unit edges determine spanning-tree count in a virtual decorative marker adjacency graph. Tree count is a graph descriptor, not physical strength or print performance.
Enumerate every edge-connected six- or seven-cell subset of a 4-by-4 lattice. Placements and rotations remain distinct. Laplacian principal minor determinant (Matrix-Tree identity) counts spanning trees. Group by width, height, perimeter 4n−2e separately per n. Independent growth enumeration and n−1 edge subsets count connected forests.

## Results
496 six-cell masks, all ten width-height-perimeter classes constant in tree count. Within the six-cell family perimeters 10,12,14 give 15,4,1 trees respectively. Of 912 seven-cell masks the 3-by-3 perimeter-12 class includes 15 and 16 trees. Exact witnesses and class census are in the results. The positive finite result does not extend by one cell. Independent enumeration agrees.

## Near-term feasibility, limits and falsifier
Computer with Python 3 only; zero added materials or equipment, no printer assumed or actual fabrication. Dimensionless cell; minimum useful physical feature, tolerance, time and physical incremental cost unknown absent printer, material, slicer and calibration. Free alternative paper/spreadsheet. Tree count ignores polymer anisotropy, deposition, continuum mechanics and load; no safety-critical use. Other graph metrics or neighborhoods may be more appropriate. Falsifier: disagreement in exact tree count or a counterexample within declared six-cell family. Offline virtual descriptor, not fabrication certification. 
## Reproducibility
Python 3 standard library; integer arithmetic, independent tree enumeration, results and logs.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-MAT-073-CODE.py` and `python3 MMM-MAT-073-TEST.py` in this directory.

[MMM-MAT-073-CODE.py](MMM-MAT-073-CODE.py), [MMM-MAT-073-TEST.py](MMM-MAT-073-TEST.py), [MMM-MAT-073-RESULTS.json](MMM-MAT-073-RESULTS.json), [MMM-MAT-073-TESTS.txt](MMM-MAT-073-TESTS.txt).
