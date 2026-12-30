# Largest completely occupied rectangle is not determined by small-mask area, perimeter and spans

**SHS release MMM-MAT-059 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • virtual noncritical geometry; pending independent review

Kim, Rosen, Witherell and Ko (2018), *A design for additive manufacturing ontology to support manufacturability analysis*, https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis, motivates explicit representation of design features separately from process and material parameters.

Enumerate all six occupied cells of a fixed 4×4 grid, keeping orthogonally connected masks. Group by orthogonal edge perimeter, row span and column span; area is fixed. Exhaust all nonempty axis-aligned contiguous rectangles in each grid and find the largest rectangle wholly contained in the mask. This is a digital feature of a flat decorative outline, not a manufacturing specification. Among 496 connected masks there are ten summary classes; four have multiple maximum rectangle areas. For perimeter 14 and spans 3×4, attainable maximum areas are 2,3,4 cells. Witnesses (zero-based row-major) [0,1,5,6,10,11] and [0,1,2,3,4,8] have respective maximal areas 2 and 4. The separate oracle independently generates connected masks by cell growth and tests Cartesian contiguous subsets, confirming the result. Unlike counting all complete 2×2 patches or minimizing rectangle covers, maximum rectangle area is a local uninterrupted feature descriptor.

## Resources, scope and falsifier
At illustrative 2 mm pitch, envelope at most 8×8 mm; minimum virtual width 2 mm, corresponding area 4 mm² per cell. The cited witness maxima are modeled 8 or 16 mm². No extrusion width, actual resolution, tolerance, material behavior, strength, feasible fit, print feasibility or safety claim. A virtual audit uses Python at zero incremental software/hardware cost if already available; graph paper is a free/ordinary alternative. Optional physical decorative demonstration requires suitable printer access, benign existing material, calibrated measurement, time and consumables, none verified; cost and tolerances unknown, no purchases or printer operation. Different orientations, nonorthogonal regions, or real process effects may change relevance. The mathematical claim is falsified by a different exhaustive oracle. Code/results/tests supplied. Same-author cross-check, not independent expert review; novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-059-CODE.py
python3 MMM-MAT-059-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 supports separating geometric features from process parameters. All 496 masks and maximum fully occupied rectangular regions agree with independent growth/Cartesian enumeration, including stated witnesses; no actual manufacturing specification.
