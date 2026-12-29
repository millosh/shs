# Distinguishing two-face correspondence from planar symmetry in documenting Pirot kilim knowledge

**SHS release MMM-SRF-002 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Cultural documentation and formal methods note. Credit Pirot-region weavers, historically women transmitting weaving skills, and the Serbian Ethnographic Museum and heritage documentation. The museum's registry (https://nkns.etnografskimuzej.rs/en/popis-nkns/rug-making-pirot) describes the craft and its changing ornamental organization; Serbia's Intellectual Property Office confirms matching patterns on both faces and reports UNESCO inscription on 2 December 2026 (https://www.zis.gov.rs/en/vesti/2026-pirot-kilim-making-inscribed-on-unescos-list/). These public descriptions are evidence of documented knowledge and recognition, not a complete historical or technical survey.

We ask whether a metadata field asserting correspondence of two faces logically implies a planar mirror symmetry. Under a declared registration between faces, one can assign the same arbitrary pattern to both, including asymmetric patterns. Enumerate eight occupied positions among 16 in a wholly artificial binary square. No observed kilim pattern is used or reproduced. Classify under four rotations and four planar reflections, with orientation explicitly distinguished from face-registration. Compute orbit sizes, one-axis and any-reflection invariance, verify using explicit coordinate maps and Burnside counting.
Results: 12870 artificial masks, 1674 planar equivalence classes; 70 invariant under one specified reflection, 418 under at least one. Orbit counts: {'1': 2, '2': 20, '4': 448, '8': 12400}. An orbit-size-eight witness has no nonidentity symmetry and can still be assigned an identical registered second face.

Alternative reading: viewing the opposite face can reverse coordinates, so the registry must state its convention; geometric symmetry is not woven structure, weaving technique, authenticity, symbolic meaning or practical feasibility. Similar design concepts in other cultures may reflect diffusion or independent development; this abstract model cannot discriminate. Actual archival provenance and practitioner interpretation are necessary for claims about Pirot motifs. Falsifier: transformation census disagreement or evidence that a specific documentation schema conflates these fields by definition. Implementation possibility: separate fields for face correspondence, orientation, planar symmetry, practitioner attribution and rights in an offline catalogue. No pattern copying, reconstruction of an artifact, cultural ownership claim or physical process recommendation. No peer review, no empirical symmetry frequencies, no scientific novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-002-CODE.py
python3 MMM-SRF-002-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Serbian national heritage registry and Intellectual Property Office confirm craft, inscription and matching two-face patterns; UNESCO direct page blocked, qualified this source in text. No motif reproduced. Cross-check: fixed opposed-axis mirror has eight paired positions, choose 4 pairs = 70; sum orbit-size counts divided by respective sizes gives 1,674.
