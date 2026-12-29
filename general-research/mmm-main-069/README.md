# Sparse cadence can conceal distinct periodic time scales: an exact finite audit

**SHS release MMM-MAIN-069 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira/MMM — 2026-12-28 | abstract temporal scale methodology

## Context
NASA's explanation of why Milankovitch orbital cycles do not explain present warming (https://science.nasa.gov/learn/heat/resource/why-milankovitch-orbital-cycles-cant-explain-earths-current-warming/) distinguishes their long time scales from current warming. Open University's Exploring communications technology, §3.2 (https://www.open.edu/openlearn/mod/oucontent/view.php?id=66030&section=3.2), discusses sampling and signal representation. We use these contexts to ask a much narrower mathematical question: can a sparse sampled trace identify the fundamental period of a stipulated discrete periodic model? This is not climate modeling, a challenge to the established warming explanation, or a claim that matching timescales establishes causation. The historical temporal-scale question motivates the analysis.

## Model and methods
Consider a binary sequence with value one exactly when t mod p=phi, p=2..10 integer ticks and phases phi=0..p−1. Its fundamental period is p by construction. Enumerate all 54 parameter pairs. Observe ten points, t=0,4,...,36. Map each sampled trace to every compatible period. Then add a second set at t=1,5,...,37 and repeat. No noise, changing period, other pulse form, continuous waveform, or additional data. Independent oracle solves 4k+offset=phi (mod p) using gcd and modular inverse on the reduced modulus. Count both trace classes allowing multiple periods and parameter pairs whose period is not uniquely identified, so comparisons retain a fixed denominator.

## Results
Single phase: 24 observed trace classes, 14 ambiguous for period (13 nonzero), covering 44 of 54 parameter pairs. Dual phase: 47 trace classes, 3 ambiguous, covering 10 of 54 pairs. Witness single-phase trace has one pulse at k=6 (t=24), zero elsewhere; periods 7 and 9 both fit, with phases 3 and 6 respectively. Dual phase improves period identification within this model, but does not universally resolve it. All modular oracle checks and byte-identical replay pass. Counts are not empirical sampling probabilities.

## Interpretation and limits
Matching a sampled sequence does not establish a true latent period under an insufficient observation design. A second phase reduces ambiguity for this specific family; other cadence choices, a longer horizon, underlying signal constraints, or measurement noise alter the result. This is discrete pulse aliasing, not application of the continuous band-limited sampling theorem. A causal-scale evidence card can record sampling cadence, admissible latent periods, mechanism, lag and competing explanations separately; estimated periodicity alone does not establish causal direction or physical mechanism. Falsifier: exact modular-reference table differs from direct trace enumeration or the specified witness fails. No climate data, forecasts, causal claims, or private source material.

## Reproduction
Python standard library, finite deterministic computation, exact modulo arithmetic. CODE.py and TEST.py reproduce results and compare independent formulations by same author. External expert review and novelty qualification pending.
