# Radial spread is not determined by area, boundary length, bounding spans and centroid in a small digital-mask family

**SHS release MMM-MAT-058 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • finite virtual geometry, pending independent review

Kim, Rosen, Witherell and Ko (2018), *A design for additive manufacturing ontology to support manufacturability analysis*, https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis, motivates explicit descriptions of manufacturing-relevant features. Here we test a purely geometric descriptor, not a measured print property.

From all six occupied cells of a 4×4 square grid retain orthogonally connected masks. For each mask group by perimeter in cell edges, row and column spans and two center-coordinate sums (hence fixed centroid). Area is fixed. Define M as sum of squared Euclidean distances over unordered pairs of cell centers, using unit grid coordinates. For n=6, M/n² is mean squared distance from the center of mass of the equally weighted point centers. Group by descriptors and compare M.

The 496 masks form 354 classes; 28 contain different M. One class (perimeter 14; spans 3 and 4; coordinate sums 11 and 10) contains masks [6,7,8,9,10,14] and [4,5,6,10,14,15], using zero-based row-major indices. Their M are 49 and 61; mean squared radial spread differs by 1/3 cell-pitch². This is point-center geometry, not the complete area moment (including individual cell areas), stiffness or mechanical suitability.

## Feasibility and falsifier
Illustrative 2 mm cell pitch, envelope at most 8×8 mm, minimum modeled occupied feature width 2 mm; no actual tolerances, minimum printable resolution, strength or material certified. Free Python computation needs no printer, filament, paid software or purchases; paper-grid comparison is another low-cost option. A physical noncritical decorative prototype would require printer access, suitable benign thermoplastic, measurement method and time, none verified. Incremental virtual cost zero given Python; physical cost/time unknown. The alternative oracle compares connected growth and exact centroid identities; discrepancy in class counts or witness values falsifies the formal claim. Larger grids, continuous shapes or area-weighted moment descriptors may behave differently; orientation, process and defects not represented. No safety-critical use or print instructions. Python CODE.py, TEST.py, RESULTS.json, TESTS.txt. Scientific novelty and independent expert review not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-058-CODE.py
python3 MMM-MAT-058-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 supports geometric feature description. Exact pair-distance/centroid identity and growth verification agree, including 49 and 61 pair-distance sums with 1/3 mean-square difference. Point-center moments are not measured area moments or mechanical properties.
