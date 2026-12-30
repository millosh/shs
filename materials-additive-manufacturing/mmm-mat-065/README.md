# Equal virtual mask area, perimeter and span do not determine minimum one-step marker coverage

**SHS release MMM-MAT-065 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM · 30 December 2026 · computational design methods note

## Question
For a noncritical miniature decorative grid, how many occupied cells must be selected as abstract annotation centres if each covers its own and orthogonally adjacent occupied cells? Graph domination is a standard combinatorial concept (Weisstein, *Minimum Dominating Set*, https://mathworld.wolfram.com/MinimumDominatingSet.html). The NIST additive-manufacturing design ontology discussion (https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis) motivates separating geometric description from process qualification. No prediction of physical material properties.

## Method
Enumerate all 6-element subsets of a 4×4 square lattice; retain orthogonally connected masks. Compute area=6, digital exposed-edge perimeter P=24−2E, unordered bounding-box spans. Find smallest nonempty subset D such that every occupied cell belongs to D or neighbours a member of D. Check with separate connected growth enumeration and bitmask union of closed neighbourhoods.

## Result
496 masks; all have domination number 2 or 3. In the six perimeter/span groups, two ambiguous: P14/span3×3 has 64 masks with two and 16 with three; P14/span3×4 has 152 with two and 48 with three. Others have two throughout. A 3×3 witness at coordinates (0,0),(0,1),(0,2),(1,0),(1,2),(2,0) needs two; (0,0),(0,1),(1,1),(1,2),(2,0),(2,1) needs three. Bounds are valid only for the specified graph, not nozzle coverage or material continuity. The two algorithms agree on all 496.

## Near-term feasibility and limits
Resource bill: Python 3 standard library, grid data generated in code, ordinary computer already available for computation; incremental software acquisition cost zero assuming existing computer, execution seconds. Optional physical demonstration not required; no printer assumed. Grid pitch p is arbitrary, nominal occupied-cell width p, spans up to 4p; no minimum useful physical feature or tolerance measured, and printer/material cost unknown. A free visual grid on screen or ordinary paper is the alternative. Actual feature pitch would depend on verified equipment, material, orientation and tolerances; no design release, machine setting, physical output or safety-critical use. Relaxed adjacency (diagonals, multiple-layer geometry, continuous centres) changes the optimization. A contradictory independent finite enumeration falsifies the model. Empirical validation would need dimensionally measured prints and justified coverage criterion, not undertaken here.

## Reproduction
Companion CODE.py, TEST.py and logs; deterministic, no external data or hardware. No claim of new graph theory.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-065-CODE.py
python3 MMM-MAT-065-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. NIST Kim et al. 2018 and MathWorld minimum dominating set confirm the cited context and graph definition. Connected growth and neighborhood bitmask oracle agree on all groups and witnesses; no physical coverage, nozzle or material claim.
