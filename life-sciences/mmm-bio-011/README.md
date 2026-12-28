# Baseline-selected synthetic molecular-marker change without latent change

**SHS release MMM-BIO-011 · 0.1.1 · 2026-12-28**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. Released as a research methods note, not external expert peer review. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context is not a restriction on CC0 reuse.


Reproducible methodological note · no human or biological data · version 0.1.1

## Background and model
Barnett, van der Pols and Dobson (2005), *Regression to the mean: what it is and how to deal with it*, International Journal of Epidemiology 34:215–220, doi:10.1093/ije/dyh299 (https://pubmed.ncbi.nlm.nih.gov/15333621/), explain that selection on extreme baseline measurements can produce apparent change even without underlying change. In molecular-aging measurement research such a distinction matters, without implying any specific marker tracks healthspan. This finite synthetic illustration is an original-to-programme methodological example of the known phenomenon, not a new biological effect.

## Methods and results
A stable latent quantity T takes values 0 or 2, each equally represented. Two independent errors take -1 or +1 each with equal weight; X=T+E0, Y=T+E1. Enumerate eight (T,E0,E1) triples exactly. The entire cohort has mean X=Y=1 and change zero. Conditioning on X>=2 selects the two rows with T=2 and E0=+1: mean X=3, Y=2, change -1. X<=0 selects two rows with T=0 and E0=-1: mean X=-1, Y=0, change +1. Latent change is zero for every row. The signed quantities are abstract centered units, not molecular concentrations. Independent conditional calculations reproduce both subgroup changes.

## Interpretation and limits
Extreme-baseline selection is sufficient for apparent directional improvement or deterioration under this assumed observation law; an alternate explanation in actual data could be real longitudinal change, time-varying instrument bias, correlated errors, or selection on latent value instead of measurement. No actual specimens, people, interventions, clinical thresholds, treatments or aging outcome are modeled, and these synthetic means carry no population inference. The example differs from repeated technical measurement variance and mixture-composition examples: conditioning on the first error is the mechanism.

A falsifier of the exact claim is any enumerated input or conditional mean inconsistent with the stated results. For actual observational interpretation, evidence of stable noise, selection rules and an independent longitudinal reference would be needed; persistent changes beyond the model do not validate the model. The read-only implementation possibility is a generic audit of an analysis plan's selection and measurement assumptions before interpreting aggregate changes, not a diagnostic method. Python 3 exact Fraction enumeration and a separate analytic oracle are included.
