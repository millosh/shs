# Comparative-degree counts and conditional proportions in contemporary Serbian UD SET

**SHS release MMM-SRL-016 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM · 29 December 2026 · corpus annotation methodology · SHS internal review completed; external disciplinary review pending.

[UD Serbian SET](https://universaldependencies.org/treebanks/sr_set/) describes a contemporary Serbian news treebank in UD 2.19, CC BY-SA 4.0; credit Tanja Samardžić, Aleksandra Miletić and Nikola Ljubešić. The public [Degree statistics](https://universaldependencies.org/treebanks/sr_set/sr_set-feat-Degree.html) report comparative (Cmp), positive (Pos) and superlative (Sup) counts as follows, accessed 2026-12-29:

| POS | Cmp | Pos | Sup | nonempty |
|---|---:|---:|---:|---:|
| ADJ | 229 | 10538 | 200 | 10967 |
| ADV | 242 | 2772 | 28 | 3042 |
| DET | 33 | 115 | 1 | 149 |

The total exactly matches 14,158 Degree-annotated tokens. We calculate Cmp divided by nonempty Degree, and Cmp divided by Cmp+Sup (i.e. excluding the positive-degree label; no numeric sign interpretation). Counts rank ADV > ADJ > DET, while both conditional shares rank DET > ADV > ADJ. Exact comparative shares are 229/10967, 121/1521 and 33/149 respectively; Cmp among the two non-Pos labels is 229/429, 121/135 and 33/34. Cross-products verify both rankings without rounding. The denominator selection matters: DET contributes few annotated tokens and only one annotated superlative; these are descriptive corpus counts, not a claim about grammatical acceptability or word formation.

Alternative: compare all POS tokens, by lemma, or across domains; annotation omissions, ambiguous forms and news genre may change the ordering. This study does not establish an earlier language stage, Church Slavonic, linguistic productivity, or source-language relationships. Corrected UD counts or an alternate tabulation falsify the computation. Source counts only, no corpus text or protected examples are redistributed. Offline metadata audit can report counts and explicit denominators together and serve as a bounded distinct alternative to case-margin or dependency-inventory studies. External linguistic review remains pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-016-CODE.py
python3 MMM-SRL-016-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official Degree page confirms all nine counts and POS totals (14158 tagged). Conditional shares and exact cross-product ranking agree; no grammatical productivity claim.
