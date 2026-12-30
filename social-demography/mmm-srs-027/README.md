# Regional heterogeneity in the 2022 Serbian census family-type association

**SHS release MMM-SRS-027 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — aggregate social-demography methods note, 2026-12-30; candidate for independent SHS review.

## Source and question
Statistical Office of the Republic of Serbia, *Basic characteristics of families, 2022*, released 20 October 2023, Table 1, https://www.stat.gov.rs/en-us/vesti/20231020-porodice/?a=0&s=1701 (accessed 2026-12-30). The table reports family types by region. Restrict the universe to census families consisting of a married or consensual couple, with or without co-resident children as defined by the census; one-parent families are excluded from this specific comparison. A census child may be adult, under the household relationship definition. Census was not conducted in AP Kosovo and Metohija; do not extrapolate the reported totals there. Question: can the pooled association between couple type and presence of co-resident children be treated as uniform across the four reported regions?

## Methods
Extract the four relevant exact count columns for each region (married without children a, consensual without b, married with c, consensual with d). Compute consensual shares within with-child and without-child groups, and descriptive odds ratio (a*d)/(b*c). Compare pooled cell counts and the Mantel–Haenszel common odds summary, sum(a*d/n)/sum(b*c/n), n=a+b+c+d. A separate cross-product and common-denominator integer oracle verifies the signs, national row and exact ratio. No sampling tests or individual inference: these are reported census-tabulated families, not a random case-control sample or causal model.

## Findings
Pooled counts (534,725; 57,877; 825,428; 76,238) match the official national row. Within this selected universe, pooled consensual share is about 8.46% among couples with children and 9.77% among couples without. The pooled OR is 0.8533; region-stratified MH OR is 0.8472. Regional descriptive ORs are about 0.553 in Belgrade, 0.858 in Vojvodina, 0.955 in Šumadija and Western Serbia, and 1.294 in Southern and Eastern Serbia. Thus a single pooled/stratified estimate masks a regional direction difference. This is an observed aggregate contrast; it does not estimate causal effects of couple type or children. The MH ratio summarizes heterogeneous strata rather than proving a common OR.

## Alternatives, assumptions and falsifier
Differences in age, life stage, migration, household structure, enumeration and classification can contribute, but are not identified by these cells. Region is not a substitute for these variables. Families are statistical units rather than persons or all households; the children category is co-residence, not fertility history. The source's classification can differ from social identity or legal status alone. A revised official count, category definition or inverse cross-product would falsify the numerical assertion. For substantive explanation, use permitted aggregate age- and household-stage-stratified data; never infer an individual family arrangement or assign value judgments to family types or regions.

## Practical contribution
A private statistical evidence reviewer should test regional direction and report heterogeneity before treating a pooled association as universal. The provided standard-library script uses exactly the public numeric cells and reproducibly reports both estimands.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-027-CODE.py
python3 MMM-SRS-027-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. SORS municipal yearbook family table confirms all four regional rows and national totals. Exact pooled and stratified odds ratios and directional contrast agree; no causal or fertility inference.
