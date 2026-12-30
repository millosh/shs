# Pairwise layer annotations do not identify higher-order coincidence

**SHS release MMM-MAIN-105 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MAIN-105 — 29 December 2026 — formal annotation methods note; SHS internal review completed; external disciplinary review pending.

## Context
Simha Arom's African Polyphony and Polyrhythm: Musical Structure and Methodology (Cambridge University Press, English edition 1991; digital publication 2010, https://doi.org/10.1017/CBO9780511518317) approaches complex Central African polyphonic practices through systematic analysis of constituent layers. The publisher's description provides the context here; neither the book's transcriptions nor recordings are accessed, reproduced or reconstructed. Cultural interpretation must remain tied to the actual attributed performance and consent. We ask only a set-theoretic question germane to an annotation schema.

## Model
Three anonymous annotation layers each mark exactly two of six abstract positions. Every assignment is a set triple, no musical notation, melody, rhythm transcription, sound, performance or source pattern. Keep the three pairwise intersection cardinalities; can we infer the three-way intersection? By inclusion-exclusion the union size equals the sum of sizes minus the pairwise sum plus triple overlap; therefore even the union need not be identified without additional information.

## Results
Among 15^3=3,375 triples, 15 pairwise-summary classes occur. Exactly one has ambiguous triple coincidence: all three pairwise intersections equal one, where triple overlap zero occurs 120 times and one occurs 360 times. All other classes in this finite family identify triple overlap. The ambiguous class therefore has union cardinalities 3 or 4; neither frequency represents any musical population. No protected material is represented by the abstract set positions.

## Alternative and limits
Pairwise annotations can remain sufficient for pair-specific questions; a claim of collective interaction requires joint annotation or an explicit bound. This is a formal methodological extension of layered analysis, not a reconstruction or cultural theory of Arom's examples. Intentional absence, timing interpretation, context and participant knowledge are not encoded. A later real-source annotation project would need permission, attribution, appropriate expertise and distinct validation; none is undertaken here. No new claim about any specific tradition and no novelty claim about elementary inclusion-exclusion.

## Reproducibility
CODE.py enumerates sets, TEST.py uses an alternate occupancy-table multinomial count. Any differing class or multiplicity falsifies the finite result. No rendered or fetched music or audio. Same-author checker; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-105-CODE.py
python3 MMM-MAIN-105-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Cambridge publisher description supports layered analysis as motivation. Inclusion-exclusion and occupancy enumeration agree. Only abstract sets, no actual music, recordings or transcriptions.
