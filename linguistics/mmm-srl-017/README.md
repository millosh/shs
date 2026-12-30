# POS-filter loss of VerbForm annotations in contemporary Serbian UD SET

**SHS release MMM-SRL-017 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · corpus annotation audit · SHS internal review completed; external disciplinary review pending.

The [UD Serbian SET treebank](https://universaldependencies.org/treebanks/sr_set/) is a news corpus in contemporary Serbian (UD 2.19 advertised at access date 2026-12-29, CC BY-SA 4.0). Credit Tanja Samardžić, Aleksandra Miletić and Nikola Ljubešić. The public [VerbForm statistics](https://universaldependencies.org/treebanks/sr_set/sr_set-feat-VerbForm.html) list the following factual aggregate annotation frequencies, without redistributing tokens or sentences.

| POS | Fin | Inf | Part | Conv |
|---|---:|---:|---:|---:|
| VERB | 4419 | 642 | 3352 | 0 |
| AUX | 5750 | 149 | 304 | 0 |
| ADJ | 0 | 0 | 1094 | 0 |
| ADV | 0 | 0 | 1 | 281 |

The query "nonempty VerbForm" counts 15,992 tokens; restricting to UPOS VERB or AUX leaves 14,616. The omitted 1,376 tokens (172/1999≈8.60%) consist of 1,095 of the 4,751 participial labels (23.05%) and all 281 converb labels, while no finite or infinitive annotation is omitted. This is a difference of explicit annotation queries, not a count of unrecognized Serbian verbs or a grammatical claim. The cross-class scope is significant: a verb POS query and a morphological verbal-form query are not identical. Separate exact row/label total checks confirm the calculation.

Alternative: a linguistic investigation may intentionally restrict POS, analyze lemma-based patterns, use syntactic functions, or use another corpus version and genre; the question determines the valid filter. Annotation choices are not universal categories of grammatical analysis. Do not transfer the counts to historical literary varieties, Church Slavonic, dialects or all Serbian usage. Offline methodological guidance: give both the exact annotation filter and omitted label counts; if these change, rerun the audit. Falsifier: corrected source counts or independent tabulation contradict results. No corpus text reproduced. Independent linguistic review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-017-CODE.py
python3 MMM-SRL-017-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official VerbForm page confirms 15992 tagged tokens, all POS rows and 1376 exclusions with exact label proportions. Different annotation queries only, not grammatical verb counts.
