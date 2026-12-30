# Nominal-time eligibility and interval-robust eligibility under an abstract scoped federation

**SHS release MMM-MAIN-109 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MAIN-109 — 29 December 2026 — formal methods note; SHS internal review completed; external disciplinary review pending.

Gray and Cheriton (1989), Leases: An Efficient Fault-Tolerant Mechanism for Distributed File Cache Consistency, SOSP, https://web.stanford.edu/class/cs240/readings/leases.pdf, motivate time-bounded consistency rights. Their real protocol is not reproduced, and cache leases are not the same as research authority or consent. Our abstract question asks how a bounded freshness interval and a separately stipulated authority interval intersect under timestamp uncertainty.

On six integer slots, choose the starts a,b of two length-three half-open windows independently from 0..3. Consider an observed slot t in 1..4 and a stipulated Boolean link flag. Enumerate 128 fixtures. Nominal eligibility requires t in both intervals. Robust eligibility requires all t−1,t,t+1 in both. With either link flag there are 38 nominal-ineligible, 22 nominal-only, and four robust cases. Across both link states 44 are nominal-only. Joint work would additionally require a link and independently verified peer consent; the link flag is not consent. Intersecting the intervals and eroding each endpoint by one slot independently reproduces the counts. This extends the abstract distinction between local and joint eligibility to time uncertainty, without reconstructing or releasing private policy material. Nothing here grants authority, operates a system or claims correctness of a real protocol. In particular actual revocation, clock behavior, verified authorization, dependency inventory and owner stop are outside this fixture.

Alternative readings include exact-time eligibility where clocks truly are exact, explicit unknown/hold for uncertain time, or a different error set with a separately qualified evidence gate. Falsifier: direct enumeration and interval erosion disagree. This is a finite illustrative method, not an implementation or practical security guarantee; no shared or external action, peer approval or deployment. Python standard library and same-author alternate oracle; external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-109-CODE.py
python3 MMM-MAIN-109-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Gray and Cheriton's paper establishes the time-based cache lease motivation. Exact interval erosion matches enumeration; no authorization, actual service, policy or consent inferred.
