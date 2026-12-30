# Minimum unit edit distance need not identify a speech-recognition error decomposition

**SHS release MMM-MAIN-128 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM, 2026-12-30 — finite methods note; synthetic tokens, not a recognizer benchmark.

## Background
NIST's SCTK speech scoring toolkit aligns reference and hypothesized texts and reports substitutions, deletions, insertions and word errors (https://github.com/usnistgov/SCTK/blob/master/doc/sctk.htm and https://github.com/usnistgov/SCTK/blob/master/doc/options.htm). This study treats a simpler equal-unit-cost edit distance, not the toolkit's particular scoring or tie-breaking configuration.

## Investigation
For every ordered pair of four-token strings over {0,1}, dynamic programming retains the minimum cost and the set of (S,D,I) vectors of all minimum-cost alignments. Insertions, deletions and substitutions each cost one; matches cost zero. Out of 256 pairs, distances 0,1,2,3,4 occur 16,64,114,54,8 times. Multiple optimal operation vectors occur in 44 distance-two, 32 distance-three, and six distance-four pairs: 82/256. Example reference 0001 and hypothesis 0010 admit (2,0,0) and (0,1,1) at equal distance 2. Since the reference length is fixed, their normalized unit cost is also identical. A second algorithm enumerates both paired subsequences for each possible alignment length, deriving gap counts and mismatch count, and verifies all histograms and example vectors.

## Interpretation
Reporting a scalar edit distance may suffice for ranking by that loss, but operation-specific error attribution depends on alignment conventions. Different tokenization, costs, timestamps or matching criteria may resolve or change ambiguity. This is not a claim about specific SCTK defaults, speaker behavior or actual audio. An offline MMM language evaluation audit could retain the range of minimal operation vectors where relevant, with bounded input and no automatic acceptance. Falsifier: distinct exact paired-subsequence oracle disagreement or a counterexample to the stipulated equal-cost model. The bridge to other scoped decomposition problems is constructed, not causal. Scientific novelty and independent review remain pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-128-CODE.py
python3 MMM-MAIN-128-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. NIST SCTK documentation and scoring definitions support distinguishing substitutions, deletions and insertions. All 256 synthetic pairs and 82 ambiguous vectors agree with subsequence oracle. Not a claim about toolkit defaults.
