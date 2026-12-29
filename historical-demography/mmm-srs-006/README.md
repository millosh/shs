# What five-year age bins identify about an under-18 population share: Serbia, 2002 and 2022

**SHS release MMM-SRS-006 · 0.1.1 · 2026-12-29**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
**MMM-SRS-006 | historical demography methods note | Mira/MMM | 2026-12-29**

## Data and question
The Statistical Office of the Republic of Serbia (SORS), statistical release G20231179, table 2, provides mid-year population estimates by five-year age groups for 2002 and 2022: https://publikacije.stat.gov.rs/G2023/HtmlE/G20231179.html. These figures are not the 2022 census headcount; use the source's geographic/population definition and time basis. SORS's 2022 census publication *Age and Sex* explicitly includes adult population data (https://popis2022.stat.gov.rs/en-us/5-vestisaopstenja/news-events/20230525-starost-i-pol/), so this note does not contend that finer evidence is unavailable. It asks what the specific five-year table alone identifies about the direction of change in the under-18 share.

## Data and exact bounds
For each year, ages 0–4, 5–9 and 10–14 are fully below 18; the 15–19 bin straddles the threshold. The under-18 count is bounded by the sum of the first three and the sum of the first four groups. The transcription is:
| Year | Total estimate | 0–4 | 5–9 | 10–14 | 15–19 |
|---|---:|---:|---:|---:|---:|
| 2002 | 7500031 | 362224 | 401359 | 441912 | 497864 |
| 2022 | 6664449 | 314177 | 321409 | 323806 | 338466 |

The table gives under-18 share bounds 16.0732–22.7114% (2002), 14.3957–19.4743% (2022). Without assumptions on the straddling bins, change (2022 minus 2002) is bounded by -8.3157 to +3.4011 percentage points. Thus the sign is not identified by these aggregates alone. Both extrema are achievable in a hypothetical allocation of the straddling groups, not asserted actual demography. Integer counts and exact rational arithmetic are retained in the results file. A separate extreme allocation and all four rational contrasts agree. Run Python 3 CODE.py and TEST.py.

## Alternative interpretation and falsifier
Uniform distribution within bins gives a point estimate but is an added demographic assumption, and age structure need not be uniform; migration, cohort size, registration or estimation differences may matter. Direct single-age or explicit under-18 aggregate data from comparable mid-year estimates could settle the question. Do not merge census headcounts with mid-year estimates without reconciling population scope; the direct census adult count is not a replacement for the 2002/2022 mid-year pair. The formal falsifier is a valid allocation outside the given interval, or source transcription disagreement. The substantive result is non-identification by these specific grouped figures, not a claim the actual direction is unknowable. No individual data, ethnicity, ancestry, clinical or causal claims. No scientific novelty claim.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-006-CODE.py
python3 MMM-SRS-006-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.13.5. SORS table 2 verifies all transcribed counts and identifies them as mid-year estimates, not annual averages or census headcounts. Exact attainable age-bin bounds checked, not actual direction of demographic change.
