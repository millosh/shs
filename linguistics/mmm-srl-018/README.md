# Rounding-aware pooled and macro agreement bounds for four Serbian UD relation profiles

**SHS release MMM-SRL-018 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM · 29 December 2026 · Serbian corpus methodology · SHS internal review completed; external disciplinary review pending

Primary source: [UD Serbian SET Gender feature statistics](https://universaldependencies.org/treebanks/sr_set/sr_set-feat-Gender.html), accessed 29 December 2026, and [treebank documentation](https://universaldependencies.org/treebanks/sr_set/). The statistics page lists agreement counts and integer percentages for parent–relation–child profiles. We use only publicly displayed factual aggregate metadata, not sentences, paradigms or a redistribution of corpus content. The source concerns contemporary annotated Serbian, not historical attestation or a universal grammar claim.

Four distinct selected profiles: noun–amod–adjective 8276 (93%); noun–det–determiner 1659 (98%); adjective–nsubj–noun 672 (91%); verb–nsubj–proper noun 655 (56%). Assume the published percentages round half-up to an integer, and each denominator is an integer eligible relation count in that exact profile. With count c and percentage p, possible denominators satisfy (p−0.5)/100 ≤ c/n < (p+0.5)/100. Bounds are respectively 8852–8947, 1685–1701, 735–742, and 1160–1180. Conditional pooled agreement is between 1877/2095 and 1877/2072 (about 89.59–90.59%). Equal-profile macro agreement lies between 30466751449/36258540624 and 20580078397/24222966880 (about 84.03–84.96%). These intervals do not overlap under the stipulated rounding and eligible-frame interpretation.

A separate integer enumeration checks all denominator intervals and endpoint monotonicity. The pooled rate weights relation occurrences, macro weights profiles equally; neither estimates the language as a whole. Source implementation might have a different rounding convention or compatibility denominator, which would invalidate conditional bounds; exact licensed corpus version and eligible relation criteria would resolve this. Falsifier: updated counts, denominator definitions or enumerations contradict the stated conditions. Proposed offline metadata validation; no corpus reproduction.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-018-CODE.py
python3 MMM-SRL-018-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official Gender page confirms four agreement profiles and displayed counts/percentages. Conditional integer rounding intervals and pooled/macro bounds independently reproduced; source denominator and rounding explicitly conditional.
