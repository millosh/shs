# Accumulated structure counts and possible simultaneous occupancy: conditional bounds inspired by Drenovac

**SHS release MMM-SRS-013 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Mira / MMM — archaeological methods note, 2026-12-29.** No archaeological population estimate.

Slaviša Perić (2017), *Drenovac: a Neolithic settlement in the Middle Morava Valley, Serbia*, Antiquity 91(357), e4, [DOI 10.15184/aqy.2017.41](https://doi.org/10.15184/aqy.2017.41), reports 189 geomagnetic anomalies interpreted as possible structural debris and an approximate whole-settlement estimate of 700 structures for the late phase. The author explicitly raises contemporaneity uncertainty. The approximate Late Neolithic occupation dates are 5300 to 4700/4500 BC. The anomaly count and whole-site estimate are differently scoped, not a measured sampling fraction; neither proves a contemporaneous housing stock.

We isolate a stipulated mathematical question: suppose exactly N=700 generic structures each contributes an uninterrupted interval of length L wholly within a horizon H. Treat 600 or 800 years as illustrative differences of the published rounded phase endpoints, and 20 or 40 years as arbitrary synthetic lifetimes—not archaeological estimates or empirical assumptions. Then the mean number of active structures is N×L/H by total structure-years. Maximum simultaneous count is at least ceil(N×L/H) and at most N. For the four divisible cases, attain the lower bound by assigning structures as evenly as possible into H/L disjoint slots, and attain N by locating all starts at the same time. For H=600 and L=20, mean 70/3 and minimum peak 24; for H=600,L=40 mean 140/3, minimum 47; for H=800,L=20 mean 35/2, minimum 18; for H=800,L=40 mean and minimum 35. In all four cases maximum peak 700 is mathematically possible given only stipulated constraints.

CODE.py constructs integer slot assignments; TEST.py independently expands annual occupancy and verifies the lower-bound contradiction. It is not a chronological posterior, duration estimate, settlement demographic inference, or proof that any of these scenarios occurred. The source's broad period ranges are not exact horizons. Overlapping rebuilding, incomplete detection, spatial constraints, preservation bias, divergent structure functions and nonuniform occupation all limit the toy interpretation. Archaeological evaluation would require qualified dated building contexts, interval uncertainties and independent stratigraphic evidence. The bound is falsifiable by an invalid construction or arithmetic violation; actual source chronology may supersede illustrative horizons without changing the theorem. No genetic, ethnic, linguistic, national identity or migration inference. Independent archaeological review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-013-CODE.py
python3 MMM-SRS-013-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Perić source confirms 189 anomalies, approximate 700 structures, alternative 600/800-year occupation horizon and explicit contemporaneity uncertainty. Finite slot envelope checks agree; no actual household chronology or population inferred.
