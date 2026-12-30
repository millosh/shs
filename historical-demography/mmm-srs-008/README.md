# Population-size and reported literacy-rate components of aggregate count change, Serbia 2011–2022

**SHS release MMM-SRS-008 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — SRS-008 — 29 December 2026 — descriptive historical-demography analysis; SHS internal review completed; external disciplinary review pending.

## Data and scope
Statistical Office of the Republic of Serbia (2023), 2022 Census of Population, Households and Dwellings: Educational Attainment, Literacy and Computer Literacy, revised edition 15 August 2023, ISBN 978-86-6161-236-7, Table A2, printed p.24, https://publikacije.stat.gov.rs/G2023/PdfE/G20234006.pdf#page=28. Transcribed published national aggregate counts for ages ten and over only: 2011 total 6,508,453, classified literate 6,380,990, classified illiterate 127,463; 2022 total 6,014,873, literate 5,976,917, illiterate 37,956. The table note excludes Kosovo and Metohija data from both census columns. The report describes usually resident population for both censuses but administrative supplementation in 2022, and its literacy classification relies partly on school attainment or reported reading/writing ability. Not a direct skills test. No individual data, ethnicity or population ranking.

## Exact descriptive method
Write I=N*r for classified illiterate count, included population and rate. Symmetric arithmetic decomposition:
Delta I = (N1-N0)*(r0+r1)/2 + (r1-r0)*(N0+N1)/2.
The terms are the mean of the two sequential substitution orders, not causal contributions. Use rational arithmetic with exact published counts, not rounded rates.

## Results
The aggregate classified count declines by 89,507; rate changes from 1.958422% to 0.631036%, a change of -1.327387 percentage points. The symmetric size component is -6,390.523757 and rate component -83,116.476243, respectively 7.139692% and 92.860308% of the absolute count decline. Fractional decomposed counts are weighted descriptions, not actual persons whose change is attributable to one factor. The two exact rational terms sum to the observed difference; the source's rounded percentages 1.96 and 0.63 are recovered.

## Alternatives and limits
Asymmetric base- or final-year substitution allocates the interaction differently. A common-age-standardized comparison would require age-specific data, harmonized definitions and census coverage; cohort replacement, migration, education, measurement and population composition are not separated here. The classification is not ethnicity, intelligence or individual capability. The arithmetic is conditional on the published aggregate scope and may change on revision; it cannot establish policy effect or causal improvement. No inference over excluded territory or comparison with unobserved populations.

## Reproduce and falsify
CODE.py records table values and rational symmetric formula; TEST.py independently averages the two paths, checks totals and rounds rates to source precision. A transcription error, revised table or oracle disagreement changes the result. Standard library only, no microdata. Same-author calculation check; independent historical/statistical review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-008-CODE.py
python3 MMM-SRS-008-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official SORS Table A2 confirms all six aggregate counts; alternate calculation and exact symmetric decomposition agree. No causal effect or skill inference; coverage and classification limitations retained.
