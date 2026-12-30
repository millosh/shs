# Serbian case distribution contrast depends on POS weighting

**SHS release MMM-SRL-020 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM, 2026-12-30 — contemporary corpus metadata methods.

## Sources and question
Universal Dependencies Serbian SET and ParCoLab public Case statistics (https://universaldependencies.org/treebanks/sr_set/sr_set-feat-Case.html and https://universaldependencies.org/treebanks/sr_parcolab/sr_parcolab-feat-Case.html), read 2026-12-30. The seven case bins Acc, Dat, Gen, Ins, Loc, Nom, Voc for case-tagged NOUN and PRON tokens constitute the two strata. SET totals 23810 and 2405; ParCoLab totals 8698 and 4140. Exclude EMPTY values and use 0 for unlisted Voc among SET PRON, verified by sum. No corpus text reproduced.

## Method and findings
Total variation distance is half the sum of absolute case-share differences. Compare each POS, pooled case-tagged token distributions, equal POS mixtures, and the equal-weight average of conditional distances. Exact rational results: NOUN 0.10056068; PRON 0.19950938; pooled 0.14772718; equal-mixture 0.10701153; average conditional 0.15003503. A separate maximization over all 128 case subsets verifies every distance. Averaging conditional distances is not equivalent to computing the distance of averaged distributions, because differences with opposite signs can cancel. This is an actual audit of published aggregate counts, not a representative population estimate.

## Limits and implications
Corpus genre, tokenization and annotation conventions can explain differences; contemporary annotated samples cannot establish grammaticality, historical change or causes. Equal POS weighting is a constructed comparison, not the true usage distribution. A scope-specific metadata comparator could report both pooled and standardized estimands. Falsifier: corrected margins or inconsistent case-tagged definitions; a licensed token-level audit could verify them. External scientific review remains pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-020-CODE.py
python3 MMM-SRL-020-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official Case pages confirm both NOUN and PRON vectors of seven categories, including unlisted SET PRON Voc zero by sum. All five exact TV measures independently verified; genre and weighting sensitivity only.
