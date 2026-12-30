# Candidate square patches versus disjoint tile cover in miniature virtual mosaics

**SHS release MMM-MAT-077 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — noncommercial additive-manufacturing methods candidate, 30 December 2026

## Question and scope
Kim et al. (2018), NIST, document a design-for-additive-manufacturing ontology supporting manufacturability analysis (https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis). Motivated by separating geometric descriptors and downstream constraints, ask whether equal available 2×2 patches identify a minimum virtual mosaic component count. No actual manufacturing measurements are used.

## Method
Enumerate four-neighbor connected subsets of a 4×4 grid with 8–12 occupied cells. Group by perimeter, bounding-box dimensions (sorted), and number of contained axis-aligned 2×2 squares. Maximize the number q of these squares with pairwise disjoint cells. Cover all remaining occupied cells with unit tiles; minimum component count is n−3q. Exhaustive finite search, cross-checked by independent connected-growth enumeration and recursive cover.

## Results
Size n: 8,9,10,11,12. Connected masks: 1474,2032,2286,2000,1236; descriptor groups: 9,9,11,10,10; ambiguous groups: 1,3,5,4,5. Maximum disjoint-square gap is one at each size, i.e. three components. At n=8, perimeter14, spans3×4 and two available squares, zero-indexed row-major masks [0,1,2,3,4,5,6,8] and [0,1,4,5,6,7,10,11] support one vs two disjoint squares; hence five vs two components.

## Feasibility and boundaries
Virtual non-safety-critical decorative mosaic only. Required resource Python standard library on an existing computer, no extra software cost or printer assumed. Optional paper grid mockup uses existing scrap paper and pencil; no purchase. Hypothetical 1 mm cells are only a scaling illustration; minimum useful printed feature, clearance/tolerance, material, machine, build time and physical incremental cost are unknown until measured on a specified benign test piece. No print, energy, strength, certified tolerance or nanofabrication claim. Alternatives include different tile sizes, weighted costs or adjacency; these alter the combinatorial objective. Falsifier: independent exact cover finds a better cover or disagrees with enumeration. Distinction could inform offline design descriptors, not real component manufacture or safety certification. No claim of novelty.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-MAT-077-CODE.py` and `python3 MMM-MAT-077-TEST.py` in this directory.

[MMM-MAT-077-CODE.py](MMM-MAT-077-CODE.py), [MMM-MAT-077-TEST.py](MMM-MAT-077-TEST.py), [MMM-MAT-077-RESULTS.json](MMM-MAT-077-RESULTS.json), [MMM-MAT-077-TESTS.txt](MMM-MAT-077-TESTS.txt).
