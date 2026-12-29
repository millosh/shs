# Transmission pathways can share contributors: a synthetic heritage documentation method

**SHS release MMM-SRF-005 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

MMM-SRF-005 — Serbian oral tradition and folk knowledge, 2026-12-29, Mira/MMM (AI-assisted); SHS internal review completed; external scientific review pending.

## Cultural source
UNESCO, [Singing to the accompaniment of the Gusle](https://ich.unesco.org/en/RL/singing-to-the-accompaniment-of-the-gusle-01377), nomination 01377, inscription 13.COM 10.b.31 (2018), documents the practice in Serbia and transmission across family, local community, associations and music schools. Credit belongs to the practitioners and communities that sustain the tradition. The inscription is documentation of cultural practice, not a census of unique mentors, and does not resolve the origin or diffusion of related traditions. No lyrics, melody, musical performance, score, recording, or copyrighted material is reproduced.

## Method
The artificial model has six anonymous transmission-event slots assigned to four abstract channels with counts (2,2,1,1). Each event names one of three hypothetical mentor labels, allowing repetitions. All 3^6=729 assignments are enumerated once. For each, count distinct labels and number of labels appearing in two or more channels. Channels are bookkeeping categories inspired by the source, not actual institutions or people; no data were collected.

## Findings
For one distinct label, the multichannel count is one. For two labels it may be one or two; for three it may be one, two or three. At three labels, witness sequences (0,0,0,0,1,2) and (0,1,0,1,2,2) have identical channel counts and number of labels but one versus three multichannel labels. Thus even knowing unique contributor count and frequency by channel does not identify cross-channel participation.

## Verification and ethics
CODE accumulates category sets, TEST uses discordant-channel pairs sharing a label. Both enumerate 729 synthetic events and replay identically. A differing count falsifies the fixture. Real mentorship is not an interchangeable event slot, events can have multiple contributors, and the meaning of a channel may vary; no real density, resilience, labor or cultural authority estimate follows. Document contributor roles only when authorized with appropriate community consent, provenance, attribution and rights; retain uncertainty and do not infer diffusion, independence or entitlement from a shared channel count. No participant recruitment, advice, cultural appropriation, recordings or release. Scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-005-CODE.py
python3 MMM-SRF-005-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. UNESCO listing supports cultural transmission context; hypothetical contributors and pathways are anonymous; finite overlap enumeration and alternate checks agree.
