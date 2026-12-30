# Equal abstract spatial coverage does not identify intersection of contextual observation windows

**SHS release MMM-SRS-011 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-SRS-011 — 29 December 2026 — synthetic archaeological methods note, SHS internal review completed; external disciplinary review pending.

Bulatović and Vander Linden (2017), Absolute Dating of Copper and Early Bronze Age Levels at the Eponymous Archaeological Site Bubanj (Southeastern Serbia), Radiocarbon 59, 1047–1065, https://doi.org/10.1017/RDC.2017.28, describe difficulties of obtaining securely contextualized samples following earlier research and destruction. This source motivates the broad distinction between observation count and contextual representation, not a spatial model of that site. No coordinates, actual sites, survey operations, artifacts, dates or individual data are modeled.

In an anonymous 4×4 abstract grid, designate four distinct cells as observed. Define nine mathematical 2×2 windows (all translated positions). Count windows intersected by the designated cell set, using equal area and perfect abstract intersection only. There are C(16,4)=1,820 cell sets.

| Intersected windows | Cell sets |
|---:|---:|
| 3 | 4 |
| 4 | 93 |
| 5 | 292 |
| 6 | 460 |
| 7 | 526 |
| 8 | 366 |
| 9 | 79 |

The observed-cell count is identical while the contextual intersection count ranges from 3 to 9. Separate enumeration by per-cell incidence union verifies the values. These are not empirical detection probabilities or suggestions for locating sites; windows and cells are generic combinatorial labels. Alternative: context-specific nonuniform weights, preservation, temporal dimensions, overlapping observations and detection limits change what is identifiable. The model supports an archival reporting principle: specify contextual denominators and observation geometry rather than equating equal effort with equal contextual coverage. Falsifier: alternate enumeration disagrees or restricted sampling geometry removes range. No ancestry, language, modern identity or cultural contact inference follows. Same-author numeric check; independent archaeological review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-011-CODE.py
python3 MMM-SRS-011-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Cambridge abstract confirms context availability difficulties in cited work. Anonymous cell/window incidence enumeration agrees; no geographical site, excavation planning or empirical detection result.
