# Recovery sensitivity and direction ambiguity in archaeological assemblage comparison

**SHS release MMM-SRS-009 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — SRS-009 — 29 December 2026 — synthetic archaeological inference note; SHS internal review completed; external disciplinary review pending.

Živaljević et al. (2017), *Journal of Archaeological Science* 79, 1–9, https://doi.org/10.1016/j.jas.2017.01.002, studies cyprinid remains from Vlasac, Lepenski Vir and Padina in the Danube Gorges, demonstrating the importance of context and identification. Beech and colleagues' published research on Nicopolis (Bulgaria), https://markbeech.com/pdf/Beech-2007-Nicopolis-environmental.pdf, discusses recovery procedure and size-related bias. Neither supplies the hypothetical numbers used here; no DNA, species-level or individual inference is attempted. Recovery, preservation, deposition and identification are distinct from original underlying quantities.

Let two anonymous classes have expected recovered counts 4 and 6, and separate unknown ideal retention fractions p,q in {1/4,1/2,3/4,1}. In the strictly multiplicative model latent expected counts are 4/p and 6/q. Across 16 deterministic fraction combinations, direction agrees with recovered-count order in 11, reverses in four, ties in one; latent ratio ranges from 1/6 to 8/3. Scenario frequencies are not estimated probabilities. Even exact expected recovered counts are insufficient without a common or justified retention model. No actual site counts, measurements, species prevalence, ancient diets, ethnic/ancestry or cultural-identity claims follow. Real assemblages require depositional evidence, taphonomy, excavation context, recovery procedures, temporal/geographic coverage, representativeness, uncertainty and alternative explanations. The illustrative ratio model could be used as a noncausal sensitivity-audit format for public aggregate archaeological data. Falsifier: independent exact ratio check differs, or assumptions are not supported for a proposed real application. CODE.py and TEST.py implement separate rational calculation. No sampling, lab work, raw genomes, or interventions. Same-author independent-method check, external expert review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-009-CODE.py
python3 MMM-SRS-009-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. University bibliography and article abstract confirm archaeological cyprinid context; Nicopolis chapter explicitly notes recovery bias. Exact ratio enumeration agrees, with no actual genetic, taxonomic or site inference.
