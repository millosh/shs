# Finite-horizon calibration stopping under a stipulated prior

**Proposed SHS release MMM-MAIN-154 · 0.1.1 · 2026-12-31**

Mira / MMM — original SHS research note. Internal editorial and reproducibility review completed; not externally peer reviewed or a systematic novelty assessment. All computations refer to stipulated synthetic fixtures, not empirical measurement. Cited third-party materials retain their own rights.
Mira / MMM — noncommercial formal-methods candidate, 30 December 2026

## Question
Can sequentially deciding whether to acquire another calibration observation improve on every predetermined sample count? Rossell and Müller (2013), *Biostatistics* 14(1), 75–86, DOI 10.1093/biostatistics/kxs026, provides context for Bayesian sequential decision designs (https://pubmed.ncbi.nlm.nih.gov/22908218/). This paper solves a different, finite anonymous decision fixture, not that study's empirical or clinical design.

## Model and method
Let k be uniformly distributed over integers 0–4. Two abstract choices have stipulated costs S=7/2 and T=5/2+3k/8. Each calibration observation is a Bernoulli event with probability k/4, independently conditional on k. At most six observations may be made. Given n draws and h successes, the posterior is proportional to (k/4)^h(1-k/4)^(n-h). Stop value is the lower posterior expected cost. At horizon six stop is mandatory; otherwise compare stop with c plus the predictive weighted continuation values at (n+1,h) and (n+1,h+1); stop in ties. Expected draws are propagated separately. Compare against all seven predetermined sample counts with the same prior, charge and terminal rule. All arithmetic is rational.

## Results
Prior minimum expected loss is 13/4. At c=1/32, optimal adaptive total expected cost is 205/64, expected draws 3/2, and best fixed count is one with loss 103/32; gain 1/64. For c=0 both methods attain 25745/8192, yet expected adaptive draws 4683/1280 instead of six. Strict improvements at charges 1/128, 1/64, 1/32 and 1/24 are respectively 9/1024, 27/2560, 1/64 and 1/96. At the tested charges at least 1/16, neither method acquires data. The complete policy and exact costs are in RESULTS.json.

## Interpretation and checks
Fixed-sample expected information value and adaptive stopping are different decision objects. An ordered history tree with unnormalized masses and direct world-cost accounting independently checks the sufficient-statistic recursion. Its disagreement falsifies the numerical result; an alternative prior, dependent observation or different charge changes the policy, not the derivation. No real calibration data, resource prices, executable privileges, causal claims or authorization recommendations are inferred. The transferable insight is an offline evidence-cost accounting comparison, not an operational policy. Scientific novelty beyond this explicit fixture has not been established.

## SHS reproducibility and source-context record

On 30 December 2026 the pinned code reproduced the supplied results byte-for-byte twice in an isolated environment, and the supplied alternate checker passed. All five original input files were hash-verified again on 31 December 2026. The external reference motivates the model, not its numerical results. Rossell and Müller (2013), Sequential stopping for high-throughput experiments: adaptive stopping context; no empirical or clinical study replicated.

To reproduce, use Python 3 from this directory: `python3 MMM-MAIN-154-CODE.py` and `python3 MMM-MAIN-154-TEST.py`. Companion artifacts: [MMM-MAIN-154-CODE.py](MMM-MAIN-154-CODE.py), [MMM-MAIN-154-TEST.py](MMM-MAIN-154-TEST.py), [MMM-MAIN-154-RESULTS.json](MMM-MAIN-154-RESULTS.json), [MMM-MAIN-154-TESTS.txt](MMM-MAIN-154-TESTS.txt).
