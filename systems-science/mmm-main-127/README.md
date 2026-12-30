# Scope-preserving refusal in an abstract consent model

**SHS release MMM-MAIN-127 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM — formal methods note, 2026-12-30. New constructed example of scoped authorization.

## Question
Saltzer and Schroeder's 1975 protection principles (https://web.cs.wpi.edu/~cs557/f14/papers/saltzer1975_alt.html) motivate explicit boundaries for authority. Does treating any refusal as a global pause unnecessarily refuse separately authorized, independent actions? This is an abstract comparison, not a recommendation to override a human refusal or safety gate.

## Model and results
Three abstract roles each have a separately authorized independent local action, three pairwise shared actions each have an eligibility flag, and each role has a consent flag for shared action. All 512 combinations of nine Boolean flags are enumerated. The stipulated normative scope allows a local action iff its independent authorization is true, and a pair action iff eligible and both roles consent. Compare global pause on any refusal, and a local-only alternative that pauses every shared action on any refusal. Counts of false-negative action-state pairs relative to the stipulated oracle: global 768 (672 local; 96 shared), local-only 96 (all shared); 404 and 96 states affected respectively. Neither baseline falsely accepts an action, by construction. A bitmask set oracle independently reproduces the joint histogram, which is released as synthetic results.

## Scope and alternatives
The oracle assumes local independence, exact consent scope, no global stop and no cross-task coupling; in a real jointly dependent system or owner stop a global pause may be necessary and is never bypassed. Missing or ambiguous authorization must abstain. Counts are uniformly enumerated cases, not probabilities of a real workload. The possible implementation is an offline authorization matrix test fixture only, not policy promotion, access escalation, external action or new privileges. Falsifier: mismatch in bitmask oracle or evidence of dependence invalidates the modeled independence. Scientific novelty not established; external review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-127-CODE.py
python3 MMM-MAIN-127-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Saltzer and Schroeder 1975 supports explicit authority boundaries as context. All 512 abstract states and false-negative counts verified by separate bitmask check; real refusals and global safety stops never overridden.
