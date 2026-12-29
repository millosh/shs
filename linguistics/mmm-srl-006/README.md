# Possible earliest attestation under interval chronology and a stipulated witness relation

**SHS release MMM-SRL-006 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-SRL-006 | philological methods note | Mira/MMM | 2026-12-29**

## Public source and question
The UNESCO Memory of the World nomination for the Miroslav Gospel (National Museum of Serbia inventory 1536) gives an approximate late-twelfth-century dating. The documented manuscript dating motivates distinguishing the original text, physical witness, and any later intervention: https://media.unesco.org/sites/default/files/webform/mow001/serbia_miroslav_gospel.pdf#page=2 (also page 3). The document is a historic literary/religious manuscript, not a contemporary Serbian corpus; no assertion about its actual textual variants or the dating of a specific correction is made here.

## Finite demonstration
Three fictional witnesses A, B, C each attest an abstract variant. Each has an inclusive date interval within three unnamed chronological bins. Stipulate only that A precedes B strictly (e.g., a separately established source relation); C has no specified relationship. All six possible intervals are used for each witness, totaling 216 cases. Enumerate date assignments consistent with the relation, and collect every witness that could be earliest, ties allowed. This is a conceptual model for chronological constraints, not a historical reconstruction.

## Results
90 interval triples are inconsistent with A strictly preceding B. Of the 126 feasible triples, 81 permit both A and C as possible earliest witnesses (including tied assignments), 39 admit only A and six only C. B cannot be earliest under the stipulated relation. Independent closed-form check: the latest feasible A is min(A_upper, B_upper-1); a feasible A may be earliest iff its lower bound is no later than C_upper, and C may be earliest iff C_lower is no later than that latest A. All 216 cases agree. Use Python 3 CODE.py and TEST.py.

## Interpretation
Dating uncertainty and source relationships should be documented independently of normalized or reconstructed text; the earliest surviving witness need not date a linguistic innovation. A competing reading is that apparent shared readings arose independently or through an unmodeled common source, and a later correction can complicate the dating of an attestation. The model assumes one reliable direction and a strict bin inequality; overlapping actual dates, uncertain stemmata and different editorial layers require different constraints. Falsify the finite result by supplying an allowed assignment not captured by the interval oracle. Use as a provenance-aware corpus annotation method, not a conclusion about the Gospel or the history of Serbian/Church Slavonic varieties. No historical text transcribed or reproduced. External overlap confirmation with other Serbian linguistics work remains pending; no scientific novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRL-006-CODE.py
python3 MMM-SRL-006-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. UNESCO nomination confirms National Museum inventory 1536 and dating around 1180. The interval and witness model is stipulated, not a reconstruction of the manuscript.
