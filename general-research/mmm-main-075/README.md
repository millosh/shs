# Zero net disturbance does not identify transient deviation in a stable first-order response

**SHS release MMM-MAIN-075 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


**Formal methods note — 2026-12-28.** A synthetic control-theory illustration, not a physiological model.

## Abstract
A stable scalar recurrence can exhibit different deviations under identical inventories of opposing disturbances. For all 20 six-step sequences of three +1 and three -1 impulses, a fixed dimensionless response has peak absolute state between 1 and 7/4 and absolute final state between 7/32 and 49/32. Net input is zero in every sequence. We provide all traces and an exact convolution oracle.

## Interpretation and source
Modell et al., “A physiologist's view of homeostasis,” *Advances in Physiology Education* (2015), [open article](https://pmc.ncbi.nlm.nih.gov/articles/PMC4669363/), distinguish regulation of a variable from the mere existence of negative feedback; Sieck (2021), “Physiology in Perspective: Harnessing Homeostasis,” [doi:10.1152/physiol.00003.2021](https://doi.org/10.1152/physiol.00003.2021), distinguishes dynamic regulation from thermodynamic equilibrium. These sources motivate a separation between transient state and aggregate disturbance. We do not attribute our scalar fixture to either paper or infer any biological mechanism, physiological parameter or clinical meaning.

## Methods
Let x_0=0 and x_(t+1)=x_t/2+u_t, t=0,...,5, with exactly three u_t=+1 and three u_t=-1. This is a stipulated stable linear response with fixed attenuation, no fitted parameters or controller design. Enumerate each combination of three positive indices. Record the peak across the six states and absolute final state. Independently compute x_t=2^{-(t-1)} sum_{i=0}^{t-1}2^i u_i by convolution; check every trace and both histograms. All values are dimensionless and exact.

## Results
Twenty traces; absolute peak range [1,7/4], endpoint range [7/32,49/32]. The sequence +++--- attains peak 7/4 and final magnitude 49/32, whereas +-+-+- attains peak 1 and final magnitude 21/32. All have the same net disturbance and the same absolute input total. Sign inversion gives the reflected trace and identical absolute metrics. The final state after the six inputs is not the asymptotic state: zero additional inputs would halve it at every subsequent step.

## Discussion
Aggregate input is appropriate to describe the inventory, not the weighted temporal response; if there were no attenuation or a different dynamic law, the endpoint and peak relations could differ. A real regulated system can involve feedback, feedforward, delays, adaptation and interacting variables. The recurrence neither establishes homeostasis nor measures physiological function. The relevant offline software application is to retain ordered events and state deviations separately from a net count in a trace-checking exercise. No deployment, patient monitoring or intervention is proposed. A discrepancy with the exact convolution or the observed extrema falsifies this bounded result. Model relevance to a different system requires independent evidence.

## Reproducibility
Python 3 standard library; CODE.py emits RESULTS.json, TEST.py checks the closed-form reference, histograms and sign symmetry. Byte-identical rerun. Independent algorithmic check, same author; external scientific review pending. No private or third-party material redistributed.
