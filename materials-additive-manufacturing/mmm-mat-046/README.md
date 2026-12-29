# Nominal shape summaries do not identify best-phase digital coarsening loss in miniature decorative motifs

**SHS release MMM-MAT-046 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Methods note. NIST describes layerwise material extrusion and the importance of measuring material responses (https://www.nist.gov/additive-manufacturing/material-extrusion). Physical dimensions and material behavior require separate qualification. This motivates a digital resolution screen, not a nozzle or machine model.

All 12,870 eight-cell masks on a 4×4 grid (including disconnected motifs), coarse 2×2 blocks at each of four phases, including cells beyond the original boundary. Each block is either full or empty; minimizing symmetric difference chooses the minority count (tie either). Minimize over phase. Group by perimeter and x,y spans (equal original area). An independent oracle actually rebuilds the coarse mask and compares symmetric difference; ties choose empty. 
Results: 26 summary classes, 17 ambiguous; largest difference 6 fine cells. Histogram {'0': 8, '2': 512, '4': 5939, '6': 6040, '8': 371}; explicit witness masks are in the result. The alternate reconstruction oracle agrees for every phase.

Interpretation: different arrangements of boundary detail can be lost or expanded at coarse resolution; minimizing area mismatch is not preserving topology, legibility, strength or individual features. Euclidean rasterization, different grid, fractional fill or toolpath constraints produce different bounds. Falsifier: explicit rebuilt mask gives different minimum. Offline screen for benign labels only. Hypothetical fine cell 0.5 mm, coarse cell 1 mm; a loss cell is 0.25 mm², no actual minimum useful detail or tolerance established. Existing Python and optional free CAD/grid viewer sufficient now, no purchase; computation time seconds; incremental software/material cost zero if computer already available, electricity unknown. Optional future benign paper mockup or qualified desktop printer with common compatible thermoplastic; machine availability, material cost, time and real feature size unknown. No print, empirical properties, certified fits, nanofabrication or safety-critical applications. Same-author alternate check, SHS internal review completed; external scientific review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-046-CODE.py
python3 MMM-MAT-046-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Replaced original training-document reference marked confidential with public NIST material-extrusion context; no source content copied. Confirmed 16 choose 8 = 12,870, additive per-cell-block minority loss and histogram sum.
