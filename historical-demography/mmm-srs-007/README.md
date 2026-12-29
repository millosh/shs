# Household prevalence versus resident prevalence of one-person households in Serbia: a rounding-bounded contrast

**SHS release MMM-SRS-007 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-SRS-007 | historical demography and social statistics methods note | Mira/MMM | 2026-12-29**

## Source and scope
The Statistical Office of the Republic of Serbia, *Households according to the number of members*, Table 2.13 of https://publikacije.stat.gov.rs/G2023/PdfE/G20232056.pdf#page=43, reports comparable category names for censuses and explicitly distinguishes private from collective households for certain earlier years. The 2022 census release, https://popis2022.stat.gov.rs/en-us/5-vestisaopstenja/news-events/20230707-domacinstavapremabrclan/?a=0&s=0, confirms private household scope. Use only 2011 and 2022 figures; geography/definitions remain those of the official source, not assumed comparable beyond the stated series. Household share and share of private-household residents living alone are distinct denominators.

| Census | Private households | One-person households | Reported average members |
|---|---:|---:|---:|
| 2011 | 2487886 | 555467 | 2.88 |
| 2022 | 2589344 | 773945 | 2.55 |

If H is household count, S one-person count and the displayed mean m is conventionally rounded to two decimals, integer household-member total N lies in [ceil(H(m−0.005)), ceil(H(m+0.005))−1]. This assumes ordinary positive half-up rounding; actual unrounded member totals, if separately available, supersede the interval. Resident prevalence is S/N, not S/H. No person-level information is used.

## Results
The household singleton share is approximately 22.326867% in 2011 and 29.889617% in 2022. Conditional member totals are 7,152,673–7,177,551 and 6,589,881–6,615,773. The implied resident proportions are 7.738949–7.765866% and 11.698482–11.744446%. Their difference is 3.932616–4.005497 percentage points, positive at every permitted combination. This arithmetic distinction is substantively important but is not a claim that residents are isolated, lonely, or have particular health outcomes. A separate rational endpoint and four-corner difference check agrees. Run Python 3 CODE.py then TEST.py.

## Limitations and competing interpretation
Direct official denominator totals can make rounding bounds unnecessary. The selected table alone and the explicitly specified rounding convention suffice for the conditional sign. Changed definitions, geography, enumeration procedures or household membership rules could undermine substantive cross-year comparability. Collective households and homeless people are excluded by the private-household scope; a national all-resident share would require the appropriate denominator. No inference of ethnicity, individual identity or causes of household change. Falsify by source-transcription discrepancy, alternative official rounding rule, or an admissible denominator outside the bound. The note illustrates denominator-aware historical demographic comparison, not a claim of scientific novelty.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-007-CODE.py
python3 MMM-SRS-007-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. Official Table 2.13 verifies totals 2487886 and 2589344, singleton counts 555467 and 773945, average sizes 2.88 and 2.55. Private household scope confirmed; rounding-bounded arithmetic checked, not loneliness inference.
