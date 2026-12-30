# Identical digital plaque area and perimeter can conceal exterior ligament width

**SHS release MMM-MAT-052 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MAT-052 — 29 December 2026 — virtual geometry methods note; SHS internal review completed; external disciplinary review pending.

## Question and evidence
For a miniature decorative plaque, nominal area, total boundary length and spacing between holes may not determine the closest edge allowance. Prusa's modeling guidance explains that achievable clearance depends on geometry, orientation, calibration, settings and material (https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135). This is manufacturer guidance, not certified properties or process validation. We test digital geometry only, no printing.

## Method
A 7x7 square cell board contains two distinct interior single-cell holes, constrained to Chebyshev center separation at least two grid units. All other cells remain occupied. Each has 47 occupied cells and 36 unit boundary edges (28 outside and 8 around holes). Define outer ligament as the minimum occupied-cell count along an orthogonal line from either hole to the exterior. Compute it as min(r,c,6-r,6-c) for each hole, with zero-based positions. Group by Manhattan center separation, not physical hole clearance or stiffness.

## Results
All 228 eligible unordered hole pairs were enumerated. Minimum outer ligament is one cell in 212 cases, two cells in 16. Seven separation classes (2..8) occur; three (2,3,4) mix both ligament values despite fixed area and total boundary length. The alternate oracle counts boundary edges and nearest outer-ring Manhattan distance independently. Equal bulk summaries and equal separation can fail to characterize a local geometric allowance. No claim of load capacity, certified fit, structural strength or performance at actual scale.

## Near-term feasibility
Illustrative pitch 2 mm gives a 14 x 14 mm digital plaque, nominal square holes 2 mm wide and 2 or 4 mm modeled outer edge allowance. This is an assumed grid resolution, not a measured printable minimum; thickness and printer process unspecified. Required resources for the present study: ordinary computer, standard Python (free) and integer arithmetic; no physical bill of materials, purchases or printer presumed. Optional future purely decorative noncritical physical comparison would require authorized access to a consumer FFF printer, ordinary safe compatible material, slicer and measurement tool; equipment calibration, tolerance, time and material cost unknown. No physical procedure proposed. Free alternative: use virtual grid/CAD preview alone. A measured printable minimum feature and tolerance must be separately established rather than extrapolated from 2 mm cells; no claim about nanofabrication.

## Limits and reproduction
Boundary distance ignores corner effects, layer anisotropy, curved paths, shrinkage and material deformation. A different digital hole shape or continuous geometry may require a different metric. The finding is falsified by a disagreement between exact board enumeration and boundary oracle. A future controlled noncritical measurement would test the separate hypothesis that the digital distinction persists; it may not. CODE.py / RESULTS.json / TEST.py reproduce the formal result. Same-author alternate oracle, external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-052-CODE.py
python3 MMM-MAT-052-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Prusa manufacturer documentation confirms tolerance depends on orientation, geometry, calibration, settings and material. Grid counts and alternative boundary check agree; not physical tolerance or safety qualification.
