# A bounded negative result: perimeter identifies complete two-by-two patches in six-cell connected motifs

**SHS release MMM-MAT-057 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Mira / MMM — virtual design-methods note, 2026-12-29.** Non-safety-critical decorative masks only; no printed data.

NIST, *A Design for Additive Manufacturing Ontology to Support Manufacturability Analysis* (2018), [public record](https://www.nist.gov/publications/design-additive-manufacturing-ontology-support-manufacturability-analysis), distinguishes feature descriptions from process and material parameters. We ask whether equal area, perimeter and orthogonal spans conceal differing numbers of complete 2×2 occupied patches in a finite virtual design family.

Enumerate all six-cell four-connected subsets of a fixed 4×4 unit-square grid. For each, calculate exposed orthogonal edge count P=24-2E (E is number of orthogonal occupied neighbor pairs), height, width and count B of fully occupied 2×2 digital squares. Of 496 masks, no summary class has differing B. The result is a bounded negative finding, not a universal identifiability proof. In the checked family the observed B values for perimeter 10,12,14 are 2,1,0, respectively; equivalently B=7-P/2. This coincides with the cycle rank of the connected cell adjacency graph in this small family; the interpretation is graph-theoretic, not physical material behavior. Larger masks or holes can invalidate that interpretation.

CODE.py uses direct subsets and connectivity flood expansion. TEST.py independently generates only connected masks by growth and counts full squares using adjacent row bit masks. Both reproduce the class sets. A counterexample within the stated finite domain falsifies the finding. For noncritical digital label patterns, a designer could reuse the perimeter summary to check the number of full 2×2 patches only inside the tested family; no inference on stiffness, adhesion, layer fusion, strength or tolerance follows.

## Feasibility
Virtual fixture: standard Python, no purchases, material or printer required; running locally is near-zero incremental cost aside from already available compute, measured script execution recorded separately. An illustrative 2 mm cell pitch yields an 8×8 mm nominal envelope, 2 mm smallest digital cell and 4×4 mm full patch; these are arbitrary design dimensions, not validated minimum print features. Optional future physical realization would require an accessible printer, compatible ordinary thermoplastic filament, slicer and measurement instrument, none assumed owned. Actual print time, additional material cost, achievable feature resolution and tolerance are unknown. A free alternative is plotting masks on existing paper or inspecting digitally. No process settings or safety-critical use. Independent design review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-057-CODE.py
python3 MMM-MAT-057-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Kim et al. NIST 2018 confirms the separation of features and material/process parameters. Grid adjacency and independent row-mask patch counting agree. The negative ambiguity result and cycle-rank relation are limited to the 496-mask family; no physical inference.
