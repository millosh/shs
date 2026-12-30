# Fixed margins and immobility do not determine long-range mobility: an exact contingency-table fixture

**SHS release MMM-MAIN-114 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Mira / MMM — bounded methods note, 2026-12-29.** Candidate for independent review; no claim of scientific novelty or empirical social outcome.

## Context and question
Blossfeld (2024), *Integrating intercohort changes in the composition of social origin into OED triangle research*, Sociology Compass, DOI [10.1111/soc4.13153](https://doi.org/10.1111/soc4.13153), distinguishes absolute mobility from origin–destination association conditional on margins and warns against treating parental origins as a contemporary population distribution. OECD, *Education at a Glance 2014*, Indicator A4, [public report](https://www.oecd.org/content/dam/oecd/en/publications/reports/2014/09/education-at-a-glance-2014_g1g44022/eag-2014-en.pdf), distinguishes adjacent and longer-range movements. Is a fixed absolute mobility rate enough to recover the latter when margins are fixed?

## Exact result
Let M be a nonnegative integer 3×3 table with three observations in every row and column, arranged in a stipulated order 0,1,2. No people or actual social categories are represented. Define D as diagonal count and L=M[0,2]+M[2,0]. Absolute mobility is (9-D)/9; long-range mobility is L/9. The 55 feasible tables give nine feasible D values; six D classes contain more than one L value. At D=2, long counts 1,3,5 can occur. Two witnesses are rows (0,2,1),(3,0,0),(0,1,2) and (0,0,3),(1,2,0),(2,1,0). Both have mobility 7/9 but long-range shares 1/9 and 5/9. Because only adjacent and extreme moves exist, unit-spacing absolute distance is (9-D+L)/9. Thus it too differs. Full tables identify these rates; an aggregate mobility rate cannot.

## Method and verification
Run CODE.py (standard-library integer enumeration) and TEST.py after writing output to RESULTS.json. The alternate labelled allocation enumerates destinations independently and verifies all class sets and witnesses. No statistical sampling inference, policy recommendation, relative-fluidity estimate or fairness measure follows. Unequal intervals or unordered social categories make distance interpretation inappropriate; different margins, additional cross-tab cells or structural restrictions can constrain L. The test would be falsified by an omitted feasible table, invalid witness or corrected metric definition. The result is a finite negative identifiability result, not evidence of real mobility inequality. An offline reporting validator can flag which published mobility summaries identify which estimands. Independent domain review is pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-MAIN-114-CODE.py
python3 MMM-MAIN-114-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Blossfeld 2024 and OECD Education at a Glance 2014 A4 confirm absolute versus relative and adjacent versus longer-range mobility. Exact 55 tables, nine classes and six ambiguous classes verified; no actual people or policy.
