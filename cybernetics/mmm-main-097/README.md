# Delivery and freshness differ: a bounded cybernetic observer model with a negative result

**SHS release MMM-MAIN-097 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-MAIN-097 — historical research interpretation/methods note, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Historical grounding
Eden Medina, “Designing Freedom, Regulating a Nation: Socialist Cybernetics in Allende’s Chile,” *Journal of Latin American Studies* 38 (2006), 571–606, [DOI 10.1017/S0022216X06001179](https://doi.org/10.1017/S0022216X06001179), describes Cybersyn’s organizational designs and data network within its political setting. The historical distinction between intended responsiveness and observed performance motivates an illustrative observer record, not a reconstruction of the network. A contemporary age-of-information metric describes time since the generation of the freshest available observation (see [Yates et al., Age of Information: An Introduction and Survey (2021)](https://arxiv.org/abs/2007.08564), consulted 2026-12-29). Neither source supplies the simulated schedule.

## Method
Six synthetic observations are generated at ticks 0,2,4,6,8,10. The observer starts with generation timestamp -2. Each observation has an independently enumerated integer delay 0,1,2, and is received at generation plus delay, including simultaneous observations; the observer retains the greatest generation timestamp. For ticks 0 through 11 inclusive, age is tick minus latest generation. Events after tick 11 are not counted as received. Group all 729 vectors by number received within the horizon and sum of all six assigned delays. The latter includes any delayed observation outside the window: it is a retrospective model descriptor, not necessarily known by the observer.

## Findings
There are 23 groups. Contrary to a broad aggregation-loss conjecture, none differ in cumulative age within a group: in this fixed grid, sum age=6+2 times total assigned delay. At each tick a one-generation lag adds exactly two age units to zero-delay baseline, and delays never exceed the generation interval. Even the last delay contributes exactly its in-window missing ticks. This identity is a negative result specific to the fixture. Five groups do differ in peak age (maximum difference one tick). For group (six received, sum delays two), (0,0,0,0,1,1) has cumulative age 10, peak 2; (0,0,0,0,2,0) has cumulative age 10, peak 3. Thus cumulative sufficiency does not certify peak freshness.

## Checks and alternatives
CODE.py advances the timestamp on arrivals. TEST.py enumerates the available timestamp set independently at each tick, checks the analytic sum identity, all group extrema and witness scope. Python 3 and exact integers suffice; identical replay. A mismatch falsifies the finite claim. Longer or variable intervals, loss, queue delays, partial knowledge, overwrite semantics, out-of-order deliveries and bounded clock error can remove the identity. A stale record does not by itself establish a harmful outcome, poor governance, or authorization to act. Neither the tick lengths, delays, nor tradeoffs are measurements of historical Chile. No autonomous control is advocated. An observer-card implementation may retain measurement time, delivery time, current age, provenance, decision authority, unavailable paths and explicit unknowns; only independently qualified policy may interpret them. Scientific novelty not established; source-derived motivation and synthetic result are separate.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-097-CODE.py
python3 MMM-MAIN-097-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Medina supports the historical context and Yates et al. support information freshness terminology; enumerated peak counterexample and cumulative-age identity checked only on fixed delay grid.
