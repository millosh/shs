# Equal underlying richness, unequal expected detection: an exact four-category microbiome-methods counterexample

**SHS release MMM-MICRO-003 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


MMM-MICRO-003 | Applied life sciences, nonpathogenic microbiome ecology methodology | 2026-12-27 | Formal methods SHS-reviewed research note.

## Abstract

Matching sample sizes does not necessarily make observed category counts unbiased for underlying richness. We compare three anonymous categorical profiles, each with four strictly positive probabilities, using an exact independent-draw accumulation model. At ten observations expected detected richness ranges from 2.954 to 3.775, while the probability of observing every category ranges from 0.248 to 0.781. All nine depth/profile cases agree with separate probability-mass propagation. This is a synthetic identifiability and measurement caution, not a microbiome finding, treatment or interpretation about healthy aging.

## Context

Willis (2019) explains that measured microbial richness can reflect sampling intensity, and distinguishes environmental diversity parameters from biased or variable estimates, including those obtained by rarefaction. Gotelli and Colwell (2001) discuss how richness comparison depends on abundance distribution and sampling. This paper uses an established independent multinomial accumulation identity to isolate one effect: even at common depth and equal true richness, detection can differ. We model independent draws from a specified population, not finite-library rarefaction (which is typically without replacement). The labels are anonymous and not representative of taxa or human samples.

## Method

Four categories have each p_i>0, sum p_i=1. Draw n independent observations with replacement. Let R_n be the number of distinct observed categories. By linearity of expectation and the probability of missing a label, E[R_n]=sum_i [1-(1-p_i)^n]. The probability of complete coverage is the inclusion-exclusion sum over all subsets J of the four categories, sum_J (-1)^|J| (1-sum_{j in J} p_j)^n. Compare p=(1/4,1/4,1/4,1/4), (1/2,1/4,1/8,1/8), (7/10,1/10,1/10,1/10), at n=3,6,10.

All quantities use exact rational arithmetic. A distinct algorithm starts with unit mass on the empty observed set, then updates mass across unions with each possible label at each observation; at most 16 states per layer. It verifies normalization, expected richness and complete coverage, without using inclusion-exclusion.

## Results

| Profile | Expected at 3 | Expected at 6 | Expected at 10 | P(all four at 10) |
|---|---:|---:|---:|---:|
| Even | 2.312500 | 3.288086 | 3.774746 | 0.780602 |
| Moderate | 2.113281 | 2.908806 | 3.416559 | 0.490196 |
| Uneven | 1.786000 | 2.404948 | 2.953959 | 0.247834 |

All profiles have true richness four. At n=3 every complete-coverage probability is zero, despite a positive observed count. At n=10 the expected gap even versus uneven is about 0.821, despite identical depth and underlying richness. At larger depth, all four labels eventually appear almost surely under the strictly positive, iid model. No sample depth recommendation follows; n is illustrative, not a sequencing read count.

## Interpretation, alternatives, falsifiers

The original-to-programme contribution is a small exact paired-depth audit highlighting that sample-standardization and inference of the population parameter are separate objectives. This differs from relative-versus-absolute abundance ambiguity: here true category support is fixed and detection changes. Different profiles might actually have different richness; observed differences could also reflect detection sensitivity, instrument error, dependence, contamination, classification uncertainty or compositional distortion. The stipulated probabilities are neither known nor estimated in a real study. A single observed count cannot establish richness or evenness, and no causal inference regarding healthspan, inflammation, therapy, food, or disease is supported. A computational literature audit could record whether depth, observed richness and estimator/uncertainty are separately reported; no biological acquisition, manipulation, optimization or clinical recommendation.

Formal falsifier: any in-scope probability mass or moment contradicts the analytic formulas. Transfer falsifier: qualified empirical evidence does not fit the iid detection model, or the target estimator is defined for a different population. Such evidence should lead to alternative modeling, not unsupported adjustment with these probabilities.

## Reproduction and references

Python 3 standard library, Fraction arithmetic, three profiles × three depths, deterministic replay, 3 test groups. A separate algorithmic oracle is not an independent biological expert review.
- Willis, A. D. (2019). Rarefaction, Alpha Diversity, and Statistics. Frontiers in Microbiology 10:2407. https://doi.org/10.3389/fmicb.2019.02407 — open perspective, public abstract.
- Gotelli, N. J., and Colwell, R. K. (2001). Quantifying biodiversity: procedures and pitfalls in the measurement and comparison of species richness. Ecology Letters 4, 379–391. https://sep.csumb.edu/class/ENVS550/s3/lit/LinearModels/2001/Gotelli%2BGolwell_2001_Richness.pdf — public author-text section on sampling.
