# A top-coded household tail: conditional mean bounds from the 2011 and 2022 Serbian censuses

**SHS release MMM-SRS-023 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · descriptive historical-demography methods note · 2026-12-30

**Abstract.** The reported share and count of six-or-more-person private households declined from 2011 to 2022. However, the direction of change in mean size within that top-coded class cannot be determined from category counts and two-decimal overall means alone under a nearest-rounding model.

## Source
Statistical Office of the Republic of Serbia, 2023 Statistical Yearbook, [Table 2.13, PDF p.43](https://publikacije.stat.gov.rs/G2023/PdfE/G20232056.pdf#page=43), census counts for private households and rounded average size. 2022 scope and exclusion of collective households confirmed by [2022 census release, 7 July 2023](https://popis2022.stat.gov.rs/en-us/5-vestisaopstenja/news-events/20230707-domacinstavapremabrclan/?a=0&s=0). This is a comparison conditional specifically on the displayed yearbook table; the [same yearbook's narrative summary](https://publikacije.stat.gov.rs/G2023/PdfE/G20232056.pdf#page=33) reports 2.89 for 2011, so the 2.88 premise is not asserted to be the uniquely authoritative mean. It is not an analysis of individual households, ethnicity or nationality. Census geography and definitions should be verified for broader comparisons.

## Method
2011 size 1,2,3,4,5,6+ counts: 555467,638091,476642,454127,197506,166053. Overall mean 2.88. 2022: 773945,711946,459926,375565,156050,111912, mean 2.55. Given N total households, exact subtotal B=Σ_{k=1..5} k c_k and top-coded count H, let integer total members T lie in N(m±0.005) under displayed nearest rounding, and T≥B+6H. Tail mean is (T−B)/H. Endpoint bounds are attainable in the unconstrained integer model by distributing the residual evenly over H households, whose sizes are then adjacent integers no smaller than 6. Decimal rounding and witness allocations independently checked.

## Results
2011 total members 7,152,673–7,177,551 imply tail mean 6.546464–6.696284. 2022 totals 6,589,881–6,615,773 imply 6.520802–6.752162. Difference 2022 minus 2011 is bounded −0.175482 to +0.205698 persons; both signs attainable under the relaxed assumptions. Although top-coded household count fell, these summaries do not identify change direction in mean size *within* that category. Exact member totals or detailed upper-tail counts would resolve it.

## Discussion
This is conditional integer arithmetic, not a claim of actual counterfactual household sizes or change mechanisms. Published rounding may differ, and independent census totals could narrow the intervals. The grouping discards information about variance and extreme sizes; these are separate targets. Migration, socioeconomic context, census coverage or other causes are not identified. Corrected figures, rounding rules or contradictions to exact checks falsify the bounds. Use is limited to offline census-table interpretation and source criticism. Code and alternate verifier supplied, not expert review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-023-CODE.py
python3 MMM-SRS-023-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. 2023 Statistical Yearbook Table 2.13 confirms all twelve sizes and the displayed 2.88/2.55 means. Exact integer conditional endpoints and witnesses agree; other official summaries may differ in their reported earlier average, so this is specifically a yearbook-table audit.
