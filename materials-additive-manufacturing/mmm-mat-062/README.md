# Fixed axis-aligned summaries can conceal diagonal bounding-box area in virtual decorative masks

**SHS release MMM-MAT-062 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM · 29 December 2026 · accessible additive manufacturing methods · SHS internal review completed; external disciplinary review pending

Kim, Rosen, Witherell and Ko (2018), *A design for additive manufacturing ontology to support manufacturability analysis*, [NIST publication](https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis), distinguishes features, geometry, process and material parameters. We study only a geometric pre-screening descriptor, not process capability or certification.

Enumerate six unit squares sharing orthogonal edges in a labeled 4×4 lattice (496 connected masks). Group by perimeter and sorted axis-aligned bounding spans. For global axes at 45 degrees, the coordinate projections x+y and x−y each require division by sqrt(2); full square corners extend each integer-origin projection range by two. Twice the rotated bounding-box area therefore equals the product of these extended ranges. The six groups include five with nonconstant diagonal box area. At perimeter 12, spans 3×3 (96 masks), diagonal area ranges 10 to 12.5 square lattice units. At perimeter 14, span 3×4, twice the diagonal box area ranges 21 to 36. This does not measure hull area, minimum over all orientations, build time, strength or deposited material.

An independent connected-growth enumeration and direct full-corner projections reproduces all extrema. A virtual decorative silhouette can be screened at zero incremental software cost using existing Python 3, standard library; no printer assumed or purchased. Reference scale is a freely chosen lattice unit p in mm: rotated bounding area scales as p². One cell edge is the minimum modeled feature; actual minimum reliable feature and tolerance unknown without a specific machine, material, slicer and independent measurement. Required resources for this result are a computer and Python, seconds of runtime for this finite family. No physical BOM; optional later non-critical coupon would require available printer/appropriate ordinary material and dimensional measurement, prices and feasibility unknown. Free alternative is virtual geometry. The finding is not empirical, no design is certified and no safety-critical use is contemplated. Falsifier: another exact corner enumeration disagrees. Alternative arbitrary rotation/packing and actual clearance require separate analysis.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-062-CODE.py
python3 MMM-MAT-062-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 supports distinguishing features from process parameters. Exact corner projection and independent connected growth confirm all six groups and extrema; only fixed 45-degree bounding area, not optimal orientation or printability.
