# Single-pass adjacency traversal of decorative virtual masks at fixed perimeter and spans

**SHS release MMM-MAT-064 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM, 2026-12-30 — bounded geometry methods note, no physical print.

## Background
Kim et al. (2018), NIST design-for-additive-manufacturing ontology (https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis), distinguishes geometric features and process/material properties. This abstract study tests whether six occupied cells admit a visit to each cell exactly once with orthogonal adjacency, rather than finding a printer toolpath.

## Model and result
Enumerate 6-cell subsets of a 4×4 grid, retain four-connected ones, group by exposed unit perimeter and sorted axial spans. A Hamiltonian path is a six-cell ordering with consecutive cells edge-adjacent. Of 496 connected masks, five of six groups contain both feasible and infeasible masks. At perimeter 14 and spans 3×4, 80/200 are feasible; at perimeter 10 and spans 2×3 all 12 are feasible. Connected growth and a full permutation test independently verify each class. This path property differs from shortest-path diameter, which the immediately prior geometric question examined.

## Practical boundary
A paper grid or free standard-library computation is sufficient; incremental cost zero assuming existing computer/paper, no equipment purchased. One cell side L is an abstract minimum feature; no physical L, tolerance, print time or material cost inferred. Physical testing would require a benign noncritical decorative sample, existing ordinary printer/material and measurement resources; actual feature resolution, tool width and cost unknown. Repeated visits, diagonal moves or continuous tool motion can change feasibility. No physical toolpath, loads, strength, hardware operation or certified manufacturability claimed. Falsifier: disagreement in the exhaustive permutation oracle. Independent review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-064-CODE.py
python3 MMM-MAT-064-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 confirms design/process separation. Connected growth and permutation oracle match six-cell Hamiltonian path counts including 80/200 in the 3x4 class; no physical printer toolpath or actual manufacturing advice.
