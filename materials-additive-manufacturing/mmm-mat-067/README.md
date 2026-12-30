# Equal digital perimeter and bounding spans need not fix orthogonally convex completion cost

**SHS release MMM-MAT-067 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · virtual decorative geometry methods note · 2026-12-30

**Abstract.** Six-cell connected decorative masks with identical perimeter and spans can differ by one added cell in their minimum row-and-column contiguous completion. The exact finite result separates geometric summaries from one stipulated layout property.

## Context
Kim, S., Rosen, D. W., Witherell, P., and Ko, H. (2018), [A Design for Additive Manufacturing Ontology to Support Manufacturability Analysis](https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis), distinguishes design features, process and material parameters. We use an offline idealized grid, not a print-process model.

## Method
Enumerate six occupied cells with orthogonal connectivity in a nonperiodic 4×4 grid. Group by exposed-edge perimeter and sorted axis spans. Require each occupied row and column of the completed mask to contain a contiguous interval. Add cells only. Every admissible superset must fill gaps between existing same-row and same-column cells. Iteratively performing mandatory fills terminates in at most ten strict additions; induction shows every feasible superset includes the closure. Thus closure minimizes added cells. Independently enumerate all 65,536 lattice subsets, select row-column-contiguous supersets, and check their minimum area increase for each connected mask.

## Results
496 connected masks, six summary classes. One class ambiguous: perimeter 14, spans 2×4; 48 require one added cell and 12 require two. Maximum observed spread one. Other classes determine the completion cost within this family. The result is exact digital geometry and does not certify a physically printable design.

## Feasibility and limits
Screen-only representation using Python 3 is sufficient, zero additional cost if computer available; free paper-grid alternative. Nominal side p is symbolic, useful physical feature size, dimensional tolerance, material properties, process orientation, printer availability, print time and increment cost unknown. Any physical interpretation requires measurement and appropriate process calibration; no purchase or fabrication. For an existing device and ordinary suitable stock only a later separately approved noncritical decorative study could establish tolerances. Continuous geometry, diagonal connectivity, permitted removals or gaps, and different objective may change the result. The formal falsifier is a smaller admissible superset or alternate enumeration contradiction. Not a recommendation for structural, electrical, medical or safety-critical uses. Same-author alternate check, not independent expert validation.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-067-CODE.py
python3 MMM-MAT-067-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 supports design feature context. Mandatory row/column gap closure is minimal by induction and is independently checked against all lattice supersets; exact digital result only.
