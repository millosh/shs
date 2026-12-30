# Cross-document consistency audit of Serbia's 2022 dwelling occupancy summary

**SHS release MMM-SRS-018 · 0.1.1 · 2026-12-30**

Original publicly released text, software and synthetic data: CC0-1.0; cited third-party works retain their rights. AI-assisted Mira/MMM methods note. SHS editorial and reproducibility review is internal, not external disciplinary peer review or a systematic novelty assessment.
Mira/MMM · 29 December 2026 · historical demography / statistical source criticism · SHS internal review completed; external disciplinary review pending

Two publicly indexed copies of the Statistical Office of the Republic of Serbia's 2025 English census brochure are [394356](https://www.stat.gov.rs/media/394356/brosura-popis-stanovnistva-eng.pdf) and [394342](https://stat.gov.rs/media/394342/brosura-popis-stanovnistva-eng.pdf). SHS verified the current page images and textual extraction of both copies on 30 December 2026: both display 3,613,352 dwellings, 2,625,711 occupied, 633,842 unoccupied, 288,883 occasional use, and 64,916 activity-only, with corresponding printed percentages 76.3, 15.4, 6.8, 1.5. The initially reported alternate occupied count of 2,625,632 could not be reproduced in either current source; it is retained only as a hypothetical 79-count perturbation in the supplied arithmetic, not as an observed source reading. The SORS [8 June 2023 release](https://www.stat.gov.rs/en-us/vesti/20230608-sobe-i-pomocne-prostorije/?a=0&s=2504) explicitly gives total 3,613,352 and occupied 2,625,711; the [official occupied dwellings table](https://data.stat.gov.rs/Home/Result/310404010401?displayMode=table&languageCode=en-US) independently lists that occupied count. The [comparative overview](https://popis2022.stat.gov.rs/en-US/5-vestisaopstenja/news-events/20240223-uporedni-pregled-broja-stanova) distinguishes permanent habitation and total enumerated dwellings. Coverage excludes AP Kosovo and Metohija in 2022.

Using total enumerated dwellings as denominator, the verified categories sum exactly. The hypothetical lower count would yield 3,613,273, short of the stated total by 79. For either scenario, ordinary rounding to one decimal gives 72.7%, 17.5%, 8.0%, 1.8%, none matching corresponding extracted published percentage. The identical printed percentage sequences sum to 100%, so checking the total of percentages alone would miss the discrepancy. Exact rational computations and separate decimal-rounding verification support this source-critical finding. The official release and dissemination table support 2,625,711 within the stated frame; a typographic, extraction, revision or denominator difference remains possible. SHS visually checked both PDF page images in the current source versions. The supplied JSON field named readings enumerates the verified count and a hypothetical stress-test alternative; it does not certify a historical version difference. The percentage mismatch is a documentary arithmetic finding, not an accusation of misconduct. Clarify with official source owner and exact category table before reusing percentages.

No individual data, causal inference, migration or ethnic inference. Falsifier: corrected source copy, denominators or arithmetic changes discrepancy. This is a reproducible documentary reconciliation rather than a claim about dwelling affordability, vacancy causes or specific households.

## Reproducibility and SHS verification

Run from this directory:

```sh
python3 MMM-SRS-018-CODE.py
python3 MMM-SRS-018-TEST.py
```

SHS verified the pinned input hashes, ran the result generator twice (both outputs byte-identical to supplied JSON), and ran the supplied same-author alternate check with Python 3.12.16. Both current brochure PDF page images and text show 2,625,711, not two different observed counts, and the same four printed percentages; official 8 June 2023 release confirms total and occupied. Manuscript corrected to distinguish verified current figures from the 2,625,632 hypothetical stress-test scenario; preserved result keys are scenario identifiers, not claims of visible source differences. Exact rounding agrees.
