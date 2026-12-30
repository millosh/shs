# Equal pooled abundance and unequal stratified two-label detection

**SHS release MMM-MICRO-026 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MICRO-026 — 29 December 2026 — synthetic microbiome sampling methods note; SHS internal review completed; external disciplinary review pending.

Gotelli and Colwell (2001), “Quantifying biodiversity: procedures and pitfalls in the measurement and comparison of species richness,” https://sep.csumb.edu/class/ENVS550/s3/lit/LinearModels/2001/Gotelli%2BGolwell_2001_Richness.pdf, distinguishes individual- and sample-based richness comparisons and emphasizes aggregation. We use anonymous label counts only; no organisms, human samples, specimen handling, clinical result or intervention. Consider two independent abstract strata of four items each, A counts a,b in 0..4. Compare the probability of observing both labels under one uniform draw from each versus two uniform draws without replacement from their pooled eight items. The first probability is [a(4-b)+(4-a)b]/16; the second is (a+b)(8-a-b)/28. Sampling is purely mathematical.

Across 25 configurations the balanced two-stratum probability is higher in 12, equal in six and lower in seven. Holding the pooled counts 4A/4B, pooled probability is 4/7 for all five splits, whereas balanced probability for splits (0,4),(1,3),(2,2),(3,1),(4,0) is 1,5/8,1/2,5/8,1. Thus the comparison reverses even with fixed pooled counts. Neither protocol is globally superior: these probabilities describe different target designs, not bias unless a target is specified. Real microbiome inference depends on sample identity, sequencing depth, ecology, dependence, detection and absolute abundance; this example does not establish any healthspan or disease claim. Preserve sampling scope and stratum metadata, and distinguish pooled diversity from stratum-aware observation.

Falsifier: enumeration differs from the exact product and hypergeometric formulas or violates the stated uniform-draw assumptions. CODE.py enumerates pairs; TEST.py independently computes rational probabilities. No costly or experimental procedure suggested, no novelty claim about elementary probability. Same-author verification; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MICRO-026-CODE.py
python3 MMM-MICRO-026-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Gotelli and Colwell's article distinguishes individual- and sample-based richness and sampling aggregation. Rational product and hypergeometric formulas corroborate anonymous two-label fixture; no organism or clinical result.
