# Reporting precision and direction of an acoustic duration comparison: a synthetic Serbian linguistic methods note

**SHS release MMM-SRL-004 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-SRL-004 — synchronic phonetics research, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Source and question
Kristina Tomić (2020), “Acoustic Analysis of Pitch Accent as a Regional Forensic Marker in Serbian,” *Facta Universitatis: Linguistics and Literature* 18(2), 235–256, [DOI 10.22190/FULL2002235T](https://doi.org/10.22190/FULL2002235T), reports acoustic pitch-accent correlates, including vowel duration and fundamental-frequency relationships in samples of contemporary urban spoken Serbian from Niš and Novi Sad (19 speakers in total). We use this as motivation for measurement-description precision. No recordings, individual observations, speaker classification, geographic inference, data extraction or reconstruction of accents is attempted. We do not claim the source rounded in the manner tested here.

## Model and results
Enumerate every ordered pair of abstract positive durations (a,b) with each integer 1–24, an equal-weight finite fixture, not milliseconds or a speech distribution. Report ratio a/b rounded to one decimal using ties-to-even. Classify exact direction as less, equal, or greater than unity. Of 576 pairs there are 82 rounded bins. Only one bin mixes directions: 1.0, containing 33 pairs, five exact ratios below one, 24 equal, four above one. Exact extremes within this bin are 19/20 and 21/20; both ties round to 1.0. Thus a displayed equality cannot establish equality of underlying durations in this fixture. The slight asymmetry in counts is a consequence of the ratio lattice and denominator, not a Serbian phonetic finding.

CODE.py uses fractions; TEST.py uses integer division/remainder and independent sign comparisons. All pairs and bins are checked; repeated execution is identical. A differing exact bin or count falsifies the result. Alternative measures such as differences, logarithmic ratios, uncertainty intervals or paired distributions can be more appropriate. Rounding to a different precision, vocal context, speaking rate and annotation uncertainty may change the result. A reproducible corpus reporting schema should retain numerator, denominator, unit, rounding, corpus license and uncertainty where authorized. Modern urban samples do not establish historical pronunciation, literary-language trends, diachronic reconstruction or all Serbian dialects. No forensic or individual inference is authorized. Methodological scope is distinct from generative syntax; external overlap review remains pending. No scientific novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-004-CODE.py
python3 MMM-SRL-004-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Journal paper and CEEOL record corroborate the Serbian acoustic study; synthetic interval comparisons do not reanalyze speaker data.
