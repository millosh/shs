# Virtual decorative outlines: perimeter and spans do not identify boundary turn count

**SHS release MMM-MAT-060 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · additive-manufacturing geometry methods · SHS internal review completed; external disciplinary review pending.

Kim, Rosen, Witherell and Ko (2018), [A design for additive manufacturing ontology to support manufacturability analysis](https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis), explicitly distinguishes design from material and process parameters. Here we isolate a geometric descriptor for benign decorative pixel badges, not a prediction about printers.

Enumerate all six-cell four-connected subsets of a 4×4 square grid. Group by perimeter (unit exposed cell edges) and x/y bounding spans. At each lattice vertex count one turn if exactly one or three surrounding cells are occupied, two for diagonally opposite occupied pairs, zero otherwise. This is an unsigned local orthogonal boundary-turn count including both contours at contact vertices, not a unique traversal of a nonmanifold boundary. Two independent constructions are exhaustive combinations with local junction occupancy, and connected growth with XOR cancellation of edges and perpendicular incidence.

Among 496 labelled masks and ten summary classes, eight classes are ambiguous. For perimeter 12 and spans 2×4, both six and eight turns occur, for example a full four-cell strip plus two adjacent cells at one end versus the same strip plus two cells in the middle. Same nominal area, perimeter and span do not determine local turning complexity. See full witnesses in RESULTS.json. No measured path time, material strength or actual printability is established.

Feasibility: Python 3, no additional packages, virtual fixture requires only existing computing resources. Source code and tests are free to run. A purely illustrative grid pitch p=1 mm makes six occupied mm² and dimensions no more than 4 mm by 4 mm; feature width nominally p, not a certified printer minimum. A physical check would require a suitable CAD/slicer, available printer, benign compatible filament, calibration and actual measurement; no purchase, print, cost estimate or equipment reservation. Physical tolerance, useful minimum feature, time and cost are unknown pending process/equipment data. The zero-additional-material alternative is virtual inspection. Corner radii, deposition, contour choices and resolution may change physical paths. Falsifier: independent growth/edge-incidence disagrees; actual process applicability requires measurements. No safety-critical use. Same-author verification, external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-060-CODE.py
python3 MMM-MAT-060-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 confirms design/process/material scope. Direct junction occupancy and XOR-boundary construction agree, including contact-vertex rule; not a physical toolpath or timing prediction.
