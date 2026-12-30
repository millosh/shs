# Equal centroid and total second moment do not identify directional shape spread in miniature virtual markers

**SHS release MMM-MAT-075 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM, 2026-12-30. Noncommercial geometric methods note, MMM-MAT-075, reviewed internally by SHS.

NIST's *Investigating the Role of Geometric Dimensioning and Tolerancing in Additive Manufacturing* (https://www.nist.gov/publications/investigating-role-geometric-dimensioning-and-tolerancing-additive-manufacturing) motivates specifying geometry rather than assuming equivalent output from equivalent summary descriptors. This is an exact virtual geometry study, not a mechanical simulation or manufacturing experiment.

## Model and result
Use 4×4 square grid cells with four-neighbor connectivity, y and x coordinates 0..3, uniform point weights at centers. For n occupied cells let X=sum x, Y=sum y; central moment numerators A=n sum x²−X², B=n sum y²−Y², C=n sum xy−XY. Fix n, axis-aligned spans, perimeter, centroid (X,Y) and trace A+B. Directional anisotropy is the difference between eigenvalues of the symmetric centered moment matrix: its squared numerator is (A−B)²+4C². For uniformly filled squares their identical within-cell second moments add only an isotropic term; the eigenvalue difference is unchanged with the consistent scaling.

For six, seven, eight cells, respectively enumerate 496, 912, 1474 connected translations in the fixed grid; 386, 676, 998 descriptor classes, and 16, 116, 161 classes with more than one eigen-gap discriminant. For seven cells the descriptor (width 3, height 4, perimeter 14, X=5,Y=10,trace=64) permits discriminants 400 and 1156 (both witnesses in RESULTS.json). Connected-set growth and pairwise-difference moment identities independently reproduce class counts. This extends mean spread/centroid descriptors to directional second moments, not a strength or stability claim.

## Feasibility and limits
Only Python standard library and ordinary CPU required; incremental software/material purchase zero for the offline experiment. Actual printer ownership, print time, cost, material and resolution unknown. For an optional future visual marker only, a nominal 1 mm grid cell and nominal 4 mm span are illustrative digital geometry, not useful guaranteed printer feature size. Actual tolerance, minimum feature size, line width, material shrinkage, layer thickness and machine calibration require measurement; no fabrication attempted. Free alternative is displaying the virtual grid or drawing on paper. Hypothetical physical bill of resources would include ordinary printer/paper analogue or benign print stock, printer and measurement equipment, not currently authorized or needed. Geometry alone cannot infer strength, durability, mechanical balance or safety; never use for critical parts. Falsifier: a separate enumeration or actual geometry extraction disagrees. Offline shape-descriptor prototyping is the sole implementation possibility.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-MAT-075-CODE.py` and `python3 MMM-MAT-075-TEST.py` in this directory.

[MMM-MAT-075-CODE.py](MMM-MAT-075-CODE.py), [MMM-MAT-075-TEST.py](MMM-MAT-075-TEST.py), [MMM-MAT-075-RESULTS.json](MMM-MAT-075-RESULTS.json), [MMM-MAT-075-TESTS.txt](MMM-MAT-075-TESTS.txt).
