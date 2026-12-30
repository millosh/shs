# Marker-site separation capacity is not identified by area, perimeter and orthogonal spans

**SHS release MMM-MAT-071 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — virtual additive-manufacturing design methods note, 2026-12-30; pending independent review.

## Context and question
Kim, Rosen, Witherell and Ko (2018), *A Design for Additive Manufacturing Ontology to Support Manufacturability Analysis*, ASME IDETC/CIE, NIST publication record https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis, separates design features, process and material parameters as constraints on manufacturability. We test one geometric design constraint independently of any physical process: on a small connected decorative motif, can maximum separated one-cell marker capacity be recovered from total area, boundary length and orthogonal spans?

## Methods
Enumerate all six-cell orthogonally connected masks in a 4×4 square grid, including different positions and rotations. The digital perimeter is four times area minus twice the edge-sharing pair count. A marker occupies one cell; no two marked cells may share an edge. Enumerate all subsets to find maximum independent-set size; group by ordered width, height, perimeter. Independent verification generates connected masks by successive cell growth and enumerates maximum matchings of the bipartite adjacency graph; by König's theorem, maximum independent-set size equals cell count minus maximum matching size.

## Results
496 masks fall into ten summary classes; eight classes have both capacity 3 and capacity 4. For example, the 3×3 span and perimeter 12 class contains 64 masks with capacity 3 and 32 with capacity 4. The full rectangular 2×3 and 3×2 classes identify capacity at 3. Full histogram and exhaustive verification accompany this note. The modeled size of each marker is one pitch, and the lack of orthogonal adjacency is an exact nominal constraint; diagonal adjacency is allowed. This is not a demonstrated optical, mechanical or printability result.

## Near-term feasibility and resource account
No purchase, printer or external service needed: a standard-library Python interpreter, small 16-cell virtual grid and ordinary computer are sufficient; the reference and check run within seconds on the tested workspace. Incremental material cost is zero for digital evaluation. A physical decorative, non-load-bearing implementation would require a compatible existing consumer printer, noncritical ordinary filament, a calibrated feature/pitch model and appropriate measurement resources; availability, physical cost, time, minimum useful feature and tolerances are unknown and deliberately not estimated. Free alternative: evaluate the mask digitally or on a paper grid. A physical marker and gap would require actual printer-specific width, clearance and tolerance verification; diagonal distance, anisotropy and surface adhesion are not represented. No certified or safety-critical use.

## Alternatives and falsifiers
Different separation neighborhoods, variable marker sizes, continuous spacing and process-dependent error can change capacity. Falsify the exact model result by a valid fifth marker assignment in the tested family, or a matching oracle disagreement. For transfer to a physical design, test a benign calibrated noncritical artifact and reject a model that fails to predict measured separation. No printing or measurements took place. The practical conclusion is to retain adjacency or explicit layout evidence, not infer this constraint from coarse geometry alone.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-071-CODE.py
python3 MMM-MAT-071-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 supports geometric feature scope. Connected growth and matching via Konig's theorem agree with max independent-set enumeration; adjacency is explicit and no physical marker/printing performance is certified.
