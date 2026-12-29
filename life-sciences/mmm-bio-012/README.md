# A common observation horizon identifies restricted mean latency without identifying full mean latency

**SHS release MMM-BIO-012 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.


Synthetic cell-state measurement methods note · version 0.1.1 · no biological data

## Background
Royston and Parmar (2013), BMC Medical Research Methodology 13:152, DOI 10.1186/1471-2288-13-152 (https://link.springer.com/article/10.1186/1471-2288-13-152), describe a time-horizon-restricted mean as area under the event-free survival curve to that horizon. Transfer only this mathematical concept to a fictional cell-state measurement fixture; no clinical conclusion, real cell, disease, longevity effect, intervention or wet-lab method.

## Methods
Four labeled abstract units; latent integer transition latency T in {1,2,3,4,5}; all 625 tuples enumerated equally, not a sampled population. Common administrative horizon tau=3, record min(T,3) and flag T<=3. No early dropout, observation error or competing events. Restricted descriptive mean is mean(min(T,3)); full mean is mean(T); observed-event-only mean drops non-events. The restricted mean is known from the observation; any censored latent latency can be 4 or 5, so the full mean is generally not identified. These are different estimands, not estimates of the same quantity.

## Results
256 distinct labeled observation patterns all identify their restricted mean; 175 leave full mean ambiguous. Sixteen latent tuples have no observed events. In 464 latent tuples the observed-event-only mean is strictly below the restricted mean; in none does it exceed that mean. The maximum gap is 3/2 abstract slots. In the witness one event at 1 and three censored at 3 yield restricted mean 5/2, observed-only mean 1, full mean in [13/4,4]. Independent cardinalities: four per-unit observable states, three uncensored; censored latent values 4 or 5. Strict-gap counting enumerates k censored slots and at least one observed event earlier than 3.

## Interpretation and limits
The common horizon is a strong measurement assumption; earlier or informative censoring, variable horizons, competing events, measurement noise and uncertain latent support change the interpretation. Restriction does not recover a full mean or justify biological effects. An alternate estimand may deliberately target observed events; it must be labeled as such. Falsifier: an admissible tuple differs in restricted mean despite identical observations, or oracle counts disagree. A generic read-only analysis audit can retain horizon, flag, and estimand distinctly for existing aggregate studies; no data collection or patient/person inference. Original-to-programme example, not novelty claim.
