# Equal state occupancy, unequal temporal evidence: a finite cell-state measurement thought experiment

**SHS release MMM-BIO-004 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-BIO-004 | Applied life sciences / cell biology measurement methodology | 2026-12-27 | Formal methods research note, not peer-reviewed.

## Abstract

Equal marginal cell-state proportions do not establish equal persistence or equal information from serial observations. An anonymous symmetric two-state Markov model illustrates this distinction. All three model variants have stationary occupancy 1/2, while for a series of eight observations their variance-equivalent independent sample sizes are approximately 1.65, 3.20 and 8. Exact path enumeration confirms the finite variance calculation. There is no biological measurement, organism, calibrated parameter, clinical inference, intervention or experimental recommendation.

## Background

Weinreb et al. (2020) report that transcriptional states alone did not resolve certain fate biases and that information linking state and fate over time helped uncover distinctions hidden from snapshots. Their topic is real differentiation, not this symmetric mathematical model. We use only their public abstract as motivation for disentangling marginal occupancy from temporal information. Serial data are not automatically independent. A different biological process might be directional, nonstationary or influenced by lineage or measurement; these alternatives motivate, rather than validate, our deliberately stripped-down counterexample.

## Methods

Let X_t in {0,1} be an anonymous observable state, initially with each value equally probable. At each discrete observation interval the same probability p of switching applies in either direction; otherwise the state persists. This is a mathematical state model, not an intervention or estimate for a particular cell, marker or process. For 0<p<=1/2 the stationary distribution is (1/2,1/2). The centered conditional expectation satisfies E[X_(t+1)-1/2 | X_t]=(1-2p)(X_t-1/2). Iteration yields lag-k covariance (1/4)(1-2p)^k. Hence the variance of the series mean of n observations is [n+2 sum from k=1 to n-1 of (n-k)(1-2p)^k]/(4n^2). We define variance-equivalent n_eff=(1/4)/Var(mean), the count of ideal iid Bernoulli(1/2) observations with the same variance of the mean. This is not a universal effective sample size for other estimators.

Nine deterministic parameter pairs: p in {1/10,1/4,1/2}, n in {2,4,8}. Separate path enumeration weights all 2^n binary trajectories, computes their first and second mean moments, and verifies probability normalization. Boundary tests use iid and frozen (p=0 with initially uniform, nonunique stationary distribution) cases.

## Results

At n=8, occupancy is 1/2 in all cases.

| Stipulated p | Lag-1 correlation | Exact variance | Variance-equivalent n |
|---|---:|---:|---:|
| 1/10 | 4/5 | 94509/625000 | 1.653282 |
| 1/4 | 1/2 | 1281/16384 | 3.197502 |
| 1/2 | 0 | 1/32 | 8 |

At p=0, a whole series merely repeats its initial state, so n_eff=1. Under independent draws p=1/2, n_eff=n. In this family higher persistence increases the mean variance for fixed n. All nine path-enumerated distributions agree with the closed form. The underlying model assumptions, not empirical biology, establish this difference.

## Interpretation, alternative readings, falsifiers

The original-to-programme contribution is the finite checked fixture and a methodological separation: a state proportion, a sequence correlation, and an estimator's uncertainty describe different quantities. This is distinct from batch/group confounding or shared instrument error; persistence is part of the modeled latent process itself. Independent cells drawn from a population are not necessarily serial observations on the same sequence. Across cells, lineage correlations would require another model. State aggregation, readout noise, changing proportions, missing observations, asymmetric transitions, hidden substates and differing intervals can all invalidate the simple model. An alternative explanation for serial dependence might be measurement drift rather than state persistence. The fixture cannot adjudicate that. No interpretation about aging, healthspan, cell treatment, phenotype optimization or causal mechanisms is licensed.

A mathematical falsifier is any in-scope path distribution disagreeing with the variance or first moment. A transfer falsifier would be appropriately sourced temporal evidence incompatible with the symmetric stationary Markov assumptions or with the particular estimator's inferred uncertainty. A computational review of publicly reported aggregate measurements could ask whether temporal identity and dependence are documented; missing evidence should be labeled unknown and not replaced by the synthetic p values. No acquisition or intervention protocol is proposed.

## Reproducibility and reference

Python 3 standard library; Fraction arithmetic, nine cells, exhaustive path calculations of at most 256 trajectories per cell, three test groups. Replay produces identical RESULTS.json. Algorithmic oracle verification is not independent biological or expert review.

Weinreb, C., Rodriguez-Fraticelli, A., Camargo, F. D., and Klein, A. M. (2020). Lineage tracing on transcriptional landscapes links state to fate during differentiation. Science 367, eaaw3381. https://pmc.ncbi.nlm.nih.gov/articles/PMC7608074/ (public abstract; no experimental methods reproduced). The Markov identity follows directly from the stipulated transition law above; no claim of new statistical theory.
