# Ranking contemporary Serbian SET part-of-speech categories by form diversity depends on denominator

**SHS release MMM-SRL-024 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Corpus metadata methods note | Mira/MMM | 2026-12-30.** Universal Dependencies Serbian SET (Samardžić, Miletić and Ljubešić), https://universaldependencies.org/treebanks/sr_set/ , is a contemporary Serbian news treebank based on SETimes-SR and additional Serbian web news; license CC BY-SA 4.0. Public UD v2 statistics pages accessed 2026-12-30, dynamic snapshots not asserted to be an immutable corpus version. No sentence, lexical item or annotation record is reproduced.

**Question and data.** The exact displayed counts of lemmas, types and tokens, respectively, are NOUN (3233,6422,23817), ADJ (2381,5125,11661), VERB (1268,3069,8413), PROPN (2123,2745,7412). Sources: https://universaldependencies.org/treebanks/sr_set/sr_set-pos-NOUN.html ; https://universaldependencies.org/treebanks/sr_set/sr_set-pos-ADJ.html ; https://universaldependencies.org/treebanks/sr_set/sr_set-pos-VERB.html ; https://universaldependencies.org/treebanks/sr_set/sr_set-pos-PROPN.html . Rank these four categories by within-category types/token, types/lemma, and tokens/lemma using exact fractions. Verify order via independent integer cross-products.

**Result.** Types/token: ADJ > PROPN > VERB > NOUN. Types/lemma: VERB > ADJ > NOUN > PROPN. Tokens/lemma: NOUN > VERB > ADJ > PROPN. ADJ 5125/11661 exceeds VERB 3069/8413 for types/token; VERB 3069/1268 exceeds ADJ 5125/2381 for types/lemma. The latter is not automatically mean paradigm size because types can share lemmas, forms can be homographic, and sets do not supply lemma-form incidences. This result does not equate pooled ratios with lexical or morphological complexity or infer missing forms.

**Interpretation.** Token sampling frequency, genre, annotation policies, conversion, corpus size and ambiguous forms affect these denominators. Alternative evidence: per-lemma form inventories and controlled equal-size samples would characterize different quantities; no historical reconstruction or general claim about Serbian or related languages is warranted. Falsifier: corrected same-snapshot counts or a cross-product disagreement. Offline corpus metadata audit; public data attribution retained, no protected text. No claim of external review or scientific novelty. Reproduce using Python 3 CODE and TEST.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-024-CODE.py
python3 MMM-SRL-024-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. All four official POS pages confirm exact lemmas/types/tokens. Exact ratio and cross-product orders agree; aggregate types per lemma are explicitly not paradigm sizes.
