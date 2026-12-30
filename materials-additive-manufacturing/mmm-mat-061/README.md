# Equal decorative mask area, perimeter and spans do not identify convex-hull area

**SHS release MMM-MAT-061 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · additive manufacturing geometry methods · SHS internal review completed; external disciplinary review pending.

Kim, Rosen, Witherell and Ko (2018), [A design for additive manufacturing ontology to support manufacturability analysis](https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis), relates design features to process and material parameters. Our digital geometry experiment deliberately isolates a shape descriptor: the convex hull of a union of unit squares, not the performance of a printer.

Enumerate six-cell four-connected subsets of a labelled 4×4 grid, grouping by exposed-edge perimeter and horizontal/vertical spans; area is always six unit squares. Compute the hull of all occupied cell corners using a monotone-chain construction and evaluate its area by the shoelace sum (store twice-area as an integer). The alternate algorithm generates masks by connected growth and determines all directed supporting edges by half-plane and collinearity tests, summing determinants. No discretization or floating-point uncertainty enters the reported area.

Of 496 masks in ten summary classes, five have multiple hull areas. One class with perimeter 12 and spans 3×3 admits hull area 7 or 7.5 unit squares, so convexity deficit (hull area minus occupied area) is 1 or 1.5. Exact witnesses and other classes are recorded in RESULTS.json. Equal bounding rectangle area, perimeter and actual area thus do not suffice to determine convexity deficit. This differs from earlier maximum-rectangle and local-turn descriptors; neither is a substitute for the convex-hull calculation. A hull includes unoccupied regions by definition and is not necessarily an achievable part.

Near-term feasibility: virtual masks and tests require Python 3 standard library, existing computation only, zero extra material. Illustrative 1 mm pitch gives six mm² occupied area, maximum dimensions 4×4 mm, nominal single-cell feature 1 mm, not a verified printable minimum. No printer, material or purchase assumed. Physical Bill of Materials if tested later: suitable CAD/slicer, compatible ordinary filament, available calibrated printer and dimensional measurement equipment. Time, tolerance, actual useful feature size and incremental material price unknown; virtual inspection is the zero-extra-material alternative. The hull metric does not establish strength, extrusion, dimensions, tolerance or time. Falsifier: independent support-edge method differs, or actual measured applicability fails. Decorative non-safety-critical scope only, no fabrication instruction. Same-author independent-method checks; independent materials review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-061-CODE.py
python3 MMM-MAT-061-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 supports feature description. Monotone chain and independent supporting-edge calculations agree on exact doubled areas and five ambiguous groups; no physical part or tolerance certification.
