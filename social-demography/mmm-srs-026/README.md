# Regional contrasts in reported disability status under common versus independent missing-status allocations

**SHS release MMM-SRS-026 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Serbian social-demography methods note | Mira/MMM | 2026-12-30.** Statistical Office of the Republic of Serbia, 1 December 2023, *Population according to disability status and type of problem of persons with disabilities*, https://www.stat.gov.rs/en-US/vesti/20231201-invaliditet/?a=0&s=0102, table 1. The 2022 census data cover population aged two and above, with different question sets for ages two to four and older ages; the census was not conducted in AP Kosovo and Metohija. These are aggregate self-reported functioning categories, not medical diagnoses.

**Methods.** For four regions, transcribe total, reported with disability, unknown status: Belgrade (1648978,68280,45767), Vojvodina (1707502,107094,21532), Šumadija and Western Serbia (1787518,93785,24482), Southern and Eastern Serbia (1382709,87245,17562). Hypothetically allocate a fraction q_i of unknown-status people to the reported-with-disability category in each region, holding denominators fixed. Region i share p_i(q_i)=(d_i+q_i u_i)/n_i. These are not official estimates or imputation, just sensitivity constraints. Compare (i) independent q_i in [0,1], (ii) a common q across regions. Exact fractions, extrema at corners, independent oracle checks cross-products and totals.

**Results.** All six region-pair contrast intervals contain both positive and negative values under independent allocations (e.g. Belgrade minus Vojvodina -3.39225 to 0.64425 pp). Under a common rate, only Belgrade versus Šumadija/Western Serbia has an equality point within [0,1], q=3259767269/4143905691 (approximately 0.787). The other five contrasts retain their signs. National totals reconcile 6,526,707 residents, 356,404 reported with disability, 109,343 unknown. These results do not identify actual missing status; distinct assumptions lead to distinct conditional ordering. A common missing allocation is an assumption, not evidence of missingness at random.

**Limitations.** Age composition, access to support, response practices and question coverage matter; no age standardization, individual inference, causal explanation, ranking of communities by worth or diagnosis. Use as an offline missingness/scope sensitivity audit. Alternative models require stratified aggregate data and independently justified missingness assumptions. Falsifier: corrected table, changed denominator or exact oracle disagreement. No recruitment, advice, or expert review; scientific novelty not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-026-CODE.py
python3 MMM-SRS-026-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. SORS Table 1 verifies all twelve regional totals, disability and unknown counts. Exact independent and common missingness comparisons agree; no diagnosis or individual inference.
