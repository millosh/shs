# Fixed pooled selective coverage and risk do not identify worst-group risk

**SHS release MMM-MAIN-108 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MAIN-108 — 29 December 2026 — formal finite analysis; SHS internal review completed; external disciplinary review pending.

Geifman and El-Yaniv (2017), Selective Classification for Deep Neural Networks, NeurIPS 30, https://arxiv.org/abs/1705.08500, formalize selection with a reject option and risk conditional on acceptance. Their empirical and probabilistic guarantees do not transfer to this finite counterexample. We ask whether two pooled empirical statistics identify a conditional subgroup outcome.

Use eight anonymous labeled positions, four per group. Exactly four are accepted and exactly one accepted prediction is erroneous; rejected predictions have no assigned correctness. Enumerate all 70 acceptance sets and four possible error positions per set. Every configuration has pooled coverage 1/2 and selective risk 1/4. Eight cases lack acceptance in a group and its risk is undefined, not zero. Of 272 configurations with both groups represented, maximum group error fraction is 1/3 in 96, 1/2 in 144, and 1 in 32. For group A acceptance count n in {1,2,3}, there are C(4,n)C(4,4−n) acceptance sets; placing the error in either group gives conditional maxima 1/n or 1/(4−n). This exact oracle agrees with enumeration.

The numbers are configuration counts, not probabilities of real classifier behavior. External validation, group definitions, sample uncertainty, cost of abstention and scope of the evaluation remain necessary. Alternatives include reporting only pooled risk for a consciously pooled objective, group-stratified coverage/risk, or abstaining when a group has no observations. No real population, protected attribute, classifier, clinical or production data used; no policy promotion. The falsifier is a different exact count under the same fixtures. This is a synthetic audit of reporting sufficiency, not novel selective classification or an empirical guarantee. A possible offline application is testing metric schemas with explicit denominator scope. Reproduce via CODE.py and TEST.py, Python standard library; alternate same-author oracle, external disciplinary review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-108-CODE.py
python3 MMM-MAIN-108-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. NeurIPS and arXiv confirm reject-option coverage/risk context. Exact acceptance/error placement oracle agrees; undefined group risk is preserved, no deployed classifier or population inference.
