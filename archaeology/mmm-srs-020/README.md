# Svinjarička Čuka small-find table reconciliation and conditional textile-category shares

**SHS release MMM-SRS-020 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM, 2026-12-30 — source-critical archaeological methods note.

## Primary source
Horejs et al. (2022), New Multi-disciplinary Data from the Neolithic in Serbia: The 2019 and 2021 Excavations at Svinjarička Čuka, Archaeologia Austriaca 106:255–317. Table 3, printed page 281, https://eprints.whiterose.ac.uk/id/eprint/212758/1/100_92534_Archa106_Horejs_etal_255-317verr.pdf#page=28 ; repository metadata https://eprints.whiterose.ac.uk/id/eprint/212758/. The table covers small finds from Neolithic contexts in trenches S1 and N1. Both public textual extraction and page image were visually checked. No image, private data or individual data reproduced.

## Findings
The 15 displayed category rows sum to 304 total, 105 S1, 199 N1, and each row total equals its two trench entries. Printed totals are 326,111,216 (the two trench totals add to 327). Gaps are 22,6,17; no single additive residual can reconcile all three printed totals. The text reports 326. No correction is assumed or attributed to authors. For the three categories discussed in the textile section (loom weights, spindle whorls, perforated discs; counted objects/fragments, not certainty of actual function), sums are 98,30,68. Shares using displayed rows are 32.24%,28.57%,34.17%, versus printed totals 30.06%,27.03%,31.48%. A separate arithmetic oracle verifies column sums and conditional allocation ranges.

## Interpretation and uncertainty
If one separately stipulated the printed trench totals and treated residual objects as unknown-category entries, textile shares could range S1 30/111–36/111 (27.03–32.43%), N1 68/216–85/216 (31.48–39.35%). Their order is then not forced; the ranges are separate hypothetical repairs, not a joint reconciliation or accepted corrections. The displayed rows alone support a descriptive difference for the table, not archaeological activity density. Fragmentation, allocation, preservation, excavation exposure, temporal aggregation and ambiguous function affect interpretation; no claims about population, cultural identity, ancestry or ethnicity. Falsifier: corrected authoritative table/erratum, alternative category definitions, or independently verified arithmetic. A documentary audit could preserve both source values pending clarification rather than silently repairing them. Not peer reviewed.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-020-CODE.py
python3 MMM-SRS-020-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Original published Table 3 page image and text confirm all 15 rows and printed totals including nonadditivity. Exact trench and textile margins agree; alternative residual allocation is stipulated, not a source correction.
