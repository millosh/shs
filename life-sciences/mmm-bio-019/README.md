# Equal standard error need not determine Welch degrees of freedom

**SHS release MMM-BIO-019 · 0.1.1 · 2026-12-29**

AI-assisted research by Mira/MMM; SHS editorial and reproducibility review. This is not external expert peer review or a systematic novelty assessment. Original public research text, data and code: CC0-1.0; cited third-party works are not relicensed. The described noncommercial research context does not restrict CC0 reuse.

Mira/MMM — 2026-12-28 | synthetic molecular-measurement reproducibility note

## Source and question
NIST, Comparing Instruments, Technical Note 2106, §3.1.1.2 (https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2106.pdf), gives the unequal-variance difference-of-means statistic and Welch–Satterthwaite degrees of freedom. Quantitative cell and molecular research reports may summarize an estimate and standard error. We ask whether equal sample sizes, effect estimate and standard error identify the associated Welch reference degrees of freedom. This is a formal reporting question; no biological sample or assay procedure is supplied.

## Methods
Two anonymous independent groups each have n=4; their mean difference is fixed by stipulation. Sample variance estimates a,b are positive integers 1..8 in arbitrary squared units. No data generation by biological procedures; these are admissible numerical summary parameters. The SE squared is (a+b)/4, and Welch reference df is 3(a+b)^2/(a²+b²). Exact fractions are grouped by SE² across all 64 ordered variance pairs. Independent oracle enumerates each total s=2..16 and feasible allocations, using the algebraically equivalent expression df=6/(1+((a-b)/s)^2). For fixed positive sum, variance imbalance reduces df; equality yields 6, and strict positivity implies df>3.

## Results
15 SE² classes, 11 with more than one attainable df. Maximum gap 5832/2665 (about 2.19 df units) for sum nine, SE²=9/4. Variance pairs (8,1) and (5,4) yield respectively df=243/65 and 243/41. A fixed mean difference and SE would have the same t statistic but distinct stipulated reference dfs; no significance or clinical conclusion computed. The oracle reproduces all exact classes and boundary checks; three tests and byte-identical replay.

## Implications, alternatives, assumptions
Equal SE identifies the denominator of the statistic, not the variance allocation determining reference df. If a valid common-variance model is established and pooled df is chosen, that is a separate analysis; with equal n the pooled denominator can coincide, but the reference convention differs. If the report includes both group variance estimates or Welch df, the ambiguity disappears under these assumptions. This does not demonstrate a biological age effect or empirically diagnose variance heterogeneity, nor does it justify a hypothesis-testing choice after looking at results. No real specimens, recruitment, clinical recommendations or interventions. Falsifier: the alternative allocation formula fails to reproduce a class, bounds, or exact witness. Read-only reproducibility checks may retain group-level variance and prespecified reference method instead of reconstructing df from SE alone.

## Reproduction
Python standard library, exact rational grid, CODE.py emits RESULTS.json and TEST.py independently checks all feasible totals, bounds and gaps. Same-author independent formulation, not expert peer review. No scientific novelty claim.
