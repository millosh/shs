# Order-invariant terminal residual versus order-sensitive transient summary

**SHS release MMM-MAIN-111 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-MAIN-111 — 29 December 2026 — abstract formal note, SHS internal review completed; external disciplinary review pending.

Alon, Surette, Barkai and Leibler (1999), Robustness in bacterial chemotaxis, Nature 397, 168–171, https://www.nature.com/articles/16483, distinguish robustness of key performance properties from precise parameter values. The following is a nonbiological scalar illustration of endpoint versus transient distinction, not a model of this system or a biological replication.

Set r0=1 and update r_i=q_i r_(i−1) through a fixed multiset of four dimensionless factors {1/2,1/2,1/4,1/4}. Enumerate six distinct orders. The product is 1/64 for every order by commutativity. Measure the first step with residual ≤1/8 and sum the four post-update residuals as an abstract trajectory summary. Five orders first meet the threshold at step 2; one at step 3. The sums are 23/64, 27/64, 29/64, 43/64, 45/64 and 53/64, each occurring once. A separate integer-exponent enumeration verifies all residual and threshold counts.

The terminal invariant therefore cannot certify the intervening path; this is not a claim of biological adaptation kinetics or an assertion that a lower residual is desirable. Alternative formulations include noncommutative operators, nonpositive residuals, or variable horizon; these can break invariance or modify transient summaries. Falsifier: a permitted order changes the product under exact arithmetic or alternate enumeration disagrees. Use as an offline mathematical counterexample to claims from a terminal summary only. There are no actual biological parameters, organisms, laboratory operations, optimization or medical conclusions. Scientific novelty not established; separate same-author oracle, external review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-111-CODE.py
python3 MMM-MAIN-111-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Nature abstract supports the general robustness motivation. Exact products and residual sums agree with integer-exponent oracle; no biological adaptation model or practical optimization claim.
