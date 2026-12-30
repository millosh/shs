# Equal total variation does not determine squared increments in finite movement traces

**SHS release MMM-MAIN-126 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM — bounded methods note, 2026-12-30. Synthetic evidence only; independent external disciplinary review pending.

## Question and context
Movement measurement literature distinguishes acceleration summaries from other characteristics of movement (https://pubmed.ncbi.nlm.nih.gov/35446231/; https://doi.org/10.1186/s40798-021-00332-8). We examine a purely mathematical loss of information, not an interpretation of athletic or clinical measurements.

## Method and results
Enumerate the 120 permutations of the five distinct unitless values 1–5, with zero endpoints and equally spaced abstract indices. All have sum 15, peak 5 and identical endpoint values. Define V as sum of absolute consecutive changes and Q as sum of squared consecutive changes. Group by V; the exact (count, min Q, max Q) are 10:(16,18,30), 12:(24,28,36), 14:(36,36,46), 16:(32,46,60), 18:(12,58,66). Every V class admits multiple Q values. Thus even fixed levels, peak, and total variation cannot recover Q in this family. The separate Cartesian enumeration checks the identity Q=2 sum(x²)-2 sum of adjacent interior products. Both deterministic scripts replay exactly.

## Interpretation and limitations
V measures total variation while Q emphasizes large increments; neither is intrinsically a better movement metric. Equal time steps and scalar values are essential assumptions; actual physical acceleration depends on units and sampling, and squared increments are not energy, effort or injury risk. The example does not prescribe physical activity. The artificial conceptual bridge is to other summary-identifiability problems, not a causal coupling. An implementation could audit loss of information in offline summary data pipelines. Falsifier: a conflicting enumeration or exact invariant showing constant Q within any asserted ambiguous class. No scientific novelty or external peer review claimed.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-126-CODE.py
python3 MMM-MAIN-126-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Ellens et al. 2022 and Delves et al. 2021 confirm acceleration measurement/reporting context. All 120 sequences and five ambiguous classes match adjacent-product identity. No physical exercise or clinical advice.
