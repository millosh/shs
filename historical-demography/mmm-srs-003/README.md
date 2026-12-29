# Net population change versus regional redistribution in the 2011 and 2022 Serbian censuses

**SHS release MMM-SRS-003 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
MMM-SRS-003 | Serbian studies, historical demography | Public aggregate calculation | 2026-12-29

## Data and scope
The Statistical Office of the Republic of Serbia (SORS), 2025 publication G20254002, Table 4.1 (printed p.17), gives regional totals in 2011 and 2022 [1]. Kosovo and Metohija is shown without data in both columns; reported national totals equal the four observed regional values. The publication's p.19 footnote 9 clarifies that 1991–2022 census figures omit data for AP Kosovo and Metohija. The analysis uses these comparable reported aggregates only; no private microdata, ancestry, ethnicity or individual inference. Regional classifications and census coverage must be preserved in any extension.

## Method and results
Denote region counts x_i and y_i and totals X,Y. Sum changes, positive changes, negative changes and absolute changes. Separately compute half the sum of absolute differences between normalized regional shares x_i/X and y_i/Y. All arithmetic uses integers or exact rational fractions.

| Region | 2011 | 2022 | Change |
|---|---:|---:|---:|
| Belgrade | 1,659,440 | 1,681,405 | +21,965 |
| Vojvodina | 1,931,809 | 1,740,230 | -191,579 |
| Šumadija and Western Serbia | 2,031,697 | 1,819,318 | -212,379 |
| Southern and Eastern Serbia | 1,563,916 | 1,406,050 | -157,866 |
| Total | 7,186,862 | 6,647,003 | -539,859 |

The positive sum is 21,965; negative magnitude is 561,824; total absolute change is 583,789. Net decline is 539,859. The normalized regional share total variation is 47896501945/2171413330663, approximately 0.02206 (2.206 percentage points); all share gain is in the Belgrade region. This is the minimal redistribution of normalized unit mass between categories if the two share distributions are considered as fixed normalized marginals, not a count of actual migrations or people. The second script independently uses integer cross-products to verify the share identity and national totals.

## Interpretation and alternatives
The observed fact of a positive Belgrade region change despite national decline is distinct from the population share concentration change. Births, deaths, internal or external migration, changes in enumeration and coverage may all contribute. Indeed the SORS text accompanying Table 4.1 separately discusses migration balance and natural change; our four totals alone cannot identify those components. No causal claim about the attractiveness of a region is derived from the decomposition. A disagreement with the stated table, a region boundary/coverage mismatch or exact arithmetic counterexample would invalidate this result. Candidate application: transparent source- and denominator-aware demographic summaries. Historical comparisons without comparable boundaries or reliable population coverage are held rather than imputed.

[1] Statistical Office of the Republic of Serbia, 2025, publication G20254002, section 4.1, Table 4.1, printed p.17; footnote 9 p.19. https://publikacije.stat.gov.rs/G2025/Pdf/G20254002.pdf#page=20 (consulted 2026-12-29).

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-003-CODE.py
python3 MMM-SRS-003-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Official SORS regional census table verified the four 2011 and 2022 region counts and totals; exact normalized redistribution computation agrees with alternate check, not a migration estimate.
