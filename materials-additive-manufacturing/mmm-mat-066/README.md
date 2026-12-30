# Equal digital perimeter and spans do not fix straight-strip packing capacity

**SHS release MMM-MAT-066 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · virtual decorative geometry note · 2026-12-30

**Abstract.** For a six-cell connected virtual mask, equal digital perimeter and bounding spans may allow zero to two disjoint straight three-cell slots. We test this discrete geometric requirement prior to, and distinct from, any manufacturability claim.

## Context
Kim et al., *A Design for Additive Manufacturing Ontology to Support Manufacturability Analysis*, NIST (2018), [publication page](https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis), motivates describing design features separately from process constraints. This study uses no printer measurements or material property claims.

## Methods
Enumerate six occupied cells connected by orthogonal edges in a 4×4 nonperiodic lattice. Group by exposed-edge perimeter and sorted axis spans. A straight slot is three consecutive horizontal or vertical occupied cells; two slots cannot share a cell. Maximum packing is zero, one or two, since the total area is six. Test all slots; independent growth from singleton masks and complementary bitmask slot oracle checks every result.

## Results
496 masks satisfy connectivity and comprise six summary classes. Two classes are ambiguous. Perimeter 14 and spans 3×4 allow capacities zero (8 masks), one (168), and two (24). The maximum observed spread is two. Thus those summaries alone do not identify packing of this particular shape.

## Feasibility and limitations
Use a screen-only grid or freely drawn paper diagram as the zero-additional-cost alternative if the computer or paper is already available. Nominal cell side p is a symbolic scale; nominal strip is 3p by p. Physical minimum useful feature size, clearance, tolerance, material, orientation, actual cost and printer access are unknown. No consumable or print time is measured. Python 3, no additional dependencies, is sufficient for the virtual calculation; hypothetical print bill of resources would require an available printer, suitable ordinary stock and calibration, neither assumed nor requested. No physical test, equipment purchase, machine action or safety-critical part. Continuous or diagonal placement, clearances or other strip sizes can change the result. A physical claim would require separate process-specific measurement and qualification; the finite claim is falsifiable by alternate enumeration.

The result may inform offline decorative layout screening, not a manufacturability certificate. CODE, RESULTS and independent-algorithm TEST supplied; no independent expert review or novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-066-CODE.py
python3 MMM-MAT-066-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 confirms feature/process distinction. Connected growth and complementary slot bitmask oracle agree including zero/one/two capacity distribution; only discrete nonphysical slots, no printable clearance.
