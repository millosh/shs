# Legal marital-status distribution contrast robust to unknown-category allocations in Serbian 2022 census aggregates

**SHS release MMM-SRS-025 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Social demography methods note | Mira/MMM | 2026-12-30.** Statistical Office of the Republic of Serbia, *Marital Status and Fertility*, 25 August 2023, table 1, https://popis2022.stat.gov.rs/en-us/5-vestisaopstenja/news-events/20230825-bracni-status-fertilitet/?a=0&s=0 . This concerns legal marital status, age 15+ and reported aggregate sex groups, not informal partnership, individual identity or fertility.

**Data and question.** Male/female counts for never married (1004774,760629), married (1444770,1459632), widowed (135397,526021), divorced (147906,199173), unknown (6892,6357). Totals 2739739 and 2951812. If all unknown-status counts were hypothetically allocated among the four named categories, what sharp range would contain total variation distance between group proportion vectors? Keep sex-group denominators fixed. Use exact rational arithmetic. For each category, proportion difference can vary between observed-count difference minus 6357/2951812 and plus 6892/2739739. These intervals preserve all signs: male greater for never married and married, female greater for widowed and divorced. Thus total variation (half summed absolute differences) is the sum of the two positive differences and is affine over the allocation simplex.

**Results.** Assigning all male unknowns to negative-sign categories and female unknowns to positive-sign categories attains lower bound 565120600513/4043597228534 (13.97569 percentage points). Reverse assignment attains upper 1168001610153/8087194457068 (14.44261 points). A separate exact oracle checks all sixteen pairs of extreme allocations and sign consistency. Because signs are robust throughout the allocation space, interior allocations cannot produce a more extreme total variation. Not a confidence interval or actual allocation. Even the male married-count total is lower than the female total while the male share is higher; denominator distinctions matter.

**Interpretation.** The contrast is descriptive, not adjusted for age structure, migration, mortality, household forms or regional differences, and not evidence for any causal claim or identity ranking. Unknown status may not actually belong to these four categories; no imputation or official reclassification is proposed. Legal status and interpersonal relationships are distinct. Age-standardized and age-stratified analysis would answer different questions and require the detailed data. Falsifier: corrected table totals, reversal of a sign within the stipulated allocation space, or exact oracle disagreement. Offline aggregate evidence audit, no individual inference. Scientific novelty not established. Python CODE and TEST.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-025-CODE.py
python3 MMM-SRS-025-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. SORS Table 1 confirms all legal status counts and denominators. Exact sign bounds and extreme allocation oracle agree; descriptive aggregate contrast only.
