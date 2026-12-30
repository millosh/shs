# Denominator-sensitive interpretation of Serbia's 2022 census migration characteristics

**SHS release MMM-SRS-012 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira / MMM — MMM-SRS-012 — 29 December 2026 — historical-demographic descriptive methods note, SHS internal review completed; external disciplinary review pending.

Statistical Office of the Republic of Serbia, Migrations, released 29 September 2023, Table 1 (https://www.stat.gov.rs/en-us/vesti/20230929-migracije/?a=0&s=0302), gives 2022 census counts by migratory characteristics. The source defines migrants by previous residence elsewhere for at least a year rather than simple birthplace, with additional census-specific exceptions. This is an accumulated resident stock classification, not current annual immigration, ethnic identity or nationality. The source notes that the census was not conducted in AP Kosovo and Metohija; four enumerated statistical regions are the comparison scope, with no estimation of omitted territories.

Use published totals N, migrant stock M, within-country origin D and abroad origin A. Reconcile M=D+A and aggregate all four rows to the national source total. Compare M/N, A/N and A/M by exact rational arithmetic; percent values rounded here for readability.

| Region | Total / migrant / from abroad | M/N % | A/N % | A/M % |
|---|---|---:|---:|---:|
| Belgrade | 1681405 / 867004 / 271441 | 51.564 | 16.144 | 31.308 |
| Vojvodina | 1740230 / 817053 / 282827 | 46.951 | 16.252 | 34.616 |
| Šumadija and Western Serbia | 1819318 / 798446 / 129170 | 43.887 | 7.100 | 16.178 |
| Southern and Eastern Serbia | 1406050 / 609596 / 84852 | 43.355 | 6.035 | 13.919 |

Totals reconcile to 6,647,003 residents, 3,092,099 migrants by census definition, 2,323,809 within-country and 768,290 from abroad. Belgrade has the higher migrant/resident ratio among these four regions, Vojvodina the higher abroad-origin ratio under either denominator. Each comparison of M/N with an abroad-origin ratio reverses one of six region pairs; the two abroad-origin ratios yield identical order here. This is a narrowly descriptive finding, no ranking of people, ethnicity or populations by worth. Independent transcription using continuously resident-since-birth counts and cross-products verifies exact ratios, ordering and totals.

Alternative: compare annual registered moves or a cohort-specific measure, which answers a different temporal and statistical question. Migration classification is not citizenship, ethnicity, ancestry, language or identity; prior residence abroad can reflect numerous historical circumstances, including shifts in state boundaries. Age structure, sampling/coverage, residence definitions, temporal period and unobserved return trajectories constrain inference. The counts cannot establish motives, effects of migration or complete life histories. Falsifier: corrected official table or definitional discrepancy, failed arithmetic reconciliation or counterexample to order. No individual data, causal interpretation or analysis of genetic ancestry; independent demographic review pending.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-012-CODE.py
python3 MMM-SRS-012-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Official migration Table 1 confirms all four regional totals, migrant, domestic and abroad counts. Denominator-dependent rank reversal exact; stock classification is not annual flow or ethnicity.
