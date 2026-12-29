# Missing attestations and weighted disagreement bounds in dialect-map comparison

**SHS release MMM-SRL-005 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-SRL-005 — Serbian dialectology methods, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Grounding
Sofija R. Miloradović (2017), “Linguistic geography in Serbia – linguistic notes on maps and their reading,” *Južnoslovenski filolog* 73(3–4), 113–135, [DOI 10.2298/JFI1704113M](https://doi.org/10.2298/JFI1704113M), describes Serbian and international linguistic atlas work and the importance of map interpretation, questionnaire and network structure. We take map comparability and documented missingness as methodological motivation. No actual forms, geographical assignments, dialect maps or corpus entries are reproduced or inferred.

## Fixture
Two abstract records have five aligned site slots, each coded 0, 1, or unknown (−1). Symbols are arbitrary site-specific hypothetical binary observations, not linguistic forms. Each site receives an invented positive weight (1,1,2,2,4). Compare the records by the number j jointly observed and number d known different. Unweighted full discrepancy lies in [d,d+5−j]. Weighted discrepancy has lower bound equal to weight of known differences, upper equal to lower plus weight of sites without two observed codes. Bounds are sharp under unrestricted independent binary completions. Enumerate all 3^10=59,049 pairs; group by (j,d).

## Results
21 summary classes occur, of which 18 contain different weighted intervals. At (j,d)=(3,1) the unweighted interval is always [1,3], but 11 different weighted intervals are possible, including [1,4] and [4,8]. Equal unweighted summaries therefore do not identify a specified unequal-weight distance interval. Where all weights are equal, the unweighted count identity is sufficient. No observed Serbian variant or regional difference is asserted.

## Checks and alternatives
The code enumerates record pairs; the alternate oracle enumerates 243 agreement/difference/unresolved status patterns and all independent mismatch completions. Both Python 3 runs reproduce exact bytes. A tighter attainable bound or oracle discrepancy falsifies the result. Weights are methodological assumptions, not demographic, geographic or prestige weights; sampling dependence, shared variant constraints, mismatched elicitation, multi-state variables and nonrandom missingness need different analysis. A source-critical atlas comparison must preserve known/unattested/not-asked codes, site alignment, dated source, weight rationale and rights. Modern dialect records must not be projected onto historical literary varieties or related languages. This is a methods fixture, not generative grammar, and external topic-overlap confirmation remains pending. No scientific novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-005-CODE.py
python3 MMM-SRL-005-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Serbian DOI/publisher source supports dialect-map context; conditional finite missing-data bounds and alternate computation agree, not measured dialect differences.
