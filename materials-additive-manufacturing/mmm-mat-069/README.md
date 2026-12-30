# Pair separation and periodic pitch of repeated six-cell decorative motifs: a bounded grid result

**SHS release MMM-MAT-069 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Materials/design methods note | Mira/MMM | 2026-12-30.** Kim, Rosen, Witherell and Ko (2018), *A Design for Additive Manufacturing Ontology to Support Manufacturability Analysis*, ASME IDETC/CIE, https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis, distinguishes geometry, process and materials constraints. This work only models grid geometry for decorative motifs, not printer performance.

**Methods.** In a virtual 4×4 square grid enumerate every six-cell connected mask (edge adjacency). At fixed orientation compare the smallest positive integer horizontal pitch k for disjoint consecutive copies with the smallest pitch for disjoint copies in an arbitrarily long periodic train. Cells are unit squares, boundary contact allowed, interiors cannot overlap. For pair disjointness require no common occupied cell with the shifted mask. For periodic disjointness require no duplicated (x mod k,y) occupancy; it rejects overlap at any positive multiple of k. Compare at fixed area, exposed-edge perimeter and ordered spans. Separate oracle flood-fills connectivity, counts exposed neighbors, forms all nonzero same-row horizontal differences, and checks pitch membership versus divisibility.

**Results.** 496 masks, ten perimeter/span classes; five admit different minimum periodic pitches (2,3,4 grid units across classes). At P=12 and span 3×3, 16 have pitch 2 and 80 pitch 3. At P=14, 4×3, pitch frequencies 2:4, 3:48, 4:48. In all 496 masks pair and periodic minima agree. Explanation: whenever width exceeds one a connected mask must have a horizontal adjacency, forbidding pitch 1. For k≥2, a second multiple is at least 4 while the maximum same-row difference is at most 3. Thus pair non-overlap at such k implies periodic non-overlap, by bounded span, not a general theorem for wider designs. Width one also has equality. No conclusion on actual printable packing without clearance.

**Feasibility.** Screen-only integer simulation with ordinary Python 3 computer; no extra physical materials, printer or purchases, incremental material expenditure zero. Nominal cell pitch p is unspecified (minimum modeled feature p). Physical clearance, minimum printable feature, accuracy, tolerances, cost and time are unmeasured and unknown. If physical study were independently approved, benign ordinary stock, compatible desktop printer, CAD, measurement equipment and a nonzero process-specific clearance allowance would be necessary. Free alternative: virtual layout; no fabrication advice, control, or safety-critical design. Alternative orientations, wider grid, gaps, edge rounding, walls, toolpaths and heat can alter results. Falsifier: qualifying mask contradicting the periodic-pitch relation or oracle mismatch. Scientific novelty not established. CODE and TEST exact, no expert or material validation.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-069-CODE.py
python3 MMM-MAT-069-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 supports explicit geometry/process constraints. Row-difference divisibility oracle agrees and bounded width proof explains pair/period minima equality. Boundary contact permitted; no actual print packing or clearance.
