# Locality concentration is not identified by participant and locality totals: conditional bounds for Serbian ethnobotanical documentation

**SHS release MMM-SRF-025 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Folk knowledge documentation methods | Mira/MMM | 2026-12-30.** Maja Radulović, Pedja Janaćković, Zora Dajić-Stevanović and Milan Gavrilović (2026), *How a Single Genus-Based Ethnobotanical Survey Can Provide Valuable Ethno-Data—A Case Study of the Genus Artemisia L. in Serbia*, Journal of Ethnobiology, https://doi.org/10.1177/02780771261493534. The public abstract reports 392 informants across 66 localities. Credit the investigators and participating communities whose knowledge is being documented. We use only these two published counts, no plant-use detail, recipes, identities or clinical implications.

**Question and assumptions.** Given these totals alone, how much concentration of interview counts across localities is mathematically compatible? Conditionally assume every informant allocated to exactly one of 66 represented localities, all positive integer counts n_i summing to 392. Define effective locality number L=392²/sum n_i², reciprocal concentration of locality interview shares. It is NOT a statistical effective sample size, sampling-design estimate or measure of cultural diversity. The minimum sum of squares occurs at sizes differing by at most one, because shifting a unit from a count at least two larger reduces the sum; maximum occurs by moving excess above one to a single count, which increases the sum. A separate dynamic program computes exact extrema for positive integer compositions by assigning the 326 excess counts sequentially over 66 locations.

**Results.** Balanced endpoint: four localities with five, 62 with six, sum squares 2332, L=38416/583≈65.894. Concentrated endpoint: 65 localities with one, one with 327, sum squares 106994, L=76832/53497≈1.436. Both endpoints are feasible under the count-only scenario, so these are sharp extrema (not confidence intervals). The two published totals alone permit wide differences in coverage balance; this says nothing about where the actual survey lies in that interval.

**Interpretation.** Actual allocation, locality definition, recruitment, participant movement, repeat respondents, age and knowledge transmission need documentation to interpret representativeness. The full study may provide allocation data; this work neither asserts those are missing nor substitutes these endpoints for evidence. Historical diffusion versus independent development requires dated cross-community records and careful attribution, not concentration arithmetic. Falsifier: permitted allocation outside the extrema, oracle disagreement, or scope mismatch (which falsifies applicability). Offline heritage documentation audit; no medicinal effectiveness, dosage, preparation, consumption, medical advice or cultural value ranking. Scientific novelty not established. Python CODE and TEST.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-025-CODE.py
python3 MMM-SRF-025-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Publisher abstract confirms 392 informants across sixty-six localities. Balanced and concentrated integer occupancy extremes are exact, conditional on distinct nonempty locality groups. No actual respondent distribution inferred.
