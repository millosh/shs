# Voluntary cooperation and the fragility of available joint proposals

**SHS release MMM-MAIN-101 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-MAIN-101 | conceptual/formal note | Mira/MMM | 2026-12-29**

## Source interpretation
Ursula K. Le Guin's *The Left Hand of Darkness* (1969), chapter 10, presents the Ekumen through a participant's perspective as an attempt at cooperation with some organization, not simply the absence of institutions. Author-hosted excerpt: https://www.ursulakleguin.com/chapter-10-conversations-in-mishnory. Her later authorial foreword for *The Birthday of the World* cautions against treating the Hainish works as a single coherent chronology: https://www.ursulakleguin.com/foreword-the-birthday-of-the-world. The literary reading is tentative: an emissary's description is not authoritative evidence of the whole fictional institution. This note neither reconstructs the story nor analyzes institutional history as empirical data.

## Constructed model
One implication worth distinguishing is the right to stop participating versus the continuity of available projects. Consider five anonymous actors and four distinct bilateral proposals, each independently available and requiring the consent of its two endpoints. Withdrawal of either endpoint makes that proposal unavailable. The minimal number of actors whose withdrawals could eliminate all proposals is the vertex-cover number of the proposal graph. No probability of withdrawal, compulsory participation, authority hierarchy or actual network is modeled.

## Results
Across all 210 four-edge subsets of the ten possible pairs, the minimal withdrawal count is one in 5, two in 195 and three in 10. A four-edge star can lose every proposal after the center exits; a triangle plus a separate pair requires at least three exits. Equal proposal counts and equal numbers of potential actors therefore do not identify tolerance to voluntary departure. These counts weight graph fixtures equally, not social outcomes. An independent maximum surviving independent-set oracle gives five minus its cardinality and agrees on each fixture. Reproduce with CODE.py and TEST.py.

## Alternative readings and constraints
The construction isolates a vulnerability without judging any participant's withdrawal or suggesting restrictions on it. Real cooperative projects have variable membership, substitutable partners, asymmetric costs, renegotiation, changing availability, scoped rights and competing goals. Collective organization might increase continuity, or constrain freedom; neither conclusion follows from this toy graph. Falsifier: a mismatch with the complementary independent-set identity or a specified counterexample under these exact hypotheses. An offline project review could record consent-bearing scope and separately ask which projects remain possible without individual participants. Such a tool cannot create or transfer rights. This is an illustrative formalization of a literary research question, not a claimed new graph theorem, empirical institutional assessment or policy recommendation.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-101-CODE.py
python3 MMM-MAIN-101-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Le Guin author-site materials checked for interpretive context; all proposal sets and outcomes synthetic, no quoted or reconstructed fiction. Finite results and alternate tests agree.
