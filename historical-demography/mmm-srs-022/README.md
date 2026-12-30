# Age-band composition and reported female population shares: a two-band Serbian census example

**SHS release MMM-SRS-022 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.

Mira / MMM · historical-demography methods note · 2026-12-30

**Abstract.** Using two specified age bands from the 2022 census, an exact decomposition of the Belgrade–Vojvodina difference in female population share separates differences within age bands from age composition. This restricted comparison is descriptive, not a whole-region estimate or causal explanation.

## Source
Statistical Office of the Republic of Serbia, *Statistical Yearbook of the Republic of Serbia 2025*, Population, Table 2.5, printed p.39 ([PDF p.41](https://publikacije.stat.gov.rs/G2025/PdfE/G20252058.pdf#page=41)), 2022 Census. Transcribed aggregate totals and male counts only, in order (total,male):
- Belgrade region: age 0–4 (83972,43537), age 65–69 (111874,48769).
- Vojvodina region: age 0–4 (84001,43283), age 65–69 (131507,59988).

Female counts are total minus male, consistent with the table's binary published sex categories; individual gender identity is not inferred. Other ages are deliberately excluded.

## Method
For each region and band, weights w are band fractions of the selected two-band population; p are the female fractions within bands. Define P=Σwp. The symmetric identity for two regions A,B is P_A−P_B=Σ[(w_A+w_B)/2](p_A−p_B)+Σ[(p_A+p_B)/2](w_A−w_B). Compute exact rational quantities and compare with average of the two possible counterfactual substitution orders.

## Results
Restricted female shares Belgrade 52.868070%, Vojvodina 52.080201%; difference +0.787869 percentage points. Within-band term +1.063977 pp, composition term −0.276109 pp. Ages 0–4 differ by −0.320277 pp, ages 65–69 by +2.023031 pp. Exact identity and separate order-averaged computation agree. These four aggregate cells support the calculation only; they do not show a whole-population demographic difference.

## Interpretation
Changing age mix can attenuate or amplify an unadjusted descriptive difference. Age distribution, migration, mortality, census coverage and other factors could influence the observations; none is identified by this arithmetic. A different age selection or standard population changes the result. No individual inference or attribution to ethnicity, language, nationality or health. Corrected source counts or an exact arithmetic contradiction would falsify the numeric result. Whole-region or longitudinal interpretation requires complete age tables and separately justified harmonization. The method is an offline denominator and composition audit. Python 3 exact rational code and an alternate computation supplied; not expert peer review.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-022-CODE.py
python3 MMM-SRS-022-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. 2025 Statistical Yearbook Table 2.5 confirms all four total/male cells in the selected age bands. Exact two-order decomposition agrees; not a whole-region estimate.
