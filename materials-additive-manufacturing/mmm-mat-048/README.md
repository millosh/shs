# Equal removed voxel volume does not identify exterior-connected voids

**SHS release MMM-MAT-048 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-MAT-048 — materials/additive-manufacturing geometric methods note, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Motivation and model
Investigations of structured infill, e.g. Förster et al., “Mechanical performance of hexagonal close-packed hollow sphere infill structures with shared walls under compression load,” *Additive Manufacturing* (2022), [DOI 10.1016/j.addma.2022.103135](https://doi.org/10.1016/j.addma.2022.103135), motivate distinguishing geometric configuration from aggregate fill. The publisher abstract was consulted 2026-12-29. We do not transfer its measured properties to this fixture. Study a virtual decorative cube of 4×4×4 cubic cells. Remove exactly three arbitrary cells; connectivity is via shared faces only. A void touching any outer face connects to the exterior, and an interior void connects if it has a path through other empty cells. Group configurations by the number of directly exterior-touching void cells, in addition to fixed three-void volume. This is voxel topology, not a transport model.

## Results
All C(64,3)=41,664 void sets were examined. With zero, one, two and three boundary voids, possible exterior-connected counts are respectively {0}, {1,2,3}, {2,3} and {3}. Thus two of four boundary-count classes have ambiguous connected volume. With one boundary void, locations (0,1,1),(1,1,1),(1,1,2) all connect, whereas (0,0,0),(1,1,1),(1,1,2) leave two enclosed. Both have the same nominal solid proportion 61/64; the maximum exterior-connected void difference is two cells.

## Independent check and feasibility
CODE.py performs finite flood propagation; TEST.py uses a separate union-find with an exterior sentinel. Both enumerate all sets and repeat byte-identically in Python 3. Disagreement falsifies the digital connectivity result. Diagonal contact, continuous neck geometry, shrinkage, outline discretization, support, material anisotropy or postprocessing could change physical interpretation. No permeability, strength, mass measurement or empirical print claim follows.

Near-term resources: an existing computer and standard-library Python (no added software cost); a paper grid is a free alternative. For scale illustration only assign a 2 mm cell, i.e. an 8 mm cube, nominal 2 mm feature and 8 cubic mm per cell; zero clearance or tolerance is NOT assumed. Real printer, material, available minimum feature size and tolerance, print time and incremental material cost are unknown. If later independently qualified, ordinary consumer material extrusion could be compared with a benign nonfunctional decorative sample, but fabrication feasibility, enclosed geometry and achievable openings require equipment-specific evidence; desktop resolution is not nanofabrication. No printer required, acquired or operated. No machine instructions or safety-critical application. An offline CAD topology report is the near-term useful artifact; distinct from measured performance or manufacturing readiness. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-048-CODE.py
python3 MMM-MAT-048-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Publisher abstract supports additive-manufacturing void context; finite voxel connectivity and alternate test agree, no material-performance prediction.
