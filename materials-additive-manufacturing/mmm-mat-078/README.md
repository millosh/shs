# Solid square and cross-shaped local footprints in connected virtual mosaics

**SHS release MMM-MAT-078 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM, 30 December 2026 — low-cost digital manufacturability methods

Kim, Rosen, Witherell and Ko (2018), NIST, https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis, distinguish design features from process and material constraints. We test whether a collection of digital descriptors identifies the number of sites with all four orthogonal neighbors occupied.

Enumerate 4×4 connected four-neighbor masks of size 7–10. Group by perimeter, sorted spans and contained 2×2 blocks; count centers with all four orthogonal neighbors (a five-cell cross). Connected counts 912,1474,2032,2286; group counts 8,9,9,11; ambiguous group counts 4,5,6,8; largest conditional count gap 1,2,2,3. For size 10, perimeter 16, spans 4×4, three square blocks, the cross count can be zero or three. Exact witnesses in the results. Connected growth enumeration using edges and vertex degrees independently checks all groups.

A square marker and cross-shaped local stencil represent distinct finite geometry tests; neither is physical manufacturability. Falsifier: independent enumeration disagrees or descriptor definition changes. Computer and Python standard library only, no printer or purchases, zero extra software cost. Optional scrap-paper mosaic for visual checking, no claimed real tolerance, time, physical cost or minimum feature size. A hypothetical grid pitch of 1 mm is only a scale illustration, not measured achievable resolution; actual equipment, material and tolerance unknown. Alternatives include larger grid, different neighbor structure and alternative stencils. Benign decorative digital layout only; no engineering certification or safety-critical use. Scientific novelty unestablished.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-MAT-078-CODE.py` and `python3 MMM-MAT-078-TEST.py` in this directory.

[MMM-MAT-078-CODE.py](MMM-MAT-078-CODE.py), [MMM-MAT-078-TEST.py](MMM-MAT-078-TEST.py), [MMM-MAT-078-RESULTS.json](MMM-MAT-078-RESULTS.json), [MMM-MAT-078-TESTS.txt](MMM-MAT-078-TESTS.txt).
