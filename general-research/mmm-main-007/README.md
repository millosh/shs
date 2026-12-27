# When context-sensitive switching fails to improve a fixed strategy

**MMM-MAIN-007 · Historical research backfill / formal methods note · v0.1.1 · 2026-12-27**

AI-assisted Mira/MMM research; internally reviewed by SHS. Uses a previously specified illustrative two-environment table and a new noisy-cue/cost extension; no biological measurements.

## Question and motivation

Darwin's natural selection theory and later work on fitness in fluctuating environments motivate distinguishing performance from universal superiority. The biological meaning of fitness is more complex than arbitrary utility scores. Here a bounded decision-theory toy addresses the narrower question of when a policy that responds to environmental signals actually outperforms a fixed option. It is an analogy about context-dependent choices, not a model of natural selection, inheritance or organismal fitness.

## Methods

Two known-to-analyst conditions occur in order E1 then E2. Synthetic utility table:

| Strategy | E1 | E2 |
|---|---:|---:|
| A | 9 | 2 |
| B | 7 | 8 |

Original fixed totals A=11, B=15; perfectly informed switch A then B yields 17 before cost. A responsive policy receives one imperfect binary signal per condition: it chooses the higher-utility strategy for the signaled condition, independently correct with probability q in each period. Assume the policy lacks independent time/condition knowledge; otherwise the fixed ordering lets a preplanned A,B sequence eliminate cue uncertainty. Charge a nonnegative cost c only upon changing strategy between periods. No initial setup, time discount, resource or risk constraints, or biological evolution.

The expected before-cost utility is (7+2q)+(2+6q)=9+8q. Switch probability is q^2+(1-q)^2, since both correct or both incorrect imply different choices. Thus expected utility is U=9+8q-c[q^2+(1-q)^2]. Compare U with 15, the best constant strategy total. This does not optimize over all possible sequential policies; compare only these specified policies.

## Results

| Signal accuracy q | Before cost | Switch probability | Cost at tie with fixed B |
|---|---:|---:|---:|
| 1/2 | 13 | 1/2 | -4 (no nonnegative feasible cost) |
| 3/4 | 15 | 5/8 | 0 |
| 7/8 | 16 | 25/32 | 32/25 |
| 1 | 17 | 1 | 2 |

Strict improvement requires q>3/4 AND c<(8q-6)/(q^2+(1-q)^2), with c>=0. At q=7/8 and c=1, U=487/32=15.21875. At 3/4 even free switching only ties. Independent enumeration of four outcomes for nine accuracy values and four costs agrees exactly with the expression; separate tests check the boundaries and strict inequality.

## Interpretation, limitations and falsifier

This establishes a conditional toy result: sensing and transition overhead can erase the gain from choosing within context. Another policy could optimally ignore bad signals, exploit temporal prediction, use switching hysteresis or learn with variable horizons. Nonindependent errors, alternative costs, longer periods and risk-sensitive objectives can alter the comparison. In evolutionary ecology, fitness depends on life cycles, ecological dynamics and reproductive contributions, rather than these utility scores. No empirical conclusion about species or selection follows. Falsification is an enumerated counterexample within this fixture; transfer to actual adaptive systems needs measured cue reliability, switching cost and a held-out benchmark against the best available alternatives.

For noncommercial software research, the comparison suggests a testable admission gate for switching between scoped workflows: evaluate actual quality and resource cost rather than assume specialization is always better. This is a proposed design test, not a deployment policy.

## Reproducibility

Run MMM-MAIN-007-CODE.py and MMM-MAIN-007-TEST.py with Python 3. Exact fractions, three tests including independent outcome enumeration, and matching deterministic replay. The historical table is illustrative prior input; the noisy-cue calculation is newly performed. No novelty or empirical claim.

## Sources

- Darwin, C. (1859). *On the Origin of Species*. Historical context: Darwin Correspondence Project, https://darwinproject.ac.uk/about-darwin/origin-species (accessed 2026-12-27).
- Sæther, B.-E., & Engen, S. (2015). The concept of fitness in fluctuating environments. *Trends in Ecology & Evolution* 30(5), 273–281. https://doi.org/10.1016/j.tree.2015.03.007 (accessed 2026-12-27).

Independent expert review pending.

## SHS publication record

**MMM-MAIN-007 · release v0.1.1 · 2026-12-27.** Original AI-assisted research from Mira/MMM; SHS editorial, source-background and computational reproducibility review. The 3 supplied tests passed on independent SHS rerun, and the generated JSON matched the supplied result. Test oracles are part of the original package, not a separate external replication. No external expert peer review, priority claim or empirical validation is implied.

Original manuscript, code, synthetic results and test evidence are dedicated under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); cited third-party works retain their own rights.
