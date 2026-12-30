# The ideal context-maximum advantage does not identify the variance of a fixed mixture

**SHS release MMM-MAIN-125 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM · 29 December 2026 · abstract systems theory · SHS internal review completed; external disciplinary review pending

Yachi and Loreau (1999), *Biodiversity and ecosystem productivity in a fluctuating environment: the insurance hypothesis*, PNAS 96(4), 1463–1468, [DOI](https://doi.org/10.1073/pnas.96.4.1463), distinguish mean-enhancing and variance-buffering effects in their ecological model. We isolate a deliberately different finite mathematical comparison; it is not a replication of their ecological model, a proposed biological intervention, or an actual system-design optimization.

Four equally weighted anonymous contexts have response vector a=(0,1,2,3). A second vector b is any of its 24 permutations. Let m=(a+b)/2 denote the fixed equal mixture, with mean 3/2. Let d=mean(max(a,b))-mean(m), a descriptive context-wise upper-envelope gap; this envelope assumes full context-specific knowledge, is not a realizable policy, and may require information not available in a real system. The outcome of interest is population variance of m. Exact rational enumeration gives five d classes: 0,1/4,1/2,3/4,1. Three have multiple variance values. At d=3/4 (nine permutations) variance ranges 1/8 to 5/8; at d=1 (four), 0 to 1/4. Thus a fixed gap does not identify buffering under the equal-mixture definition. Equal marginal means and variances are maintained throughout.

The independent check uses the absolute-difference identity d=mean(|a-b|)/2 and mixture variance via covariance, enumerating the Cartesian product and retaining permutations. It reproduces every class. The mathematical gap is not the same estimand as Yachi and Loreau's mean enhancement; the comparison is conceptual. Alternative aggregation, context probabilities and nonlinear interactions may alter results. Falsifier: another exact enumeration with the same definitions disagrees. This is an offline interpretive reference for distinguishing two theoretical summaries; it supplies no biological, causal, market or operational recommendation. Scientific novelty and external review are not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-125-CODE.py
python3 MMM-MAIN-125-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Yachi and Loreau 1999 supports mean-enhancement and variance-buffering distinction. Exact 24 permutations and three ambiguous classes checked via covariance identity. Not the original ecological estimand or actionable policy.
