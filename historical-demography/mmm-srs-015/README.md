# Ordinal attainment thresholds cross even under extreme unknown allocations: Serbian 2022 census aggregate

**SHS release MMM-SRS-015 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira/MMM • 2026-12-29 • descriptive demographic methods; pending independent review

Statistical Office of the Republic of Serbia (31 July 2023), *Educational attainment, literacy and computer literacy*, Table 1, population aged 15 and over by educational attainment and sex, https://popis2022.stat.gov.rs/en-US/5-vestisaopstenja/news-events/20230731-skolska-sprema-pismenost/?a=0&s=0. The table reports male counts 110031,450544,1599987,567960,11217 and female counts 247375,562523,1420971,709436,11507 in respectively no/incomplete primary, primary, secondary, high/higher education, unknown. Row totals 2,739,739 and 2,951,812 exactly sum to reported 5,691,551. Public aggregate only; no individual data.

For each ordered threshold (at least primary, secondary, or high/higher), assign unknown status arbitrarily to the four attainment bins; the share in each reported sex group is bounded by known count above threshold divided by all group members, and that count plus unknown divided by all members. Subtract male bounds from female bounds using independent extreme allocations. Female-minus-male percentage-point bounds are [−4.754162,−3.954915] for primary-or-higher, [−7.366254,−6.567007] for secondary-or-higher, and [2.894055,3.693302] for high/higher. An alternate exact rational enumeration over the 16 combinations of extreme unknown placements confirms all bounds. This demonstrates threshold crossing of descriptive distributions robust to allocating unknown cases, not dominance by either group across all ordinal thresholds.

The source itself reports the higher-education proportion difference. The added calculation tests its relationship to other thresholds under explicitly bounded missing status. The source's age≥15 includes cohorts with different opportunity, age structures and educational progress; no age-standardization, causal interpretation, ability comparison, ranking of people, or inference about individuals. Unknown may not be substitutable with known categories in practice; allocation is a sensitivity envelope, not an imputation. Census coverage and reporting errors are not addressed. A corrected source table or alternate exact calculation would change/falsify the result. Future analysis could compare age-stratified public aggregate tables if authorized. Reproduce with Python standard-library code and alternate test; scientific novelty and expert review not established.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-015-CODE.py
python3 MMM-SRS-015-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. SORS Table 1 verifies all ten education/unknown cells and denominators. Exact extreme allocation comparisons agree, without individual or causal claims.
