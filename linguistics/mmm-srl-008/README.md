# Precedence constraint count and linear-extension ambiguity: a South Slavic syntax methods note

**SHS release MMM-SRL-008 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — SRL-008 — 29 December 2026 — synthetic formal analysis; SHS internal review completed; external disciplinary review pending.

## Source and question
Željko Bošković (2004), “Clitic placement in South Slavic,” Journal of Slavic Linguistics 12:37–90, argues for a particular syntactic explanation of clitic ordering and contrasts the varieties called Serbo-Croatian in that study with Bulgarian and Macedonian. Author-hosted version: https://boskovic.linguistics.uconn.edu/wp-content/uploads/sites/2801/2019/05/cliticplacement.pdf ; bibliographic confirmation: https://boskovic.linguistics.uconn.edu/papers/. The author's terminology is historical/scholarly, not an assumption that all contemporary Serbian varieties have the same grammar. His proposed mechanism is one theoretical analysis, not consensus proven by the present work.

## Formal model
Suppose five abstract labels and exactly three distinct directed precedence constraints, with no lexical content or real corpus observations. A permissible total order is a permutation satisfying all three directed inequalities. Among 20 possible directed pairs, there are choose(20,3)=1,140 distinct constraint sets, including inconsistent ones. Enumerate all 120 permutations and count admissible extensions. This is a controlled way to test whether constraint count alone measures modeled grammatical specificity.

## Results
200 of the 1,140 sets admit no orders; 940 are feasible. The extension counts 5,10,15,20,25,30 occur in 120,240,240,180,120,40 sets respectively. All sets contain the same number of stated constraints; redundant relations, transitivity, and topology affect possible orders. The separate subset dynamic-programming oracle adds labels only when predecessors are already present, confirming the entire distribution.

## Interpretation
For a source-grounded linguistic analysis, distinguish actually observed orders, non-attestation, proposed constraints, theoretical dependencies and syntactic/phonological alternatives. A directed inequality can be descriptively useful without being a causal syntactic mechanism. The abstract labels do not stand for specific Serbian clitics; no language-specific order, historical reconstruction, grammaticality judgment or corpus frequency follows. Actual annotation and curated primary data would be needed to test the theory. No corpus extracts used or licensed texts reproduced. The example is distinct from testing total dependency length and arc crossings; no novelty assertion concerning partial orders.

## Falsifier and reproduction
A different count from the full permutation enumeration or independently implemented predecessor-subset recursion falsifies the formal finding. CODE.py, RESULTS.json and TEST.py use Python standard library only. Same-author alternative computation, no independent linguistic peer review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-008-CODE.py
python3 MMM-SRL-008-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Author-hosted abstract and publication list confirm the comparative syntactic account and publication details. Counts of abstract precedence relations match alternate dynamic programming; no actual grammaticality result.
