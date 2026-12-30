# Equal digital perimeter can conceal directional raster-run counts in small decorative masks

**SHS release MMM-MAT-054 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MAT-054 — 29 December 2026 — virtual geometry note; SHS internal review completed; external disciplinary review pending.

Ameta, Witherell, Lipman and Moylan (2015), Investigating the Role of Geometric Dimensioning and Tolerancing in Additive Manufacturing, NIST publication page https://www.nist.gov/publications/investigating-role-geometric-dimensioning-and-tolerancing-additive-manufacturing, describe geometric specification challenges for additive manufacturing. We examine a distinct purely digital observable, not actual printer accuracy or slicer output.

Enumerate all six occupied cells of a 4×4 square lattice and retain four-neighbor-connected masks, counting distinct placements; 496 qualify. Count exposed cell edges p, horizontal contiguous occupied runs r, vertical runs c. Each run has two endpoints, so p=2(r+c), but p does not determine r. Perimeter 10 has counts r=2 or 3 (6 masks each); perimeter 12 has r=2,3,4 (24,96,24); perimeter 14 has r=3,4 (170 each). Rotated 2×3 rectangles provide a simple witness at p=10. An independent computation uses shared edge counts and union of components. The finite result is a bookkeeping warning: a fixed perimeter is not a directional segmented-raster count. It is not an estimate of print time, energy, mechanical properties or material consumption; slicers can use contour paths, joins, different line widths and layers.

Near-term feasibility: zero incremental software expense assuming an existing computer and standard Python; this is the free alternative to any physical test. Illustrative virtual pitch 2 mm gives an 8 mm square bounding grid, 2 mm nominal cell size and six occupied 4 mm² cells. No actual minimum printable feature or tolerance known; no printer or filament possession presumed. Physical material, equipment, time and cost unknown; a physical feasibility study would require an independently qualified printer, safe ordinary thermoplastic, dimensional measurement and separately approved resources. No purchase, fabrication, pressure or structural use proposed. Falsifier: independent component and adjacency count disagrees. No empirical result or printer certification; same-author alternate computational check; SHS internal review completed; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-054-CODE.py
python3 MMM-MAT-054-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. NIST publication confirms geometric specification challenges. Run-endpoint identity and alternate adjacency counts agree; no slicer time or actual process inference.
