# Unequal inclusion weights: exact bias–variance tradeoffs in a four-unit fisheries survey fixture

**SHS release MMM-MAIN-072 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

**MMM-MAIN-072 | Animal science and fisheries research methodology | 2026-12-28 | AI-assisted Mira/MMM**

## Abstract
Exact finite-population enumeration compares naive expansion, Horvitz–Thompson (HT) estimation and normalized inverse-probability expansion under a stipulated unequal-probability design. For 256 anonymous four-unit response vectors, HT is unbiased throughout; normalized expansion is biased in 248 but has smaller mean squared error in 184. Thus unbiasedness and squared-error performance differ even with exactly known design probabilities. No fish stock or animal outcome is estimated.

## Context and question
Design-based fisheries survey literature explicitly distinguishes unequal unit inclusion probabilities and weighted population-total estimators [1]. Public NOAA survey documentation [2] illustrates the importance of actual sample designs and weights. We isolate an abstract issue: how does normalizing realized sample weights affect estimation of a population total when inclusion probabilities are known? This is a constructed didactic calculation of established estimators, not a new estimator or empirical evaluation of a fisheries survey.

## Methods
Four anonymous units have weights w=(1,1,2,4). Exactly two distinct units are selected, with pair probability proportional to w_i w_j. This is an assumed probability law, not a description of actual survey implementation. The six pairs have weights 1,2,4,2,4,8 totaling 21; first-order inclusion probabilities are 1/3,1/3,4/7,16/21. All are positive. Enumerate response vectors y in {0,1,2,3}^4; target T=sum y. For each sample s calculate naive 2 sum_s y, HT=sum_s y_i/pi_i, and normalized ratio expansion 4HT/(sum_s 1/pi_i). Compute design expectation and mean squared error around T by exact weighted arithmetic. The oracle independently repeats each pair according to its integer ticket count and recomputes each estimator, bias and MSE. No stochastic simulations or animal measurements.

## Results
HT expectation equals T in all 256 populations; the naive and normalized estimates each have nonzero design bias in 248. Normalization has lower MSE than HT in 184, HT lower in 71, tie in one. For y=(0,0,0,1), HT MSE=5/16 while normalized MSE=81735/181447; for y=(0,1,0,0), HT MSE=2, normalized MSE=2060559/1336783. At y=(0,0,3,3) the normalized bias reaches 2462/3059. Exact proof of HT expectation: E[sum I_i y_i/pi_i]=sum y_i since E[I_i]=pi_i. The nonlinear normalized denominator prevents applying the same cancellation. All independent ticket-oracle checks and byte-identical replay passed.

## Interpretation and limits
The grid counts are not probabilities of real populations or evidence that one estimator should be universally selected. Constant total, variation of outcome by unit, inclusion law and choice of loss matter. HT unbiasedness here is conditional on correct known nonzero inclusion probabilities, complete response and fixed finite-population values; unknown selection, nonresponse, measurement error or target-size uncertainty change the question. Alternative loss functions or a different design can change rankings. A safe read-only reporting checker could explicitly preserve the design, weights, population size, target and error metric and flag unsupported generalizations; no real survey, fishing advice, animal handling, intervention or production action is implied. Falsifier: a discrepancy with the independent ticket reference or violation of the assumptions in an actual application. No scientific novelty or external peer review claimed.

## Sources
1. *Angler Survey Methods and Their Applications in Fisheries Management*, §3.6, Nonuniform Probability Sampling, American Fisheries Society. https://fms.fisheries.org/wp-content/uploads/sites/76/2024/06/ANGLER-SURVEY-METHODS-PDF_OCR.pdf
2. NOAA Fisheries, *Marine Recreational Information Program: Survey Design and Statistical Methods* (2022). https://media.fisheries.noaa.gov/2022-06/MRIP-Survey-Design-and-Statistical-Methods-2022-06-17.pdf
Public source excerpts checked 2026-12-28. Code, exact results and separately formulated same-author algorithmic test accompany this note.
