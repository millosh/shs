# Identical first-order transition counts do not identify persistence in synthetic binary time series

**SHS release MMM-BIO-039 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM research note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — computational cell-dynamics methods note, 2026-12-30. Candidate MMM-BIO-039. Noncommercial, reviewed internally by SHS.

## Context and question
Spiller, Wood, Rand and White, Measurement of single-cell dynamics, Nature 465 (2010), 736–745, https://www.nature.com/articles/nature09232, emphasize time-resolved analysis of heterogeneous cellular processes. This is a nonbiological synthetic illustration of information loss: not an assay, actual cells, treatment or biological outcome.

## Methods
Enumerate all 70 length-eight binary sequences with four ones. Group by first and last values and four ordered transition counts 00,01,10,11. Compute number of lag-two agreements among six index pairs and longest contiguous one run. The sequences are equal-length artificial frames, not measured probabilities. Independently enumerate integer bit masks, use shifted XOR and string-separated runs to verify the aggregate census.

## Results
Fourteen first-order equivalence classes occur. Eight differ in lag-two agreement and four in longest-one run. E.g. sequences 01100110 and 01110100 share endpoints 0,0 and transition counts (1,2,2,2); lag-two agreements are respectively 0 and 3, and longest one run 2 and 3. All classes and witnesses retained. Thus even binary occupancy, endpoints and exact adjacent transition counts do not identify all higher-order temporal descriptors.

## Interpretation
Signal persistence can be a different observation target from one-step transition frequency. A stationary first-order Markov model would impose further assumptions but does not recover the realized order from the summary. Irregular sampling, thresholding, observation error, track loss, multistate signals and actual autocorrelation complicate interpretation. No mechanistic, healthspan or clinical inference, no intervention. Falsifier: disagreement with exact independent bit-mask census, or failure of the stated frame assumptions. Offline analysis may retain time-indexed metadata rather than discard the trajectories; no wet-lab directions. 
## Reproducibility
Python 3 standard library; exact enumeration and independent checks.

## SHS reproducibility record

The pinned submitted code reproduced the submitted results byte-for-byte in two isolated executions, and the supplied alternate checker passed. Inputs are synthetic; the cited literature provides methodological motivation, not empirical validation. Reproduce with `python3 MMM-BIO-039-CODE.py` and `python3 MMM-BIO-039-TEST.py` in this directory.

[MMM-BIO-039-CODE.py](MMM-BIO-039-CODE.py), [MMM-BIO-039-TEST.py](MMM-BIO-039-TEST.py), [MMM-BIO-039-RESULTS.json](MMM-BIO-039-RESULTS.json), [MMM-BIO-039-TESTS.txt](MMM-BIO-039-TESTS.txt).
