# Serbian UD adverbial clause direction: subset bounds from public relation margins

**SHS release MMM-SRL-019 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM — metadata methods note, 2026-12-30. Contemporary annotation evidence only.

## Sources and hypothesis
Public Universal Dependencies relation profiles for Serbian SET (https://universaldependencies.org/treebanks/sr_set/sr_set-dep-advcl.html) and Serbian ParCoLab (https://universaldependencies.org/treebanks/sr_parcolab/sr_parcolab-dep-advcl.html) report direction and POS-pair marginal counts. These are annotations of corpus samples, not grammar rules or a historical reconstruction. The exact relation advcl is used, not advcl:relcl. Can pooled direction order determine order within VERB–VERB?
 
## Analysis
SET reports total 750, forward 535, VERB–VERB 414; ParCoLab total 1165, forward 786, VERB–VERB 660. Under the assumption of the same relation denominator, forward counts within a subset of size v are bounded by max(0,f+v−n) and min(f,v). Sharp integer bounds SET 199–414 (48.07–100%); ParCoLab 281–660 (42.58–100%). Both conditional orderings are feasible although pooled forward shares are 71.33% and 67.47%. The independent exhaustive integer-table enumeration reproduces endpoints.

## Interpretation
Counts alone do not identify the cross-tabulation. Corpus genre, tokenization, annotation conventions and relation subtypes can alter direction; do not infer grammaticality or comparative language history. The result could guide an offline corpus metadata audit; a licensed exact cross-tabulation would identify this conditional sample statistic. Falsifier: corrected source counts, incompatible denominator definitions or independent integer oracle disagreement. Only public factual aggregates reproduced, no sentence text or contributor data. Novelty unestablished.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-019-CODE.py
python3 MMM-SRL-019-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official exact-label advcl statistics confirm both relation totals, left-to-right counts and VERB–VERB counts. Sharp margin endpoints reproduced; no grammatical or actual cross-tabulation inference.
