# Equal digital area and perimeter do not identify central-mirror completion cost

**SHS release MMM-MAT-056 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-MAT-056 — 29 December 2026 — computational noncritical decorative design note, SHS internal review completed; external disciplinary review pending.

Jee, Lu and Witherell (2015), Design rules with modularity for additive manufacturing, Solid Freeform Fabrication Symposium, https://www.nist.gov/publications/design-rules-modularity-additive-manufacturing, motivates explicit modular constraints for design evaluation. We isolate one digital registration rule, not a printer or engineering specification.

Choose six occupied cells of a fixed 4×4 square frame, keep four-neighbor connected masks, and compute area, orthogonal perimeter and occupied row/column spans. Reflection is permitted about either fixed central frame axis. Without removing occupied cells, the minimum number of additions to achieve at least one axis symmetry is min(|R_h(S)\S|,|R_v(S)\S|). Each reflected pair containing just one occupied cell needs exactly one addition. Reflections about shape-local or translated axes are not allowed in this fixture.

There are 496 connected masks and 10 perimeter-and-span classes. Every one of the 10 classes has multiple central-mirror completion costs. In the lexicographically first ambiguous class (perimeter 10, spans 2×3), cells indexed row-major from zero [4,5,6,8,9,10] already meet the horizontal central reflection; [0,1,2,4,5,6] requires two additions under the better of the two central reflections. They are translations of the same rectangle; this is specifically a fixed-registration-frame ambiguity, not intrinsic geometric asymmetry. Independent connected-mask growth and reflection-orbit counting verify class counts and witnesses. The result differs from orientation distinguishability after deletion: it concerns add-only completion relative to fixed reference axes.

Alternative: allow translation, local symmetry axes, removal, or require the completed mask to remain connected, which can alter the optimum (connectivity of completion is not imposed here). Falsifier: orbit oracle differs or a permitted added-cell set improves the stated cost. An offline decorative-layout design audit can distinguish intrinsic shape symmetry from registered symmetry. Illustrative pitch 2 mm; minimum digital feature is one cell, not a print resolution, fit, or tolerance. Free Python 3 on an existing computer; six virtual tiles, zero additional software purchase, electricity and time unknown. Actual material, printer, print time and tolerance cost unknown; paper-grid mockup is a free alternative. No physical print, loads, fasteners, hazardous applications, or certified properties; independent engineering review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAT-056-CODE.py
python3 MMM-MAT-056-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. NIST Jee, Lu and Witherell 2015 confirms modular design constraints as motivation. Connected mask growth and reflection orbit counts agree for all 496 masks. Translation-dependent registration is explicitly distinguished from intrinsic symmetry; no physical tolerance or fabrication claim.
