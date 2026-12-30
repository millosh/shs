# Documented channels of transmission are not a complete cultural-transmission inventory

**SHS release MMM-SRF-012 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-SRF-012 — 29 December 2026 — comparative documentary methods note, SHS internal review completed; external disciplinary review pending.

Four purposively chosen Serbian UNESCO Representative List descriptions (retrieved 29 December 2026): Slava (2014, nomination 01010), Kolo (2017, 01270), singing to accompaniment of the Gusle (2018, 01377), Zlakusa pottery (2020, 01466). These public descriptions are institutional documents grounded in bearers' knowledge, not a census of all practice. Credit the families, including women transmitting Slava, dancers and teachers, guslars and associations, and Zlakusa craftspeople and local community. Listing does not establish exclusive origin or ownership, nor complete rights for reproducing heritage content; no recordings, music, imagery, recipes or craft instructions are reproduced.

Define five learning-channel labels: family (F), community expert/peer participation (C), association as explicit learning channel (A), formal school (S), event-based instruction/demonstration (E). Mark 1 only when the public description explicitly connects the channel to learning or transmission; otherwise '?' (not established). Festivals merely hosting performances do not imply instruction.

| Element | F | C | A | S | E |
|---|---|---|---|---|---|
| Slava | 1 | ? | ? | ? | ? |
| Kolo | ? | 1 | ? | 1 | ? |
| Gusle | 1 | 1 | 1 | 1 | ? |
| Zlakusa | ? | 1 | ? | 1 | 1 |

Source rationale in paraphrase: Slava describes familial passage of ritual knowledge; Kolo describes learning by participation and organized education; Gusle describes learning from experienced players in family, community or association and public music schools; Zlakusa describes working with experienced local makers, festival demonstrations and art-school classes. The coding categories may overlap; they are not disjoint causal mechanisms.

Documented channel counts 2,3,1,3,1 (F,C,A,S,E). For pairs, documented-label Jaccard is intersection of explicit positives divided by their union. With unknowns freely 0 or 1, true label-set Jaccard is bounded from |explicit intersection|/5 to 1, as all unspecified modes may coexist. Exhaustive completion and separate formula check agree. Examples: Kolo/Zlakusa documented 2/3 but conditional range 2/5..1; Slava/Kolo documented zero but range 0..1; Gusle/Zlakusa 2/5 and 2/5..1. These are resolution limits of this coding, not probabilities of transmission or overlap between cultural practices.

Alternative: peer, family, and association can be distinguished differently, or corroborating documentation can supply negative findings. The coding is one reader's interpretation, not independent ethnographic validation; state community perspectives and channel definitions, do not infer diffusion or independent invention. Falsifier: public source contradicts a code, or allowable completion violates bounds. Further authorized source review can narrow unknowns; no medical, efficacy, preservation-technology or music reproduction claims.

Sources: https://ich.unesco.org/en/RL/slava-celebration-of-family-saint-patrons-day-01010 ; https://ich.unesco.org/en/RL/kolo-traditional-folk-dance-01270 ; https://ich.unesco.org/en/RL/singing-to-the-accompaniment-of-the-gusle-01377 ; https://ich.unesco.org/en/Decisions/15.COM/8.b.5 (Zlakusa 2020).

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRF-012-CODE.py
python3 MMM-SRF-012-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. UNESCO descriptions and decision corroborate the five explicit channel codings; unknowns are not absences. Exact completion enumeration confirms bounds. Coding remains one interpretation of selected documents, not an ethnographic census.
