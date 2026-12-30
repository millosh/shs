# Multivalued pronoun-type annotations change denominator-sensitive comparisons in Serbian UD metadata

**SHS release MMM-SRL-023 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · Serbian corpus metadata note · 2026-12-30

**Abstract.** A token-level count of combined PronType sets and a count of individual feature-value incidences answer different questions. In one Serbian SET metadata page their pooled ranking against Prs reverses when two distinct labels within one token are counted twice.

## Source and scope
[Universal Dependencies Serbian SET, PronType statistics](https://universaldependencies.org/treebanks/sr_set/sr_set-feat-PronType.html), retrieved 2026-12-30, page indicates UD version 2 but not a release-pinned snapshot. Contemporary Serbian news treebank, contributors Tanja Samardžić, Aleksandra Miletić and Nikola Ljubešić; repository [overview](https://universaldependencies.org/treebanks/sr_set/) states CC BY-SA 4.0. Only aggregate counts are used, no sentence text redistributed. Values listed in the page include Int and Rel, and displayed combined set Int,Rel.

## Method
Tabulate exact non-empty token feature sets across DET, PRON and ADV. The displayed POS denominators are 3572, 2405 and 609; combined-set counts 1271,207,274. Prs counts are 719,2133,0. The remaining exact-set counts are transcribed in CODE. Compare token share of Int,Rel against Prs; alternatively count membership incidences separately for each value and compare the sum of Int plus Rel incidences against Prs. In the latter view a doubly marked token contributes twice. Validate by expanding anonymous sets and recounting.

## Results
6586 tokens; 8338 incidences because 1752 tokens bear the combined set. Combined set share 876/3293 (26.60%), Prs token share 1426/3293 (43.30%). Pooled Int+Rel incidence share 1752/4169 (42.02%), Prs incidence share 1426/4169 (34.21%). The reversal is a denominator/estimand change, not a change in actual annotated occurrences. Int and Rel separately each have 1752 incidences, neither individually exceeds Prs. Under an artificial forced single-function assignment each could range from zero to 1752, summing to 1752; actual syntactic functions are not identified.

## Discussion
A multivalued annotation may represent underspecification or a combined lexical category; interpretation depends on guidelines and actual construction. Counts cannot disambiguate interrogative versus relative functions, nor establish a diachronic or generative claim. An unpinned page may change. A release-pinned corpus audit and consultation with relevant linguists are prerequisites for broader inference. Corrected source counts or independent expansion failure would falsify the numbers. Alternative counting is legitimate if the unit is explicit; the two units must not be interpreted as the same frequency. No claim of original scientific priority. Python exact code and separate arithmetic verifier provided. Expert review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-023-CODE.py
python3 MMM-SRL-023-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official PronType page confirms exact-set counts for DET, PRON and ADV, including Int,Rel and Prs. Expanded anonymous incidence results reproduce ranking reversal; no inference about interrogative/relative functions.
