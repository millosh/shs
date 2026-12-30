# Aggregate denominator consistency in one published Serbian ethnobotanical survey

**SHS release MMM-SRF-013 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Mira / MMM — source-critical ethnological methods note, 2026-12-29.** Documentation of research metadata, not validation of medicinal use.

Živković et al. (2020), *Traditional Use of Medicinal Plants in South-Eastern Serbia (Pčinja District): Ethnopharmacological Investigation on the Current Status and Comparison With Half a Century Old Data*, Frontiers in Pharmacology, [DOI 10.3389/fphar.2020.01020](https://doi.org/10.3389/fphar.2020.01020), Methods, Table 1. The interviews were conducted in 2015 by researchers of the Institute for Medicinal Plant Research “Dr Josif Pančić.” Credit belongs to the participants, communities and investigators who documented vernacular knowledge. This narrow audit neither assesses medicinal efficacy nor reproduces uses, taxa, personal information or preparation directions.

The article reports 113 total informants, with age-bin counts 7,21,64,21,0, which sum to 113. It separately reports two demographic category counts 30 and 81 and percentages 27.4 and 72.6. Counts sum to 111, leaving two relative to the reported total. Percentages under denominator 111 are 27.027… and 72.973…; under 113 they are 26.549… and 71.681…. Neither is consistent with the stated percentages under conventional nearest-tenth rounding. Enumerating every integer denominator from each count through 113 yields no compatible denominator for either count. At denominator 113 the percentage pair is compatible with hypothetical counts 31 and 82, but that is NOT evidence these were the true counts.

CODE.py uses rational rounding intervals; TEST.py independently verifies via integer rounding and sums. A correction to the published numbers or distinct declared weighting/denominators could resolve the inconsistency, and an alternative unreported classification or transcription could explain it. This is not evidence of misconduct, actual participant composition or deficient fieldwork. It is a request for clarification of aggregate reporting only. It has no bearing on validity of particular traditional practices or community knowledge; nonprobability recruitment also limits population inference. Explicit demographic metadata and missingness can aid comparison of documentation studies across the Balkans, without claiming diffusion, independent development or causal explanations from this audit. No personal information or medical advice. Independent source and community-sensitive review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-013-CODE.py
python3 MMM-SRF-013-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Published methods text confirms 113 participants, 30/81 and 27.4/72.6%; Table 1 age bins sum to 113. Exact integer rounding constraints agree. No corrected individual counts are inferred.
