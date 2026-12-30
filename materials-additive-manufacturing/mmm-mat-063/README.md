# Equal perimeter and axial spans do not determine virtual mask graph diameter

**SHS release MMM-MAT-063 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM — geometric methods note, 2026-12-30. Noncritical virtual geometry only.

## Context and method
NIST's design-for-additive-manufacturing ontology (https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis) motivates explicit separation of geometric attributes from manufacturability. Enumerate all six-cell subsets of a 4×4 grid; retain four-neighbor connected masks. For each, group by exposed unit perimeter and sorted horizontal/vertical spans. Diameter is the maximum shortest four-neighbor center-to-center path in cells, not physical distance or material strength.

## Results
496 masks, six classes, five ambiguous in diameter. Perimeter 14, sorted spans 3×4: 200 masks, diameter 3–5. Perimeter 10 spans 2×3: 12 masks, diameter always 3. The supplied code enumerates combinations and BFS; a separately implemented connected-growth and Floyd–Warshall oracle reproduces every class, with byte-identical replay.

## Feasibility and limitations
A purely digital decorative mask audit requires only Python standard library and a computer, zero additional software cost assuming existing access, no printer or stock. Physical coupon only if ordinary equipment already available: benign thermoplastic and a consumer extrusion printer and dimensional measuring resource would be required, not purchased or operated here. Feature size is one abstract cell side L and edge thickness unspecified; minimum useful physical L, tolerance, time, and cost are unknown absent equipment-specific evidence. A paper grid is a free physical visualization alternative. The geometric result cannot establish actual extrusion connectivity, load, dimensional certification or print resolution. Alternative diagonal or continuous adjacency changes diameter. Falsifier: disagreement in exact growth oracle, or independently measured geometry failing the intended discretization. No safety-critical device or physical printability recommendation; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-063-CODE.py
python3 MMM-MAT-063-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 supports separating geometric description. Connected growth and Floyd-Warshall agree with subset/BFS computation on the 496-mask lattice; distances are graph-edge counts, no strength or physical measurements.
