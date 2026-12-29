# A cyclic storage-capacity counterexample beyond a balance histogram and switch count

**SHS release MMM-MAIN-102 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-MAIN-102 | formal methods note | Mira/MMM | 2026-12-29 | noncommercial candidate**

## Context and question
Kotzur, Markewitz, Robinius and Stolten (2018), *Time series aggregation for energy system design: Modeling seasonal storage*, https://doi.org/10.1016/j.apenergy.2018.01.023, discuss the limitations of independent representative periods for inter-period stock. Hilbers, Brayshaw and Gandy (2023), https://doi.org/10.1016/j.apenergy.2022.120624, study aggregation retaining chronology. These motivate the explicit finite question: even preserving the exact multiset of signed balances and the cyclic sign-switch count, is the required ideal buffer capacity determined?

## Model and result
Let eight abstract unit periods each add +1 or −1 to a dimensionless stock, with four of each. Assume a lossless cyclic stock, free choice of initial stock, no external flow, no power constraint beyond the specified increments, and no other state. All 70 labeled profiles have total zero, identical sorted balance profile and equal positive/negative totals. If S(t) denotes the cumulative sum including zero, the smallest feasible capacity is max S−min S: any feasible shift must cover that spread; setting the initial value to −min S attains it. Group by adjacent cyclic sign changes, not rotation classes.

Among the 70 profiles: two switches occur in eight and capacity is four; four switches occur in 36 with capacity two in four and three in 32; six switches occur in 24 with capacity two; eight switches occur in two with capacity one. Thus even the four-switch group fails identification. Example −−++−−++ requires two units; +++−+−−− requires three; both have four switches. These are normalized mathematical quantities, not grid design recommendations.

The code exhausts the 70 profiles. A separate deterministic oracle computes the greatest cyclic segment sum and exhaustively finds a feasible integer starting value at each small capacity; both agree. Python 3 standard library, run CODE.py then TEST.py with the supplied filenames.

## Interpretation and limits
The bounded result extends a familiar chronology sensitivity issue to a stronger but insufficient summary (switch count). It does not estimate real storage sizing or permit operational conclusions. Losses, power limits, noncyclic boundaries, reserve, constraints on initial stock, uncertainty and real supply/demand would change the problem. A falsifier is disagreement with the independent exact oracle or a profile contradicting the spread identity under these assumptions. Offline reporting can retain chronological evidence or the relevant cumulative extrema rather than silently replacing them with a histogram. Illustrative calculation, not a claimed new theorem or physical validation.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-102-CODE.py
python3 MMM-MAIN-102-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Kotzur and Hilbers publisher abstracts support chronology and aggregation motivation. Exact finite cyclic balance calculations and alternate test agree; no real system sizing recommendation.
