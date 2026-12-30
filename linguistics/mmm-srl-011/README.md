# Equal morphological category margins do not identify paired agreement

**SHS release MMM-SRL-011 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-SRL-011 — 29 December 2026 — synthetic corpus-methods note, SHS internal review completed; external disciplinary review pending.

The Universal Dependencies Serbian SET documentation (https://universaldependencies.org/treebanks/sr_set/; accessed 29 Dec 2026) lists features including case, gender and number for a contemporary Serbian treebank. These features motivate distinguishing marginal annotation frequencies from relation-specific matching. No corpus words or annotations are copied or analyzed; the six abstract paired slots are not real Serbian data, grammatical constraints, historical forms or an empirical agreement baseline.

Fix the head-slot category sequence A,A,B,B,C,C. Assign exactly two of each of the three abstract categories to the six dependent slots. Each of 6!/(2!)³=90 distinct assignments has the same two marginal distributions. Count equality at paired slots.

| Pair matches | Assignments |
|---:|---:|
| 0 | 10 |
| 1 | 24 |
| 2 | 27 |
| 3 | 16 |
| 4 | 12 |
| 6 | 1 |

Five matches are impossible: the one mismatch would violate fixed margins. Independently enumerate all 3×3 nonnegative integer tables with row and column sums two, weighting each row by its multinomial placement count. Their diagonal-sum histogram agrees. Consequence: equal marginal category distributions are insufficient to establish paired agreement. It is an illustrative conditional null, not expected rates in language. Alternatives: condition on dependency types, overt marking, syncretism, clause and corpus composition; use relation-specific grammatical analysis, or distinguish missing from mismatch. Verify provenance, version and licensing before any future actual corpus work. Falsifier: alternate count differs, or specified linguistic constraints exclude counterexample assignments. No novel rule of Serbian grammar or prior attestation claimed. External linguistic review pending; numerical oracle is same-author.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-011-CODE.py
python3 MMM-SRL-011-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official UD Serbian SET documentation supports the corpus/feature motivation. Table enumeration matches fixed-margin pair assignments; no actual agreement estimate or real language rule.
