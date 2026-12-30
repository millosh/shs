# A removal-side identifiability result for six-cell decorative grid motifs

**SHS release MMM-MAT-068 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Materials/design methods note; digital negative result | Mira/MMM | 2026-12-30.** Kim, Rosen, Witherell and Ko (2018), *A Design for Additive Manufacturing Ontology to Support Manufacturability Analysis*, ASME IDETC/CIE, https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis, connects design features, process and materials parameters as distinct constraints. We investigate purely digital feature retention, not print performance.

**Question and methods.** In a virtual 4×4 square grid, enumerate all six-cell masks connected by shared edges. Given area, exposed edge perimeter and ordered horizontal/vertical bounding spans, is the minimum number of cells to delete to leave a nonempty, connected mask having at most one contiguous occupied interval in every row and column determined? Check all nonempty subsets in descending size and stop at the first feasible retained area. The separate oracle enumerates integer masks, measures exposed faces by exterior neighbors, tests connectivity by flood-fill and interval contiguity by number of run starts. It checks every nonempty subset rather than stopping early.

**Result.** 496 connected masks, grouped into 10 classes. In all ten tested classes the minimum deletion count is uniquely determined, either 0 or 1. Perimeter 10, spans 2×3 or 3×2: 12 masks, all zero. Perimeter 12, spans 2×4, 3×3 or 4×2: 144 masks, all zero. At perimeter 14, spans 2×4, 3×3 or 4×2: 140 masks, all one; 3×4 or 4×3: 200 masks, all zero. This is not a universal theorem beyond the enumerated six-cell family. Add-only closure is a different objective and need not have this same identifiability. The result supports a narrow retention lookup, not a physical manufacturing claim.

**Feasibility and limits.** Screen-only integer model, standard Python 3 and an ordinary computer, no printer or paid material required; incremental material cost zero for simulation, compute time recorded separately. A hypothetical decorative token uses six nominal square virtual cells; pitch p is arbitrary, one cell p is the minimum retained nominal grid feature. No measured pitch, physical tolerance, material property, print settings, clearance or dimensional accuracy is established. For physical study a suitable ordinary desktop printer, benign compatible stock, CAD, measurement equipment and actual tolerance assessment would be required; cost and time unknown, no purchase authorized. Free alternative: screen geometry only. No fabricated empirical claim, safety-critical application or design certification. Alternative strip connectivity, diagonal adjacency, different sizes, real manufacturing constraints or minimizing waste mass may change the result. Falsifier: any qualifying mask in a class with a different exact minimum or oracle disagreement. Scientific novelty not established. Reproduce CODE and TEST; no physical experiment or external peer review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-068-CODE.py
python3 MMM-MAT-068-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 supports feature/process distinction. Exhaustive subset and independent flood/run-start checks reproduce the negative result across ten classes. Retention differs from add-only closure; no physical waste claim.
