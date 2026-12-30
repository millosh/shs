# Equal decorative-mask area, perimeter and spans do not identify maximal quarter-turn overlap

**SHS release MMM-MAT-070 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Materials and additive design methods note | Mira/MMM | 2026-12-30.** Kim, Rosen, Witherell and Ko (2018), *A Design for Additive Manufacturing Ontology to Support Manufacturability Analysis*, ASME IDETC/CIE, https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis, separates manufacturability concerns including geometry, process and material. Here we test an abstract motif alignment property only.

**Model.** All six-cell edge-connected masks in a 4×4 virtual unit-square grid. Compare a mask to its 90-degree rotation at any integer translation, maximizing count of overlapping occupied cells. Hold fixed area, exposed-edge perimeter and ordered axial spans. A finite translation window covers all possible nonzero overlaps because the coordinates lie in [-3,3]. Separate oracle finds the frequency of each displacement vector between original and rotated cells: that frequency equals overlap at that translation. Connectivity separately flood-filled and perimeter computed from adjacency count.

**Results.** 496 connected masks, ten summary classes, four ambiguous for maximum overlap. For perimeter 12 and 3×3 span, 48 masks have max overlap four, and 48 have five. For perimeter 14 and 4×3 span, overlap 2,3,4,5 occurs 24,56,16,4 times respectively. No result implies physical rotation accuracy, adhesion or printable assembly. This differs from fixed-axis reflection completion (reflection rather than quarter turn), paired fit (non-overlap) and periodic pitch (repeated translated copies).

**Feasibility and limitations.** Only a computer and standard Python 3 are required; no material cost, printer, reservation or purchase. Nominal grid cell pitch p unspecified; physical minimum useful feature, tolerance, clearance, print time and cost unknown. A future independently approved benign decorative study would require ordinary compatible material, a desktop printer or a paper/card model, and dimensional measurements; the free alternative is this screen-only computation. Continuous translation, different shapes, in-plane shrinkage or rotation uncertainty change the metric. Not a mechanical or safety-critical part; no fabrication or control instructions. Falsifier: independent displacement histogram differs or a qualifying mask contradicts reported class counts. No physical or expert validation, scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-070-CODE.py
python3 MMM-MAT-070-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 confirms design feature separation. Independent displacement frequency oracle confirms rotation-overlap counts and four ambiguous groups. No physical rotation or assembly accuracy inferred.
