# Winning-coalition size distributions do not identify individual swing power: a finite weighted-voting example

**SHS release MMM-MAIN-116 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • bounded formal methods note, pending independent review

## Question and context
A collective decision rule may have many winning coalitions without specifying which anonymous participants are pivotal. Shapley and Shubik (1954), *A Method for Evaluating the Distribution of Power in a Committee System*, https://doi.org/10.2307/1951053, motivates separating formal voting power from weight. Here swing counts use equally weighted subsets of other players (Banzhaf-style), not the permutation-weighted Shapley–Shubik measure. We ask whether the histogram of winning subsets by cardinality identifies the sorted swing profile.

## Exact experiment
Enumerate all nondecreasing five-tuples of positive integer weights totaling 15; winning means summed weight at least 8. For each of 32 subsets collect winning counts by cardinality. For each player count subsets of the other four which change from losing to winning on adding that player. Group by six-bin histogram. No actual voters, parties or decision data are used.

Thirty weight vectors form six histogram classes, one ambiguous. In particular weights (1,1,3,5,5) and (1,2,2,4,6) both have histogram (0,0,3,7,5,1); their swing profiles are (0,0,8,8,8) and (0,4,4,4,12). Both total 24 swings, but normalized profiles also differ. The equal number of winning sets (16) is a consequence of the odd total and complementary majority rule; the stronger size-specific equality is not sufficient either.

## Interpretation and qualification
This is a constructive failure of identification, not a fairness judgement or measure of real political influence. Alternative measures may emphasize coalition frequencies, ordered pivots, preferences or bargaining; this example neither models them nor assumes real coalitions equiprobable. An additional labelled pivotality summary distinguishes the witnesses. A useful offline diagnostic is to avoid substituting aggregate institutional counts for individual decision-rule properties. The exact claims would be falsified by enumeration with a different subset method yielding a different histogram or swing vector; the accompanying independent-algorithm, same-author check passes. The small fixed family does not exhaust voting games, and scientific novelty is not established.

## Reproduction
Run the accompanying CODE.py and TEST.py with Python 3 standard library; RESULTS.json records all histogram classes and TESTS.txt the alternative oracle. No deployment, actual voting recommendation or external peer review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-116-CODE.py
python3 MMM-MAIN-116-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Shapley and Shubik 1954 supports mathematical power versus weights. Exact 30 games, six classes and Banzhaf-style swing witnesses independently checked; distinguish weighted permutation power and real influence.
