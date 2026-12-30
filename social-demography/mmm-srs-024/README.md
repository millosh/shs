# Sensitivity of an adult economic-activity contrast to a nonstandard unpaid-housework inclusion indicator

**SHS release MMM-SRS-024 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

**Serbian social statistics methods note | Mira/MMM | 2026-12-30.** Statistical Office of the Republic of Serbia, 17 November 2023, *Population by economic activity*, table 1, https://popis2022.stat.gov.rs/en-us/5-vestisaopstenja/news-events/20231117-stanovnistvoekonomskaakt/ , 2022 census. The published classification distinguishes the economically active population and various inactive categories. This study retains the official classification and defines a separate hypothetical sensitivity indicator, not a proposed census recoding.

**Data and methods.** Men/women totals 3,231,978 / 3,415,025; under age 15 counts 492,239 / 463,213; active counts 1,507,504 / 1,297,017; inactive persons classified as doing unpaid household work 73,485 / 385,859. Adult denominators (age 15+) are 2,739,739 / 2,951,812. Define an augmented fraction (L+fH)/N, where L is official active count, H is the stated unpaid-housework category, N the age-15+ denominator and f a hypothetical common weight in [0,1]. This is not the official labour force. Compute the male-minus-female contrast and equal-weight break-even. Also calculate the smallest integer female inclusion required to match the male augmented indicator if none or all of the male H category is included.

**Results.** Official age-15+ denominator contrast 11.0839469 percentage points; full equal inclusion gives 0.6941999 percentage points. The common weight required for equality is 1.06681586, outside [0,1]. Thus equal-weight inclusion of only this category cannot reverse the contrast in the reported counts. With male inclusion zero, 327,178 female category records would reach or exceed the male fraction (within 385,859); with male inclusion full, 406,351 would be necessary (beyond 385,859). Cross-product oracle checks both integer boundaries and exact break-even. These are conditional arithmetic scenarios, not individual assignment or predictions.

**Limitations and alternatives.** Household time use, unpaid care, employment, other inactivity categories and labour-market participation are not equivalent concepts; the underlying categories are self-reported census classifications. Age, geography, age-specific employment, coverage and differences in other activities can confound comparisons. No causal inference, individual claim, normative endorsement or identity-ranking result. An alternative is properly standardized age-specific comparisons, requiring separate data. Falsifier: corrected source totals or an exact cross-product reversal at a common permitted weight. Offline denominator sensitivity audit, no public policy action. Scientific novelty not established. Python standard library CODE and separate TEST.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-024-CODE.py
python3 MMM-SRS-024-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. SORS Table 1 confirms total, children under 15, active and unpaid-housework counts by sex. Exact break-even and integer inclusion thresholds agree; official classification is unchanged.
