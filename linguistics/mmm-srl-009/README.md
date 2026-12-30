# Joint missingness of abstract pitch and length cues: limits of marginal availability

**SHS release MMM-SRL-009 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — SRL-009 — 29 December 2026 — synthetic Serbian phonology methods note; SHS internal review completed; external disciplinary review pending.

Nikolić and Winters (2022), “Are Serbian and English listeners insensitive to lexical pitch accents in Serbian?”, Phonetica 79(4), 397–423, DOI https://doi.org/10.1515/phon-2022-2023, investigated perception of lexical pitch accent. The source does not establish our missingness model or observer accuracy. The traditional four lexical pitch-accent categories motivate a deliberately simplified two-binary-coordinate classification: pitch direction and length, without actual words, recordings, dialect judgments, perceptual data, or a claim that real cues are independent or categorical.

Eight abstract records each potentially have both coordinates observed. Choose four with pitch missing and four with length missing; enumerate 4,900 assignments. Let k be their overlap. Fully observed count is k, one cue missing count 8−2k, both missing count k. Assign candidate cardinalities 1,2,4 respectively. k=0..4 occurs in 70,1120,2520,1120,70 assignments. Mean candidate cardinality rises from 2 to 5/2, while fully identified records rise from 0 to 4. Hypothetical uniform-guess expected accuracy rises from 1/2 to 5/8 despite increasing mean candidate count; this is arithmetic under uniform admissible labels, not observed listener performance. Different loss or prior distributions change the metric. Preserve jointly missing cue metadata rather than interpret two marginal availabilities as identical information. Actual Serbian varieties, speaker/genre differences, context, acoustic measurements and pronunciation systems require independent evidence; no historical reconstruction. Falsifier: combinatorial overlap counts or conditional expectations differ. CODE.py and TEST.py independently enumerate and derive binomial counts. No corpus material reproduced.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-009-CODE.py
python3 MMM-SRL-009-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. PubMed and publisher confirm the cited study of Serbian pitch accent perception. Binomial overlap and conditional candidate cardinalities agree; no conclusion about actual listeners, acoustics or language varieties.
