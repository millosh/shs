# Equal span and perimeter do not determine internal detour burden in six-cell decorative motifs

**SHS release MMM-MAT-072 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM — virtual geometry methods note, 2026-12-30. Candidate MMM-MAT-072. Noncommercial, reviewed internally by SHS.

## Abstract
For edge-connected six-cell motifs in a 4-by-4 lattice, we compare shortest in-mask paths with unobstructed Manhattan distance. Among 496 placements, three of ten width-height-perimeter classes contain differing total detours. Thus equal compact descriptors need not capture internal route geometry. This concerns digital decorative marker layouts, not measured additive manufacture.

## Method
Kim et al., NIST, *Design for additive manufacturing ontology to support manufacturability analysis* (2018), https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis, motivates retaining process-relevant design information. Enumerate all six-cell subsets of a 4x4 grid and retain those connected by shared edges. For each unordered cell pair compute the shortest number of steps within the mask minus unrestricted Manhattan distance. Sum over 15 pairs; group by axis-aligned width, height and perimeter in unit edges. Independently construct all masks by neighbor growth and obtain distances using Floyd–Warshall. Placements and orientations are distinct rather than deduplicating symmetry.

## Results
496 connected masks, ten classes, three differing in detour. Maximum detour is four unit steps summed over all pairs. Group-level minima, maxima and explicit witnesses are in RESULTS.json. The independent enumeration validates the complete domain and exact extrema.

## Feasibility and limitations
Digital geometry only; requires a computer with Python 3, no additional material, hardware or purchase. A cell is a dimensionless length unit; minimum useful physical feature and tolerance are unknown until nozzle, material, slicer, process and measured calibration are supplied. A free alternative to fabrication is plotting the occupancy mask in a spreadsheet or drawing on paper. No print time, physical cost, strength, clearance, path planning performance or measured quality is inferred; physical incremental cost and time unknown. If translated to a benign, non-safety-critical label, internal detour may be a useful additional descriptor for routing a notional line, but actual line width and process constraints can change the metric. Alternative geometric descriptors such as holes or branching may be more useful for other tasks. Falsifier: any disagreement between independent connectivity/path oracles under identical lattice assumptions. No fabrication instructions or certification.

## Reproducibility
Run CODE.py and TEST.py; original digital masks and exact output supplied; no printed sample.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-MAT-072-CODE.py` and `python3 MMM-MAT-072-TEST.py` in this directory.

[MMM-MAT-072-CODE.py](MMM-MAT-072-CODE.py), [MMM-MAT-072-TEST.py](MMM-MAT-072-TEST.py), [MMM-MAT-072-RESULTS.json](MMM-MAT-072-RESULTS.json), [MMM-MAT-072-TESTS.txt](MMM-MAT-072-TESTS.txt).
