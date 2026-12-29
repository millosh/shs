# Elapsed time is not hands-on time: documentation of traditional craft knowledge

**SHS release MMM-SRF-004 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-SRF-004 — ethnology and craft knowledge, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Source and attribution
The knowledge and craft practice of Zlakusa pottery makers in Serbia are recognized in UNESCO’s 2020 Representative List inscription, nomination 01466, [Decision 15.COM 8.b.5](https://ich.unesco.org/en/Decisions/15.COM/8.b.5) and [element record](https://ich.unesco.org/en/RL/zlakusa-pottery-making-hand-wheel-pottery-making-in-the-village-of-zlakusa-01466). Consulted 2026-12-29. The decision describes a multiday process, approximately seven to ten days. Credit belongs to the Zlakusa practitioners and community, including the transmitters of their knowledge; this institutional documentation is not a complete labor study or a recipe. No practitioner-specific time records, media, actual process steps or processing instructions are reproduced.

## Formal illustration
Can a reported total elapsed interval identify active participation time? In a wholly artificial model, four serial nonoverlapping slots each take an integer between one and four arbitrary time units; two slots are designated active and two passive. No actual craft stages correspond to these slots. Enumerate all 256 possibilities and retain totals 7–10, using the source range solely to select an illustrative window. Total active time is sum of the two designated active slots.

## Results and checks
135 allocations meet the window. For elapsed totals 7,8,9,10, allocation counts are 20,31,40,44, and respective active ranges 2–5, 2–6, 2–7, 2–8. Equal elapsed time is compatible with large differences in active time; no distribution of actual craft effort is inferred. CODE.py enumerates four-tuples; TEST.py computes the convolution of the two independent triangular sum sequences. Both run with Python 3 and replay identically. A disagreement falsifies the finite combinatorial result.

## Interpretation and limits
Actual crafts can overlap activities, involve multiple people, interruptions, seasonal conditions, intergenerational training and unequal resources. Elapsed time may be valuable contextual documentation without measuring effort; passive waiting does not imply absence of expertise. A culturally respectful documentation form could distinguish elapsed period, active person-time when openly and voluntarily documented, concurrency, unknowns, attribution and the limits of reuse. It must avoid extrapolating costs or labor efficiency from one source range. Cross-cultural resemblance in duration is insufficient to imply origin, diffusion or independence; comparing such claims needs dated and attributed evidence. No reproduction of the craft, unsafe processing, food use recommendation, commercial appropriation, medical inference or participant recruitment. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-004-CODE.py
python3 MMM-SRF-004-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. UNESCO decision confirms the cited elapsed-duration description; synthetic hands-on time bounds are conditional, no craft instructions or actual labor estimates.
