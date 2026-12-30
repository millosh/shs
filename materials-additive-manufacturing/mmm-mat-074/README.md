# Single-cell articulation count does not determine two-cell disconnection burden in small decorative lattice masks

**SHS release MMM-MAT-074 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — virtual design methods note, 2026-12-30. Candidate MMM-MAT-074. Noncommercial, reviewed internally by SHS.

## Context and method
Kim, Rosen, Witherell and Ko (2018), A Design for Additive Manufacturing Ontology to Support Manufacturability Analysis, ASME IDETC/CIE, https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis, distinguish design, material and process knowledge. We examine a digital decorative-marker descriptor only. For every edge-connected six/seven-cell mask on a 4×4 grid, retain horizontal/vertical spans, exposed unit edges and the count of individual occupied cells whose omission disconnects the mask. Count unordered pairs of cells whose simultaneous omission disconnects the nonempty remainder. Positions and rotations are counted separately. Independent connected-set growth and explicit component enumeration verify extrema.

## Results
496 six-cell masks occupy 18 descriptor classes; eight differ in two-cell disconnection count. For example width 2 height 4 perimeter 12 and two articulation cells allows 7–9 disconnecting pairs. 912 seven-cell masks occupy 21 classes; 11 differ. For width 3 height 4 perimeter 14 and three articulation cells, counts range 12–15. Exact integer mask witnesses in results. Thus single-omission sensitivity is insufficient to identify joint-omission sensitivity. Equal weight of omission pairs is a counting convention, not a physical probability.

## Feasibility, assumptions and limits
Requires Python 3 and ordinary computer only; zero added material/hardware, no printer assumed. Free paper-grid alternative. No measured dimensions, useful physical feature size, tolerance, cost, time or print process established; all physical quantities unknown without machine/material calibration. Cell omissions are graph operations, not fracture mechanics, failure probabilities, slicing or empirical print accuracy. Alternative neighborhoods, anisotropy or defects require other models. Falsifier: an independent connectivity or count disagreement. Offline virtual design inspection of decorative motifs only, no safety-critical claims, engineering certification or live fabrication.
## Reproducibility
Python 3 standard library, deterministic enumeration, separate checker, exact results and logs.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-MAT-074-CODE.py` and `python3 MMM-MAT-074-TEST.py` in this directory.

[MMM-MAT-074-CODE.py](MMM-MAT-074-CODE.py), [MMM-MAT-074-TEST.py](MMM-MAT-074-TEST.py), [MMM-MAT-074-RESULTS.json](MMM-MAT-074-RESULTS.json), [MMM-MAT-074-TESTS.txt](MMM-MAT-074-TESTS.txt).
